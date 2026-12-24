# Open Utility Stack — umbrella workspace.
# Every recipe is read-only towards member repositories unless it says otherwise.

set shell := ["bash", "-euo", "pipefail", "-c"]

# List the recipes
default:
    @just --list

# Rebuild site/data/matrix.json from stack.toml and the sibling checkouts
matrix:
    python3 scripts/matrix.py

# Report drift, a new G9 violation or a calendar error and fail on it; writes nothing (`just check konto`: one member)
check member="":
    python3 scripts/matrix.py --check {{member}}

# Show branch, dirty state and last commit for every member checkout
status:
    #!/usr/bin/env bash
    set -euo pipefail
    python3 - <<'PY'
    import tomllib, subprocess, pathlib
    root = pathlib.Path(".").resolve()
    for m in tomllib.loads(open("stack.toml").read())["member"]:
        if m.get("home"): continue  # a crate in another member's checkout
        p = (root / m.get("path", f"../{m['id']}")).resolve()
        if not p.is_dir():
            print(f"{m['id']:<24} — not checked out"); continue
        g = lambda *a: subprocess.run(["git","-C",str(p),*a],capture_output=True,text=True).stdout.strip()
        dirty = "dirty" if g("status","--porcelain") else "clean"
        print(f"{m['id']:<24} {g('branch','--show-current'):<10} {dirty:<6} {g('log','-1','--format=%cs %s')[:70]}")
    PY

# Fast-forward every clean member checkout on its current branch (writes to members)
pull:
    #!/usr/bin/env bash
    set -euo pipefail
    python3 - <<'PY'
    import tomllib, subprocess, pathlib
    for m in tomllib.loads(open("stack.toml").read())["member"]:
        if m.get("home"): continue  # pulled with its home's checkout
        p = (pathlib.Path(".").resolve() / m.get("path", f"../{m['id']}")).resolve()
        if not p.is_dir(): continue
        if subprocess.run(["git","-C",str(p),"status","--porcelain"],capture_output=True,text=True).stdout.strip():
            print(f"{m['id']:<24} skipped (dirty)"); continue
        r = subprocess.run(["git","-C",str(p),"pull","--ff-only","--quiet"],capture_output=True,text=True)
        print(f"{m['id']:<24} {'ok' if r.returncode == 0 else r.stderr.strip()[:60]}")
    PY

# Serve the site locally with live reload
serve: matrix
    cd site && zola serve

# Build the site into site/public
site: matrix
    cd site && zola build
    mkdir -p site/public/contracts && cp -R contracts/. site/public/contracts/
    tar -czf site/public/contracts.tar.gz contracts

# Check every contract schema, example and invalid case in contracts/
contracts:
    uv run -q contracts/check.py
    uv run -q contracts/profiles/check-rated-charge.py

# Check every journey definition in journeys/ against the contracts
journeys:
    uv run -q journeys/check.py

# Build design/stack.css from design/tokens.json and check every text colour's contrast
design:
    python3 design/build.py
