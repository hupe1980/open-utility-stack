# /// script
# requires-python = ">=3.11"
# ///
"""Check every journey definition in journeys/.

    uv run journeys/check.py

A journey names roles, never systems. Each step goes from one declared role to
another and expects either a contract document (by its `dataschema`, which must be
a `$id` in contracts/) or a market message (an EDIFACT type and a five-digit
Prüfidentifikator). A deadline counts from an earlier step; a contract a role
names must be in contracts/catalog.toml.
"""
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).parent
CONTRACTS = ROOT.parent / "contracts"
MESSAGES = {"UTILMD", "MSCONS", "INVOIC", "REMADV", "ORDERS", "ORDRSP", "APERAK", "CONTRL", "IFTSTA", "PRICAT", "UTILTS"}
MARKET_ROLES = {"LF", "NB", "MSB", "ÜNB", "BKV", "BIKO", "ESA"}


def ids(node):
    """Every `$id` in a schema, including those of its `$defs` documents."""
    if isinstance(node, dict):
        if isinstance(node.get("$id"), str):
            yield node["$id"]
        for value in node.values():
            yield from ids(value)
    elif isinstance(node, list):
        for value in node:
            yield from ids(value)


catalog = tomllib.loads((CONTRACTS / "catalog.toml").read_text())
profiles = {f"{p['name']}@{p['version']}" for p in catalog.get("profile", [])}
dataschemas = {
    i for p in catalog.get("profile", []) for i in ids(json.loads((CONTRACTS / p["schema"]).read_text()))
}


def check(path):
    faults = []
    j = tomllib.loads(path.read_text())
    if j.get("id") != path.stem:
        faults.append(f"id {j.get('id')!r} differs from the file name")
    if not isinstance(j.get("version"), int) or j["version"] < 1:
        faults.append("version is a positive integer")
    if not j.get("title"):
        faults.append("title is missing")

    roles = {}
    for r in j.get("role", []):
        if r.get("id") in roles:
            faults.append(f"role {r.get('id')!r} declared twice")
        roles[r.get("id")] = r
        if "market_role" in r and r["market_role"] not in MARKET_ROLES:
            faults.append(f"role {r['id']}: market_role {r['market_role']!r} is not one of {sorted(MARKET_ROLES)}")
        for c in r.get("contracts", []):
            if c not in profiles:
                faults.append(f"role {r['id']}: contract {c!r} is not in contracts/catalog.toml")
    if len(roles) < 2:
        faults.append("a journey has at least two roles")

    seen = []
    for s in j.get("step", []):
        sid = s.get("id")
        where = f"step {sid}"
        if sid in seen:
            faults.append(f"{where}: declared twice")
        for end in ("by", "to"):
            if s.get(end) not in roles:
                faults.append(f"{where}: {end} {s.get(end)!r} is not a declared role")
        if s.get("by") == s.get("to"):
            faults.append(f"{where}: goes from a role to itself")
        e = s.get("expect", {})
        if "dataschema" in e:
            if e["dataschema"] not in dataschemas:
                faults.append(f"{where}: dataschema {e['dataschema']!r} is no contract's $id")
        elif "message" in e:
            if e["message"] not in MESSAGES:
                faults.append(f"{where}: message {e['message']!r} is not one of {sorted(MESSAGES)}")
            if not (isinstance(e.get("check_id"), int) and 10000 <= e["check_id"] <= 99999):
                faults.append(f"{where}: check_id is a five-digit Prüfidentifikator")
        else:
            faults.append(f"{where}: expect names a dataschema or a message")
        if d := s.get("deadline"):
            if d.get("after") not in seen:
                faults.append(f"{where}: deadline counts from {d.get('after')!r}, which is no earlier step")
            if not (isinstance(d.get("werktag"), int) and d["werktag"] >= 0):
                faults.append(f"{where}: deadline.werktag is a non-negative integer")
            if not re.fullmatch(r"([01]\d|2[0-3]):[0-5]\d", str(d.get("at", ""))):
                faults.append(f"{where}: deadline.at is a German wall-clock time, HH:MM")
        seen.append(sid)
    if not seen:
        faults.append("a journey has at least one step")
    if not j.get("outcome"):
        faults.append("outcome is missing: the end state the recording is checked against")
    return faults


failed = False
for path in sorted(ROOT.glob("*.toml")):
    faults = check(path)
    failed |= bool(faults)
    for f in faults:
        print(f"FAIL {path.name}: {f}")
    if not faults:
        print(f"ok   {path.name}")
sys.exit(1 if failed else 0)
