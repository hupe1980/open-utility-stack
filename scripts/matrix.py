#!/usr/bin/env python3
"""Build the stack matrix from stack.toml and the sibling checkouts.

For every member it reads the checked-out repository (read-only):
version and crate name from Cargo.toml, commit count and last commit date
from git, tracked Rust lines and test attributes, and every dependency on
another member — with the version requirement, so drift is visible.

Writes site/data/matrix.json and prints a drift report.
Exit code 1 with --check if any intra-stack requirement lags the member's
current version (0.x: minor differs; ≥1: major differs).

Python ≥ 3.11, standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tomllib
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "stack.toml"
OUT = ROOT / "site" / "data" / "matrix.json"

DEP_TABLES = ("dependencies", "dev-dependencies", "build-dependencies")
TEST_RE = re.compile(r"#\[(tokio::)?test\b|#\[test_case|proptest!")

# Directories that are not the member's own code: build output, vendored
# frontends, agent worktrees (`.claude/worktrees` holds whole copies of the
# repo) and local-only concept notes (which can contain copies of other
# members). Counting them inflated lines and tests and invented edges.
SKIP_DIRS = {"target", "node_modules", ".git", ".venv", ".claude", "concepts"}
SKIP_MANIFEST_DIRS = SKIP_DIRS | {"fuzz"}


def git(repo: Path, *args: str) -> str:
    try:
        return subprocess.run(
            ["git", "-C", str(repo), *args],
            capture_output=True, text=True, check=True,
        ).stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        return ""


def load_toml(path: Path) -> dict:
    try:
        return tomllib.loads(path.read_text())
    except (OSError, tomllib.TOMLDecodeError):
        return {}


def root_version(cargo: dict) -> str | None:
    pkg = cargo.get("package", {})
    v = pkg.get("version")
    if isinstance(v, str):
        return v
    ws = cargo.get("workspace", {}).get("package", {})
    v = ws.get("version")
    return v if isinstance(v, str) else None


def iter_deps(cargo: dict):
    """Yield (name, requirement, local source, kind) from every dependency table.

    kind is "normal", "build" or "dev". `[workspace.dependencies]` only
    declares versions; the member manifests that use them say which kind they
    are, so it is reported as "workspace" and never decides the kind.
    """
    kind_of = {"dependencies": "normal", "build-dependencies": "build", "dev-dependencies": "dev"}
    tables = [(cargo.get(t, {}), kind_of[t]) for t in DEP_TABLES]
    tables.append((cargo.get("workspace", {}).get("dependencies", {}), "workspace"))
    for target in cargo.get("target", {}).values():
        tables.extend((target.get(t, {}), kind_of[t]) for t in DEP_TABLES)
    for table, kind in tables:
        for key, spec in table.items():
            if isinstance(spec, str):
                yield key, spec, None, kind
            elif isinstance(spec, dict):
                name = spec.get("package", key)
                yield name, spec.get("version"), spec.get("path") or spec.get("git"), kind


def parse_ver(s: str | None) -> tuple[int, int, int] | None:
    if not s:
        return None
    m = re.search(r"(\d+)(?:\.(\d+))?(?:\.(\d+))?", s)
    if not m:
        return None
    return tuple(int(x or 0) for x in m.groups())  # type: ignore[return-value]


def lags(req: str | None, current: str | None) -> bool:
    r, c = parse_ver(req), parse_ver(current)
    if not r or not c:
        return False
    if c[0] == 0:
        return (r[0], r[1]) < (c[0], c[1])
    return r[0] < c[0]


def scan(member: dict, crate_of: dict[str, str]) -> dict:
    repo = (ROOT / member.get("path", f"../{member['id']}")).resolve()
    info = {
        "id": member["id"],
        "name": member.get("name", member["id"]),
        "kind": member.get("kind", "protocol"),
        "tier": member.get("tier"),
        "layer": member.get("layer"),
        "domain": member.get("domain"),
        "status": member["status"],
        "role": member["role"],
        "standards": member.get("standards", []),
        "crate": member.get("crate", member["id"]),
        "repo": f"https://github.com/hupe1980/{member['id']}",
        "docs": f"https://hupe1980.github.io/{member['id']}",
        "present": repo.is_dir(),
    }
    if not repo.is_dir():
        return info

    # Repository and docs URLs come from the member itself: the folder name
    # is not always the GitHub name (smgw → imsys, rubo4e → bo4e-rs, …).
    remote = git(repo, "remote", "get-url", "origin").strip()
    if remote:
        info["repo"] = remote.replace("git@github.com:", "https://github.com/").removesuffix(".git")
    base_url = load_toml(repo / "site" / "config.toml").get("base_url")
    if isinstance(base_url, str):
        info["docs"] = base_url.rstrip("/")

    cargo = load_toml(repo / "Cargo.toml")
    info["version"] = root_version(cargo)
    info["has_site"] = (repo / "site").is_dir()
    info["commits"] = int(git(repo, "rev-list", "--count", "HEAD").strip() or 0)
    info["last"] = git(repo, "log", "-1", "--format=%cs").strip() or None

    # Walk the tree, not `git ls-files`: young repos carry uncommitted crates.
    rs = [f for f in repo.rglob("*.rs") if not (SKIP_DIRS & set(f.relative_to(repo).parts))]
    loc = tests = 0
    for f in rs:
        try:
            text = f.read_text(errors="ignore")
        except OSError:
            continue
        loc += text.count("\n")
        tests += len(TEST_RE.findall(text))
    info["rust_loc"] = loc
    info["tests"] = tests

    # Per target member: the oldest real requirement, the crate that carries
    # it, and every kind it is used as.
    found: dict[str, dict] = {}
    for cargo_path in member_manifests(repo):
        for name, req, local, kind in iter_deps(load_toml(cargo_path)):
            target = crate_of.get(name)
            if not target or target == member["id"] or local:
                continue
            entry = found.setdefault(target, {"crate": name, "req": None, "kinds": set()})
            if kind != "workspace":
                entry["kinds"].add(kind)
            # `{ workspace = true }` carries no version: keep the real one.
            # Of several real requirements, the oldest is the one that lags.
            if req and (not entry["req"] or parse_ver(req) < parse_ver(entry["req"])):
                entry["crate"], entry["req"] = name, req

    deps: dict[str, dict] = {}
    dev_deps: dict[str, dict] = {}
    for target, e in sorted(found.items()):
        d = {"crate": e["crate"], "req": e["req"], "exact": bool(e["req"] and e["req"].lstrip().startswith("="))}
        # Only declared in [workspace.dependencies] and never used counts as a
        # real dependency: it is there to be used, and nothing says otherwise.
        if e["kinds"] and e["kinds"] <= {"dev"}:
            dev_deps[target] = d
        else:
            deps[target] = d
    info["deps"] = deps          # "Built from": normal and build dependencies
    info["dev_deps"] = dev_deps  # tests, examples, interop harnesses
    return info


def member_manifests(repo: Path) -> list[Path]:
    return [
        c for c in repo.rglob("Cargo.toml")
        if not (SKIP_MANIFEST_DIRS & set(c.relative_to(repo).parts))
    ]


def member_path(member: dict) -> Path:
    return (ROOT / member.get("path", f"../{member['id']}")).resolve()


def derive_crate_map(members: list[dict]) -> dict[str, str]:
    """Map every package a member's repository defines to that member.

    A platform workspace publishes many crates (mako-fristen, ems-core, …) and
    another member may depend on any of them. Names that two members both
    define (xtask, agentd, portald, …) are internal service names, never a
    dependency between members, and are left out.
    """
    owners: dict[str, set[str]] = {}
    for m in members:
        repo = member_path(m)
        if not repo.is_dir():
            continue
        for cargo_path in member_manifests(repo):
            name = load_toml(cargo_path).get("package", {}).get("name")
            if isinstance(name, str):
                owners.setdefault(name, set()).add(m["id"])
    crate_of = {name: next(iter(ids)) for name, ids in owners.items() if len(ids) == 1}
    # The declared crate always maps to its member, even before it is checked out.
    crate_of.update({m.get("crate", m["id"]): m["id"] for m in members})
    return crate_of


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="exit 1 on version drift")
    args = ap.parse_args()

    manifest = tomllib.loads(MANIFEST.read_text())
    members = manifest["member"]
    crate_of = derive_crate_map(members)

    scanned = [scan(m, crate_of) for m in members]
    by_id = {s["id"]: s for s in scanned}

    drift = []
    exact = []
    for s in scanned:
        for table in ("deps", "dev_deps"):
            for target, d in s.get(table, {}).items():
                cur = by_id.get(target, {}).get("version")
                d["current"] = cur
                d["lagging"] = lags(d["req"], cur)
                # Drift is about what a member is built from; a lagging
                # dev-dependency only affects its tests.
                if d["lagging"] and table == "deps":
                    drift.append((s["id"], target, d["req"], cur))
                if d["exact"]:
                    exact.append((s["id"], target, d["req"]))

    present = [s for s in scanned if s["present"]]
    totals = {
        "members": len(scanned),
        "present": len(present),
        "rust_loc": sum(s.get("rust_loc", 0) for s in present),
        "tests": sum(s.get("tests", 0) for s in present),
        "commits": sum(s.get("commits", 0) for s in present),
        "standards": len({x for s in scanned for x in s["standards"]}),
        "edges": sum(len(s.get("deps", {})) for s in present),
        "platforms": sum(1 for s in scanned if s["kind"] == "platform"),
        "drift": len(drift),
    }
    totals["tests_label"] = f"{round(totals['tests'] / 1000)}k"
    totals["rust_loc_label"] = f"{totals['rust_loc'] / 1e6:.1f}M"

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "generated": date.today().isoformat(),
        "totals": totals,
        "domains": sorted(manifest["domain"], key=lambda l: l["order"]),
        "layers": sorted(manifest["layer"], key=lambda l: l["order"]),
        "members": scanned,
        "drift": [{"from": a, "to": b, "req": r, "current": c} for a, b, r, c in drift],
        "exact_pins": [{"from": a, "to": b, "req": r} for a, b, r in exact],
    }, indent=2, ensure_ascii=False) + "\n")

    print(f"{totals['present']}/{totals['members']} members present · "
          f"{totals['rust_loc']:,} Rust lines (incl. generated) · {totals['tests']:,} tests · "
          f"{totals['edges']} intra-stack edges")
    missing = [s["id"] for s in scanned if not s["present"]]
    if missing:
        print("missing checkouts:", ", ".join(missing))
    if drift:
        print(f"\n{len(drift)} lagging requirement(s):")
        w = max(len(a) for a, *_ in drift)
        for a, b, r, c in sorted(drift):
            print(f"  {a:<{w}}  → {b:<16} wants {r:<10} current {c}")
    else:
        print("no version drift")
    if exact:
        print(f"\n{len(exact)} exact pin(s) on stack members (block patch releases; prefer caret):")
        w = max(len(a) for a, *_ in exact)
        for a, b, r in sorted(exact):
            print(f"  {a:<{w}}  → {b:<16} {r}")
    print(f"\nwrote {OUT.relative_to(ROOT)}")
    return 1 if (args.check and drift) else 0


if __name__ == "__main__":
    sys.exit(main())
