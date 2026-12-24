#!/usr/bin/env python3
"""Build the stack matrix from stack.toml and the sibling checkouts.

For every member it reads the checked-out repository (read-only):
version and crate name from Cargo.toml, commit count and last commit date
from git, tracked Rust lines and test attributes, and every dependency on
another member — with the version requirement, so drift is visible.

It also checks the umbrella's rules:
- G9: no platform depends on another platform's crate, and no cross-domain
  platform on a sector crate (standards crates and listed exceptions aside);
- the regulatory calendar (calendar.toml): no past date left unmarked;
- the shared third-party baseline;
- the Bronze quality bar, scored per member from its checkout.

Writes site/data/matrix.json, site/static/llms.txt and llms-full.txt, and prints
a report. --check writes nothing; --check ID reports one member only. Exit code 1 with
--check on version drift (0.x: minor differs; ≥1: major
differs), a new G9 violation, a calendar error or, when enforced, an off-baseline
requirement.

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
CALENDAR = ROOT / "calendar.toml"
OUT = ROOT / "site" / "data" / "matrix.json"

DEP_TABLES = ("dependencies", "dev-dependencies", "build-dependencies")
TEST_RE = re.compile(r"#\[(tokio::)?test\b|#\[test_case|proptest!")

# Not the member's own code (build output, vendored frontends, worktree copies, local
# notes): counting them would inflate lines and tests and invent edges.
SKIP_DIRS = {"target", "node_modules", ".git", ".venv", ".claude", "concepts"}
SKIP_MANIFEST_DIRS = SKIP_DIRS | {"fuzz", "fixtures"}  # a test fixture crate is never published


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
    repo = member_path(member)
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
    # A local preview URL (localhost, 127.0.0.1) is not the docs site: keep the default.
    if isinstance(base_url, str) and base_url.startswith("https://"):
        info["docs"] = base_url.rstrip("/")

    cargo = load_toml(repo / "Cargo.toml")
    info["version"] = root_version(cargo)
    info["has_site"] = (repo / "site").is_dir()
    # A crate developed in another member's workspace (`home`): its own folder's
    # history, the workspace's version, docs.rs; its lines count in the home's totals.
    if home := member.get("home"):
        info["home"] = home
        info["version"] = info["version"] or root_version(load_toml(member_path({"id": home}) / "Cargo.toml"))
        info["repo"] = f"{info['repo']}/tree/main/{repo.relative_to(member_path({'id': home})).as_posix()}"
        info["docs"] = f"https://docs.rs/{info['crate']}"
        info["has_site"] = False
    # A repository without any tag has never released: its workspace version is a plan,
    # and the site says "not released" instead of showing it.
    if not git(repo, "tag", "-l").strip():
        info["unreleased"] = True  # absent, never false: missing data shows the version
    # Drift is measured against the newest release tag: a version bumped on `main`
    # but not yet tagged is not something a dependant can require.
    for tag in git(repo, "tag", "-l", "--sort=-v:refname").split():
        if re.fullmatch(r"v?\d+\.\d+\.\d+", tag):
            info["released"] = tag.lstrip("v")
            break
    info["commits"] = int(git(repo, "rev-list", "--count", "HEAD", "--", ".").strip() or 0)
    info["last"] = git(repo, "log", "-1", "--format=%cs", "--", ".").strip() or None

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
    # Per own package: published or not, and the own packages it is built from
    # (path dependencies, dev aside). G9 follows these to a sector adapter.
    packages: dict[str, dict] = {}
    for cargo_path in member_manifests(repo):
        manifest = load_toml(cargo_path)
        package = manifest.get("package", {})
        pkg = package.get("name")
        if pkg:
            packages[pkg] = {"published": is_published(package, repo), "local": sorted(
                {n for n, _r, _loc, k in iter_deps(manifest) if k in ("normal", "build")})}
        for name, req, local, kind in iter_deps(manifest):
            target = crate_of.get(name)
            if not target or target == member["id"] or local:
                continue
            entry = found.setdefault(target, {"crate": name, "req": None, "kinds": set(), "names": set(),
                                              "users": set()})
            entry["names"].add(name)
            if kind != "workspace":
                entry["kinds"].add(kind)
                if kind != "dev" and pkg:
                    entry["users"].add(pkg)
            # `{ workspace = true }` carries no version: keep the real one.
            # Of several real requirements, the oldest is the one that lags.
            if req and (not entry["req"] or parse_ver(req) < parse_ver(entry["req"])):
                entry["crate"], entry["req"] = name, req

    deps: dict[str, dict] = {}
    dev_deps: dict[str, dict] = {}
    for target, e in sorted(found.items()):
        d = {"crate": e["crate"], "crates": sorted(e["names"]), "req": e["req"],
             "exact": bool(e["req"] and e["req"].lstrip().startswith("=")), "users": sorted(e["users"])}
        # Only declared in [workspace.dependencies] and never used counts as a
        # real dependency: it is there to be used, and nothing says otherwise.
        if e["kinds"] and e["kinds"] <= {"dev"}:
            dev_deps[target] = d
        else:
            deps[target] = d
    # `{ workspace = true }` carries no path: an own package is local by its name.
    for info_p in packages.values():
        info_p["local"] = [n for n in info_p["local"] if n in packages]
    info["packages"] = packages
    info["deps"] = deps          # "Built from": normal and build dependencies
    info["dev_deps"] = dev_deps  # tests, examples, interop harnesses
    return info


def member_manifests(repo: Path) -> list[Path]:
    return [
        c for c in repo.rglob("Cargo.toml")
        if not (SKIP_MANIFEST_DIRS & set(c.relative_to(repo).parts))
    ]


def member_path(member: dict) -> Path:
    """`path` if given; a crate with a `home` lives at ../<home>/crates/<id>; else ../<id>."""
    if "path" in member:
        return (ROOT / member["path"]).resolve()
    if home := member.get("home"):
        return (ROOT / ".." / home / "crates" / member["id"]).resolve()
    return (ROOT / ".." / member["id"]).resolve()


def is_published(package: dict, repo: Path) -> bool:
    """`publish = false` (or `[]`), also inherited with `publish.workspace = true`
    from the repository's `[workspace.package]`, means unpublished."""
    publish = package.get("publish", True)
    if isinstance(publish, dict) and publish.get("workspace"):
        root = load_toml(repo / "Cargo.toml") if (repo / "Cargo.toml").is_file() else {}
        publish = root.get("workspace", {}).get("package", {}).get("publish", True)
    return publish is not False and publish != []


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
            package = load_toml(cargo_path).get("package", {})
            name = package.get("name")
            if not is_published(package, repo):
                continue  # unpublished: no other member can depend on it
            if isinstance(name, str):
                owners.setdefault(name, set()).add(m["id"])
    crate_of = {name: next(iter(ids)) for name, ids in owners.items() if len(ids) == 1}
    # The declared crate always maps to its member, even before it is checked out.
    crate_of.update({m.get("crate", m["id"]): m["id"] for m in members})
    return crate_of


# ── Bronze quality bar (the Principles page, B1–B8) ───────────────────────

BRONZE = {
    "B1": "no unsafe code in library crates (forbid), or limited: deny, scoped allows, every block documented",
    "B2": "cargo-deny configured (deny.toml)",
    "B3": "MSRV declared (rust-version)",
    "B4": "MIT OR Apache-2.0 licence files",
    "B5": "CHANGELOG.md",
    "B6": "SECURITY.md or THREAT_MODEL.md",
    "B7": "no intra-stack version drift",
    "B8": "docs site with a status section",
}
FORBID_RE = re.compile(r"#!\[forbid\([^)]*unsafe_code")
# A WebAssembly or C export needs `#[unsafe(no_mangle)]` (edition 2024), which the lint counts
# even with no `unsafe` block; such a crate may `deny` instead, with a scoped, audited `allow`.
DENY_RE = re.compile(r"#!\[deny\([^)]*unsafe_code")
# A crate that needs `unsafe` may `deny` it and `allow` it per item or module, if clippy
# enforces a `// SAFETY:` comment on every block.
DOCUMENTED_RE = re.compile(r"#!\[(?:deny|forbid)\([^)]*clippy::undocumented_unsafe_blocks")


def exports_symbols(manifest: dict) -> bool:
    return bool({"cdylib", "staticlib"} & set(manifest.get("lib", {}).get("crate-type", [])))
# A heading, a bold label, a badge, or a docs page titled "Status" in its front matter.
STATUS_RE = re.compile(r"(?im)^#+\s*(?:[^\w\s]+\s*)?(project\s+)?status\b|^title\s*=\s*\x22(project\s+)?status\x22|\*\*status:?\*\*|\*\*experimental\b[^*\n]*\*\*|badge/status-|<h[1-6][^>]*>\s*(project\s+)?status\b")


def lint_level(manifest: dict, workspace: dict, tool: str, lint: str) -> str | None:
    lints = manifest.get("lints", {})
    if lints.get("workspace") is True:
        lints = workspace.get("workspace", {}).get("lints", {})
    level = lints.get(tool, {}).get(lint)
    if isinstance(level, dict):
        level = level.get("level")
    return level


def unsafe_level(manifest: dict, workspace: dict) -> str | None:
    return lint_level(manifest, workspace, "rust", "unsafe_code")


def documents_unsafe(manifest: dict, workspace: dict) -> bool:
    level = lint_level(manifest, workspace, "clippy", "undocumented_unsafe_blocks")
    return level in ("deny", "forbid")


def forbids_unsafe(manifest: dict, workspace: dict) -> bool:
    return unsafe_level(manifest, workspace) == "forbid"


def bronze(repo: Path, drifting: bool) -> dict:
    root = load_toml(repo / "Cargo.toml")
    libs = []
    for cargo_path in member_manifests(repo):
        if {"tests", "fixtures", "examples", "benches"} & set(cargo_path.relative_to(repo).parts):
            continue  # test fixtures and examples are not library crates
        manifest = load_toml(cargo_path)
        if "package" not in manifest:
            continue
        lib = cargo_path.parent / manifest.get("lib", {}).get("path", "src/lib.rs")
        if lib.is_file():
            libs.append((manifest, lib))
    def safe(m: dict, lib: Path) -> bool:
        text = lib.read_text(errors="ignore")
        if forbids_unsafe(m, root) or FORBID_RE.search(text):
            return True
        # Otherwise it must deny, in its source or its manifest, and be an export crate
        # or have clippy enforce a reason on every block.
        denies = bool(DENY_RE.search(text)) or unsafe_level(m, root) == "deny"
        documented = documents_unsafe(m, root) or bool(DOCUMENTED_RE.search(text))
        return denies and (exports_symbols(m) or documented)

    b1 = bool(libs) and all(safe(m, lib) for m, lib in libs)
    pkg = root.get("package", {})
    wpkg = root.get("workspace", {}).get("package", {})
    b3 = bool(pkg.get("rust-version") or wpkg.get("rust-version"))
    names = {f.name.upper() for f in repo.iterdir() if f.is_file()}
    b4 = any(n.startswith("LICENSE-MIT") for n in names) and any(n.startswith("LICENSE-APACHE") for n in names)
    # The status may be stated in the README, on the docs site's pages, or in its
    # templates (a landing page written in HTML).
    texts = [
        repo / "README.md",
        *sorted((repo / "site" / "content").rglob("*.md"))[:200],
        *sorted((repo / "site" / "templates").rglob("*.html"))[:50],
    ]
    b8 = (repo / "site").is_dir() and any(
        STATUS_RE.search(f.read_text(errors="ignore")) for f in texts if f.is_file()
    )
    results = {
        "B1": b1,
        "B2": (repo / "deny.toml").is_file(),
        "B3": b3,
        "B4": b4,
        "B5": (repo / "CHANGELOG.md").is_file(),
        "B6": (repo / "SECURITY.md").is_file() or (repo / "THREAT_MODEL.md").is_file(),
        "B7": not drifting,
        "B8": b8,
    }
    return {"bronze": all(results.values()), "passed": sum(results.values()), "checks": results}


# ── G9: dependencies point down, never sideways ────────────────────────────

# ── Published crates know no stack ──────────────────────────────────────

PROFILES = sorted(
    p.name.removesuffix(".schema.json")
    for p in (ROOT / "contracts" / "profiles").glob("*@*.schema.json")
)
STACK_RE = re.compile(
    r"urn:open-utility-stack|open-utility-stack|\b(?:"
    + "|".join(re.escape(n) for n in PROFILES) + r")\b"
)


def d018(members: list[dict]) -> list[dict]:
    """Every published crate whose `src/` names the stack: the umbrella's URN, its
    name, or a profile such as `rated-charge@1` (report only). Unpublished
    crates (`publish = false`), the services, may."""
    found = []
    for m in members:
        repo = member_path(m)
        if not repo.is_dir() or m.get("home"):
            continue  # a crate with a home is scanned with its home's repository
        for cargo_path in member_manifests(repo):
            package = load_toml(cargo_path).get("package", {})
            if not package or not is_published(package, repo):
                continue
            src = cargo_path.parent / "src"
            hits = []
            for rs in sorted(src.rglob("*.rs")) if src.is_dir() else []:
                for n, line in enumerate(rs.read_text(errors="replace").splitlines(), 1):
                    if hit := STACK_RE.search(line):
                        hits.append((f"{rs.relative_to(repo)}:{n}", hit.group(0)))
            if hits:
                found.append({"member": m["id"], "crate": package.get("name"),
                              "at": hits[0][0], "names": hits[0][1], "lines": len(hits)})
    return found


def wiring(packages: dict[str, dict], adapters: set[str]) -> list[str]:
    """Published packages that are built, directly or through other own packages,
    from a sector adapter and are not adapters themselves. Only unpublished crates
    (the daemon, a simulator) may wire an adapter in."""
    reaches: dict[str, bool] = {}

    def reach(p: str, seen: frozenset = frozenset()) -> bool:
        if p in reaches:
            return reaches[p]
        if p in seen or p not in packages:
            return False
        r = any(d in adapters or reach(d, seen | {p}) for d in packages[p]["local"])
        reaches[p] = r
        return r

    return sorted(p for p, info in packages.items()
                  if info["published"] and p not in adapters and reach(p))


def g9(scanned: list[dict], members: list[dict], exceptions: list[dict],
       standalone: set[str], adapters: list[dict] | None = None) -> list[dict]:
    """G9 judges a crate by what it depends on, not by the workspace it lives in: a
    crate listed in `[[policy.g9.standalone]]` (checked by `standalone_misfits`) is
    standalone even inside a platform's repository."""
    meta = {m["id"]: m for m in members}
    allowed = {(e["from"], e["to"], e["crate"]): e["until"] for e in exceptions}
    found = []
    for s in scanned:
        if s["kind"] != "platform":
            continue
        for target, d in s.get("deps", {}).items():
            t = meta.get(target, {})
            internal = [c for c in d.get("crates", [d["crate"]]) if c not in standalone]
            if t.get("kind") == "platform":
                if not internal:
                    continue
                d = {**d, "crate": internal[0]}
                rule = "a platform depends on another platform's crate"
            elif (s.get("tier") == "cross-domain" and t.get("domain") not in (None, "shared")
                  and not t.get("standards_crate")):
                # Ports and adapters: a listed adapter for the target's sector may use it,
                # and no published crate of the platform may be built from that adapter.
                own = {a["crate"] for a in adapters or []
                       if a["home"] == s["id"] and a["sector"] == t.get("domain")}
                strays = [u for u in d.get("users", []) if u not in own] or ([] if own else [d["crate"]])
                if strays:
                    rule = (f"a cross-domain platform depends on a sector crate outside its "
                            f"{t.get('domain')} adapter (used by {', '.join(strays)})")
                else:
                    wired = wiring(s.get("packages", {}), own)
                    if not wired:
                        continue
                    rule = f"a published crate is built from a sector adapter ({', '.join(wired)})"
            else:
                continue
            key = (s["id"], target, d["crate"])
            found.append({"from": s["id"], "to": target, "crate": d["crate"], "rule": rule,
                          "exception": allowed.get(key)})
    return found


def standalone_misfits(members: list[dict], standalone: dict[str, str],
                       crate_of: dict[str, str]) -> list[str]:
    """A crate listed as standalone must depend on no platform crate that is not itself
    listed: otherwise it carries its platform with it."""
    kind = {m["id"]: m.get("kind") for m in members}
    misfits = []
    for m in members:
        repo = member_path(m)
        if not repo.is_dir() or m.get("home"):
            continue
        for cargo_path in member_manifests(repo):
            manifest = load_toml(cargo_path)
            name = manifest.get("package", {}).get("name")
            if name not in standalone:
                continue
            for dep, _req, _local, dkind in iter_deps(manifest):
                owner = crate_of.get(dep)
                if dkind != "dev" and owner and kind.get(owner) == "platform" and dep not in standalone:
                    misfits.append(f"{name} ({m['id']}) depends on {dep}, a crate of {owner}")
    return misfits


# ── The shared third-party baseline ──────────────────────────────────────

def same_line(req: str, base: str) -> bool:
    """Whether `req` stays on the baseline's compatible line (≥1: major; 0.x: minor)."""
    r, b = parse_ver(req), parse_ver(base)
    if not r or not b:
        return True
    return r[0] == b[0] if b[0] >= 1 else (r[0], r[1]) == (b[0], b[1])


def baseline(scanned: list[dict], members: list[dict], policy: dict, crate_of: dict[str, str]) -> list[dict]:
    wanted = {k: v for k, v in policy.items() if k != "enforce" and isinstance(v, str)}
    off = []
    for m in members:
        repo = member_path(m)
        if not repo.is_dir():
            continue
        if m.get("home"):
            continue
        seen: dict[str, str] = {}
        for cargo_path in member_manifests(repo):
            for name, req, local, kind in iter_deps(load_toml(cargo_path)):
                if name in wanted and req and not local and name not in crate_of and kind != "dev":
                    if not same_line(req, wanted[name]):
                        seen.setdefault(name, req)
        off += [{"member": m["id"], "crate": n, "req": r, "baseline": wanted[n]} for n, r in sorted(seen.items())]
    return off


# ── The regulatory calendar ────────────────────────────────────────────────

DATE_RE = re.compile(r"^\d{4}-\d{2}(-\d{2})?$")


def calendar(ids: set[str], today: date) -> tuple[list[dict], list[str]]:
    if not CALENDAR.is_file():
        return [], []
    events = tomllib.loads(CALENDAR.read_text()).get("event", [])
    errors = []
    for i, e in enumerate(events, 1):
        when = str(e.get("date", ""))
        label = f"calendar.toml event {i} ({when}: {e.get('event', '')[:50]}…)"
        if when != "open" and not DATE_RE.match(when):
            errors.append(f"{label}: date must be YYYY-MM-DD, YYYY-MM or open")
            continue
        for m in e.get("members", []):
            if m not in ids:
                errors.append(f"{label}: `{m}` is not a stack.toml member")
        if when != "open" and not e.get("since"):
            # A month counts as passed once the whole month is over.
            last = when if len(when) == 10 else f"{when}-31"
            if last < today.isoformat():
                errors.append(f"{label}: the date has passed; mark it `since = true` and say what happened")
    order = lambda e: (e["date"] == "open", e["date"])
    return sorted(events, key=order), errors




# ── Contracts: the catalogue as the site shows it ──────────────────────────

FAMILIES = [
    ("customer", "Orders, products and visits", ("order", "product-lifecycle", "product-notice", "appointment")),
    ("billing", "Charges, bills and collection", ("account-holder", "rated-charge", "bill-section", "bill", "payment-outcome", "collection-terms")),
    ("flex", "Grid flexibility", ("flex-request", "flex-offer", "flex-prognosis", "flex-order", "flex-settlement", "flex-register")),
    ("schedules", "Schedules and the TSO", ("fahrplan-acceptance",)),
    ("assets", "Installed devices and field work", ("work-request",)),
    ("privacy", "Privacy", ("erasure",)),
]


def first_sentence(desc: str) -> str:
    return re.split(r"(?<=[a-z)]{3}[.:])\s(?=[A-Z`])", desc, maxsplit=1)[0].rstrip(".:") if desc else ""


def contracts() -> dict:
    catalog = tomllib.loads((ROOT / "contracts" / "catalog.toml").read_text())
    def entry(e: dict, kind: str) -> dict:
        try:
            schema = json.loads((ROOT / "contracts" / e["schema"]).read_text())
        except (OSError, ValueError):
            schema = {}
        c = e.get("classification", {})
        return {
            "name": e["name"], "version": e["version"], "kind": kind,
            "label": f"{e['name']}@{e['version']}" if kind == "profile" else f"common/{e['name']}",
            "urn": schema.get("$id", ""), "summary": first_sentence(schema.get("description", "")),
            "standard": ("the stack's own" if str(e.get("standard", "")).startswith("none") else e.get("standard")), "emitted_by": e.get("emitted_by", []),
            "consumed_by": e.get("consumed_by", []),
            "classification": " · ".join(v for v in (c.get("dataclassification"), c.get("dataregulation")) if v),
            "schema": e["schema"], "example": e.get("example"), "examples": e.get("examples", []),
            "invalid": e.get("invalid"),
            "documents": [schema.get("$defs", {}).get(d["defs"], {}).get("$id", d["defs"]) for d in e.get("document", [])],
        }
    profiles = {e["name"]: entry(e, "profile") for e in catalog.get("profile", [])}
    families = []
    for key, title, names in FAMILIES:
        families.append({"id": key, "title": title, "items": [profiles.pop(n) for n in names if n in profiles]})
    if profiles:  # a new profile shows up even before it is given a family
        families.append({"id": "other", "title": "Other", "items": list(profiles.values())})
    return {"families": families, "common": [entry(e, "common") for e in catalog.get("common", [])]}

# ── llms.txt: the site's map for language models (https://llmstxt.org) ─────

def member_line(m: dict) -> str:
    """One member; an unreleased one gets no link, since its repository is not public."""
    if m.get("unreleased"):
        return f"- {m['name']}: {m['kind']}, {m.get('layer')} (not released). {m['role']}"
    return f"- [{m['name']}]({m['repo']}): {m['kind']}, {m.get('layer')}. {m['role']}"

def llms_txt(manifest: dict, scanned: list[dict]) -> str:
    """Built from the same sources as the site, so it cannot drift: the docs pages'
    front matter, the contracts catalogue and the member list."""
    base = manifest["meta"]["docs"].rstrip("/")
    out = [f"# {manifest['meta']['name']}", "",
           f"> {manifest['meta']['tagline']} {sum(1 for m in manifest['member'] if m.get('kind') == 'platform')} platforms and the standalone Rust protocol"
           " and library crates they are built from, for energy (electricity, gas, heat and water), e-mobility and telco."
           " Experimental, pre-1.0: APIs and contracts can change.", "",
           "The platforms are reference implementations: run their services, or build your own"
           " on the same published crates (each platform's domain crates, `-events` and `-service`)."
           " Platforms meet only through contracts (JSON Schema, CloudEvents). A published crate"
           " knows no stack; only services map onto the contracts. Check a document with"
           " `uv run contracts/check.py <profile>@1 file.json`.", "", "## Docs", ""]
    def docs(suffix: str, prefix: str) -> list[str]:
        pages = []
        for md in sorted((ROOT / "site" / "content" / "docs").glob(f"*{suffix}.md")):
            stem = md.name[: -len(f"{suffix}.md")]
            if stem == "_index" or (not suffix and "." in stem):
                continue
            text = md.read_text(errors="ignore")
            front = text.split("+++")[1] if text.startswith("+++") else ""
            meta = tomllib.loads(front) if front else {}
            pages.append((meta.get("weight", 99), meta.get("title", stem), meta.get("description", ""), stem))
        return [f"- [{title}]({base}{prefix}/docs/{stem}/)" + (f": {desc}" if desc else "")
                for _, title, desc, stem in sorted(pages)]
    out += docs("", "")
    out.append(f"- [All English docs in one file]({base}/llms-full.txt): every page above in full, for reading whole")
    out += ["", "## Docs in German (Deutsch)", ""] + docs(".de", "/de")
    out += ["", "## Contracts", ""]
    catalog = tomllib.loads((ROOT / "contracts" / "catalog.toml").read_text())
    out.append(f"- [Contracts overview]({base}/contracts/README.md): every profile, its rules and mappings")
    for kind in ("profile", "common"):
        for e in catalog.get(kind, []):
            name = f"{e['name']}@{e['version']}" if kind == "profile" else f"common/{e['name']}"
            try:
                desc = json.loads((ROOT / "contracts" / e["schema"]).read_text()).get("description", "")
            except (OSError, ValueError):
                desc = ""
            first = first_sentence(desc)
            out.append(f"- [{name}]({base}/contracts/{e['schema']})" + (f": {first}" if first else ""))
    out += ["", "## Members", ""]
    for m in scanned:
        out.append(member_line(m))
    return "\n".join(out) + "\n"

def llms_full_txt(manifest: dict, scanned: list[dict]) -> str:
    """llms.txt with every English docs page in full, in reading order: one file a
    language model can take whole. Zola shortcodes and templates are left out; the
    generated tables (catalogue, matrix) are summed up by the member list."""
    base = manifest["meta"]["docs"].rstrip("/")
    out = [llms_txt(manifest, scanned).split("\n## Docs\n")[0].rstrip(), ""]
    pages = []
    for md in (ROOT / "site" / "content" / "docs").glob("*.md"):
        stem = md.stem
        if stem == "_index" or "." in stem:
            continue
        text = md.read_text(errors="ignore")
        parts = text.split("+++", 2)
        meta = tomllib.loads(parts[1]) if text.startswith("+++") else {}
        body = parts[2] if text.startswith("+++") else text
        body = re.sub(r"\{%.*?%\}|\{\{.*?\}\}", "", body, flags=re.S).strip()
        pages.append((meta.get("weight", 99), meta.get("title", stem), meta.get("description", ""), stem, body))
    for _, title, desc, stem, body in sorted(pages):
        out += [f"# {title}", "", f"Source: {base}/docs/{stem}/", ""]
        if desc:
            out += [f"> {desc}", ""]
        out += [body, ""]
    out += ["# Members", ""]
    for m in scanned:
        out.append(member_line(m))
    return "\n".join(out) + "\n"

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", nargs="?", const="*", metavar="ID",
                    help="write nothing; exit 1 on drift, a new G9 violation or a calendar error (with ID: that member only)")
    args = ap.parse_args()
    only = args.check if args.check not in (None, "*") else None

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
                cur = by_id.get(target, {}).get("released") or by_id.get(target, {}).get("version")
                d["current"] = cur
                d["lagging"] = lags(d["req"], cur)
                # Drift is about what a member is built from; a lagging
                # dev-dependency only affects its tests.
                if d["lagging"] and table == "deps":
                    # Name the crate when it is not the member itself (a standalone
                    # crate in a platform's workspace, such as mako-fristen).
                    what = target if d["crate"] in (target, by_id.get(target, {}).get("crate")) \
                        else f'{d["crate"]} ({target})'
                    drift.append((s["id"], what, d["req"], cur))
                if d["exact"]:
                    exact.append((s["id"], target, d["req"]))

    drifting = {a for a, *_ in drift}
    for s in scanned:
        if s["present"]:
            m = next(m for m in members if m["id"] == s["id"])
            # A crate with a home shares its workspace's files, release and site.
            s["quality"] = bronze(member_path({"id": m["home"]}) if m.get("home") else member_path(m),
                                  s["id"] in drifting or m.get("home") in drifting)
    g9_policy = manifest.get("policy", {}).get("g9", {})
    standalone = {s["crate"]: s["home"] for s in g9_policy.get("standalone", [])}
    violations = g9(scanned, members, g9_policy.get("exception", []), set(standalone),
                    g9_policy.get("adapter", []))
    misfits = standalone_misfits(members, standalone, crate_of)
    new_violations = [v for v in violations if not v["exception"]]
    events, calendar_errors = calendar({m["id"] for m in members}, date.today())
    base_policy = manifest.get("policy", {}).get("baseline", {})
    off_baseline = baseline(scanned, members, base_policy, crate_of)
    enforce_baseline = bool(base_policy.get("enforce"))

    stack_aware = d018(manifest["member"])
    present = [s for s in scanned if s["present"]]
    counted = [s for s in present if not s.get("home")]  # a home counts its crates' lines
    totals = {
        "members": len(scanned),
        "present": len(present),
        "rust_loc": sum(s.get("rust_loc", 0) for s in counted),
        "tests": sum(s.get("tests", 0) for s in counted),
        "commits": sum(s.get("commits", 0) for s in counted),
        "standards": len({x for s in scanned for x in s["standards"]}),
        "edges": sum(len(s.get("deps", {})) for s in present),
        "platforms": sum(1 for s in scanned if s["kind"] == "platform"),
        "drift": len(drift),
        "bronze": sum(1 for s in present if s.get("quality", {}).get("bronze")),
        "g9": len(violations),
        "g9_new": len(new_violations),
        "off_baseline": len(off_baseline),
        "d018": len(stack_aware),
    }
    totals["tests_label"] = f"{round(totals['tests'] / 1000)}k"
    totals["rust_loc_label"] = f"{totals['rust_loc'] / 1e6:.1f}M"

    if only:
        member = next((s for s in present if s["id"] == only), None)
        if member is None:
            print(f"{only}: not a member, or not checked out")
            return 2
        lagging = [(b, r, c) for a, b, r, c in drift if a == only]
        misses = [k for k, ok in member.get("quality", {}).get("checks", {}).items() if not ok]
        sideways = [v for v in new_violations if v["from"] == only]
        print(f"{only} {member.get('version')}: Bronze {'yes' if not misses else 'no'}")
        for k in misses:
            print(f"  {k} {BRONZE[k]}")
        for b, r, c in sorted(lagging):
            print(f"  → {b} wants {r}, current {c}")
        for v in sideways:
            print(f"  G9: {v['to']} ({v['crate']}): {v['rule']}")
        return 1 if misses or lagging or sideways else 0

    if args.check is None:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        (ROOT / "site" / "static" / "llms.txt").write_text(llms_txt(manifest, scanned))
        (ROOT / "site" / "static" / "llms-full.txt").write_text(llms_full_txt(manifest, scanned))
        OUT.write_text(json.dumps({
            "generated": date.today().isoformat(),
            "totals": totals,
            "domains": sorted(manifest["domain"], key=lambda l: l["order"]),
            "layers": sorted(manifest["layer"], key=lambda l: l["order"]),
            "members": scanned,
            "drift": [{"from": a, "to": b, "req": r, "current": c} for a, b, r, c in drift],
            "exact_pins": [{"from": a, "to": b, "req": r} for a, b, r in exact],
            "g9": violations,
            "g9_standalone": sorted(standalone),
            "g9_misfits": misfits,
            "d018": stack_aware,
            "baseline": {"enforce": enforce_baseline,
                         "versions": {k: v for k, v in base_policy.items() if k != "enforce"},
                         "off": off_baseline},
            "contracts": contracts(),
            "calendar": events,
            "bronze_criteria": BRONZE,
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
            print(f"  {a:<{w}}  → {b:<24} wants {r:<10} current {c}")
    else:
        print("no version drift")
    if exact:
        print(f"\n{len(exact)} exact pin(s) on stack members (block patch releases; prefer caret):")
        w = max(len(a) for a, *_ in exact)
        for a, b, r in sorted(exact):
            print(f"  {a:<{w}}  → {b:<16} {r}")
    print(f"\nG9: {len(violations)} sideways dependenc{'y' if len(violations) == 1 else 'ies'}, "
          f"{len(new_violations)} not listed as an exception")
    for v in violations:
        tag = f"exception until {v['exception']}" if v["exception"] else "NEW: refused"
        print(f"  {v['from']} → {v['to']} ({v['crate']}): {v['rule']}; {tag}")
    print(f"G9 standalone crates in platform workspaces: {len(standalone)} "
          f"({', '.join(sorted(standalone))}), {len(misfits)} misfit(s)")
    for f in misfits:
        print(f"  {f}")
    print(f"\nPublished crates naming the stack: {len(stack_aware)} (report only)")
    for f in stack_aware:
        print(f"  {f['member']}/{f['crate']}: {f['lines']} line(s), first {f['at']} ({f['names']})")
    print(f"\nShared baseline ({'enforced' if enforce_baseline else 'report only'}): "
          f"{len(off_baseline)} requirement(s) off the baseline")
    by_crate: dict[str, list[str]] = {}
    for o in off_baseline:
        by_crate.setdefault(f"{o['crate']} (baseline {o['baseline']})", []).append(f"{o['member']} {o['req']}")
    for k, v in sorted(by_crate.items()):
        print(f"  {k}: {', '.join(v)}")
    print(f"\ncalendar: {len(events)} events, {len(calendar_errors)} error(s)")
    for e in calendar_errors:
        print(f"  {e}")
    print(f"\nBronze: {totals['bronze']} of {len(present)} members")
    misses: dict[str, list[str]] = {}
    for s in present:
        for k, ok in s.get("quality", {}).get("checks", {}).items():
            if not ok:
                misses.setdefault(k, []).append(s["id"])
    for k in BRONZE:
        if k in misses:
            print(f"  {k} {BRONZE[k]}: {len(misses[k])} missing ({', '.join(sorted(misses[k])[:8])}{', …' if len(misses[k]) > 8 else ''})")
    if args.check is None:
        print(f"\nwrote {OUT.relative_to(ROOT)}")
    failing = drift or new_violations or calendar_errors or (enforce_baseline and off_baseline)
    return 1 if (args.check and failing) else 0


if __name__ == "__main__":
    sys.exit(main())
