# /// script
# requires-python = ">=3.11"
# dependencies = ["jsonschema[format]>=4.23,<5", "referencing>=0.35"]
# ///
"""Check every contract in catalog.toml, or check documents against one.

    uv run contracts/check.py                         # every schema, example and invalid case
    uv run contracts/check.py order@1 a.json b.json   # your documents against order@1
    uv run contracts/check.py order@1#Request r.json  # against a document the profile defines
    uv run contracts/check.py urn:open-utility-stack:erasure:1:confirmation c.json
                                                      # the same, by the event's dataschema
    uv run contracts/check.py --digest bill.json      # the common/digest.md digest of a document

A schema must be valid draft 2020-12, its example must conform, and every case in
its `.invalid.json` must be refused. A case is the example with `set` applied
(keys replaced at the top level) and the keys in `drop` removed.
"""
import copy
import hashlib
import json
import re
from decimal import ROUND_HALF_UP, Decimal
import sys
import tomllib
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker, ValidationError
from referencing import Registry, Resource

ROOT = Path(__file__).parent
catalog = tomllib.loads((ROOT / "catalog.toml").read_text())


def load(rel):
    return json.loads((ROOT / rel).read_text())


schemas = {}
for entry in catalog.get("common", []) + catalog.get("profile", []):
    schema = load(entry["schema"])
    Draft202012Validator.check_schema(schema)
    schemas[f"{entry['name']}@{entry['version']}"] = schema
registry = Registry().with_resources(
    (s["$id"], Resource.from_contents(s)) for s in schemas.values()
).crawl()  # also the documents' own `$id`s, such as urn:open-utility-stack:erasure:1:confirmation


def validator(key):
    """`order@1` is the profile; `order@1#Request` is its `$defs/Request` document, whose
    own `$id` is `urn:open-utility-stack:order:1:request` (a `dataschema` has no fragment)."""
    name, _, part = key.partition("#")
    schema = schemas[name] if not part else {"$ref": schemas[name]["$defs"][part]["$id"]}
    return Draft202012Validator(schema, registry=registry, format_checker=FormatChecker())


def semantic(node, path=()):
    """What JSON Schema cannot say: `scale` matches a Money value; a DatePeriod runs forward."""
    if isinstance(node, dict):
        if {"currency", "value", "scale"} <= node.keys() and isinstance(node["value"], str):
            if len(node["value"].partition(".")[2]) != node["scale"]:
                yield ValidationError("scale must match the decimal value", path=[*path, "scale"])
        if {"from", "to", "zone"} <= node.keys() and isinstance(node["from"], str):
            if node["from"] > node["to"]:
                yield ValidationError("end precedes start", path=[*path, "to"])
        for k, v in node.items():
            yield from semantic(v, (*path, k))
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from semantic(v, (*path, i))


def bill_arithmetic(bill):
    """A bill@1 proves itself: every total follows from its lines, rounded once."""
    cent = Decimal("0.01")
    d = lambda money: Decimal(money["value"])
    rnd = lambda x: x.quantize(cent, rounding=ROUND_HALF_UP)  # half away from zero
    groups, gross_of = {}, {}
    for i, section in enumerate(bill["sections"]):
        total = Decimal(0)
        for j, line in enumerate(section["lines"]):
            net = d(line["net"])
            key = (line["tax_category"], Decimal(line.get("tax_rate", "0")))  # O states no rate (BR-O-05)
            priced = d(line["gross"]) if "gross" in line else net  # an end price: unit price includes VAT
            if "gross" in line:
                gross_of.setdefault(key, [Decimal(0), Decimal(0)])
                gross_of[key][0] += priced
                gross_of[key][1] += net
                if rnd(priced / (1 + key[1])) != net:
                    yield ValidationError(f"net is {rnd(priced / (1 + key[1]))} from the end price, not {net}",
                                          path=["sections", i, "lines", j, "net"])
            if "quantity" in line and "unit_price" in line:
                expected = rnd(Decimal(line["quantity"]["value"]) * d(line["unit_price"]))
                if expected != priced:
                    yield ValidationError(f"quantity × unit price is {expected}, not {priced}",
                                          path=["sections", i, "lines", j, "gross" if "gross" in line else "net"])
            total += net
            groups[key] = groups.get(key, Decimal(0)) + net
        if total != d(section["net"]):
            yield ValidationError(f"the lines sum to {total}, not {d(section['net'])}", path=["sections", i, "net"])
    if any(c == "O" for c, _ in groups) and len(groups) > 1:
        yield ValidationError("a not-subject (O) line cannot share a bill with another VAT group (EN 16931 BR-O-11, BR-O-12)", path=["sections"])
    rate = lambda g: Decimal(g.get("rate", "0"))  # O states no rate (BR-O-10)
    stated = {(g["category"], rate(g)): g for g in bill["vat_groups"]}
    if set(stated) != set(groups):
        yield ValidationError(f"VAT groups {sorted(stated)} do not match the lines' {sorted(groups)}", path=["vat_groups"])
    for i, g in enumerate(bill["vat_groups"]):
        key = (g["category"], rate(g))
        if key in groups and groups[key] != d(g["base"]):
            yield ValidationError(f"base is {groups[key]} from the lines, not {d(g['base'])}", path=["vat_groups", i, "base"])
        gross, gnet = gross_of.get(key, (Decimal(0), Decimal(0)))
        if gross != d(g.get("gross", {"value": "0"})):
            yield ValidationError(f"gross is {gross} from the end-price lines", path=["vat_groups", i, "gross"])
        # End prices keep their VAT; the rest of the base is taxed once (EN 16931 BR-CO-17 allows the difference).
        tax = gross - gnet + rnd((d(g["base"]) - gnet) * rate(g))
        if tax != d(g["tax"]):
            yield ValidationError(f"tax is {tax}, not {d(g['tax'])}", path=["vat_groups", i, "tax"])
    t = bill["totals"]
    want = {
        "net": sum((d(s["net"]) for s in bill["sections"]), Decimal(0)),
        "vat": sum((d(g["tax"]) for g in bill["vat_groups"]), Decimal(0)),
        "prepaid": sum((d(p["amount"]) for p in bill.get("payments", [])), Decimal(0)),
    }
    want["gross"] = d(t["net"]) + d(t["vat"])
    want["payable"] = d(t["gross"]) - d(t["prepaid"])
    for k, v in want.items():
        if v != d(t[k]):
            yield ValidationError(f"{k} is {v}, not {d(t[k])}", path=["totals", k])


def jcs(value):
    """RFC 8785 for the documents contracts hold: strings, integers, booleans, null."""
    if isinstance(value, bool) or value is None:
        return json.dumps(value)
    if isinstance(value, int):
        if abs(value) > 2**53:
            raise ValueError("an integer beyond 2^53 has no exact JCS form")
        return str(value)
    if isinstance(value, float):
        raise ValueError("floats are refused: write decimals as strings (common/digest.md)")
    if isinstance(value, str):
        return json.dumps(value, ensure_ascii=False)
    if isinstance(value, list):
        return "[" + ",".join(jcs(v) for v in value) + "]"
    if isinstance(value, dict):
        keys = sorted(value, key=lambda k: k.encode("utf-16-be"))
        return "{" + ",".join(json.dumps(k, ensure_ascii=False) + ":" + jcs(value[k]) for k in keys) + "}"
    raise ValueError(f"not JSON: {type(value).__name__}")


def digest(document):
    return "sha256:" + hashlib.sha256(jcs(document).encode("utf-8")).hexdigest()


def flex_rules(key, doc):
    """What the flexibility profiles need beyond their schema (UFTP 3.1 § 2.6, § 3.8)."""
    isps = doc.get("isps", [])
    taken = set()
    for i, isp in enumerate(isps):
        span = set(range(isp["start"], isp["start"] + isp["duration"]))
        if taken & span:
            yield ValidationError(f"ISPs {sorted(taken & span)[:3]} appear twice", path=["isps", i, "start"])
        taken |= span
        if "min_power" in isp and isp["min_power"] > isp["max_power"]:
            yield ValidationError("min_power is above max_power", path=["isps", i, "min_power"])
    for i, option in enumerate(doc.get("options", [])):
        yield from flex_rules(key, {"isps": option["isps"]})
    if key == "flex-prognosis@1" and isps and taken != set(range(1, max(taken) + 1)):
        yield ValidationError("a D-Prognosis covers the day from ISP 1 without a gap", path=["isps"])
    if key != "flex-settlement@1":
        return
    for i, isp in enumerate(isps):
        o = isp["ordered_flex_power"]
        sign = (o > 0) - (o < 0)
        along = (isp["actual_power"] - isp["baseline_power"]) * sign
        delivered = min(max(along, 0), abs(o)) * sign
        deficiency = max(0, abs(o) - along)
        if isp["delivered_flex_power"] != delivered:
            yield ValidationError(f"delivered is {delivered} W by § 2.6, not {isp['delivered_flex_power']}",
                                  path=["isps", i, "delivered_flex_power"])
        if isp["power_deficiency"] != deficiency:
            yield ValidationError(f"deficiency is {deficiency} W by § 2.6, not {isp['power_deficiency']}",
                                  path=["isps", i, "power_deficiency"])
    if "settlement_digest" in doc:
        want = digest({k: v for k, v in doc.items() if k != "settlement_digest"})
        if doc["settlement_digest"] != want:
            yield ValidationError(f"settlement_digest is {want} over the document", path=["settlement_digest"])
    price, penalty, net = (Decimal(doc[k]["value"]) for k in ("price", "penalty", "net_settlement"))
    if price - penalty != net:
        yield ValidationError(f"net settlement is {price - penalty}, not {net}", path=["net_settlement"])


def register_rules(doc):
    """flex-register@1: ids are unique, every unit's provider is listed, qualifications run forward."""
    providers = [p["id"] for p in doc["providers"]]
    if len(providers) != len(set(providers)):
        yield ValidationError("a provider id appears twice", path=["providers"])
    seen = set()
    for i, unit in enumerate(doc["units"]):
        if unit["id"] in seen:
            yield ValidationError(f"unit {unit['id']} appears twice", path=["units", i, "id"])
        seen.add(unit["id"])
        if unit["provider"] not in providers:
            yield ValidationError(f"provider {unit['provider']} is not in the register", path=["units", i, "provider"])
    for kind in ("providers", "units"):
        for i, entry in enumerate(doc[kind]):
            for j, q in enumerate(entry.get("products", [])):
                if q.get("valid_until") and q["valid_until"] < q["valid_from"]:
                    yield ValidationError("the qualification ends before it starts",
                                          path=[kind, i, "products", j, "valid_until"])


EIC_ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ-"


def eic_ok(code):
    """The EIC check character (ENTSO-E EIC Implementation Guide § 7.1): weights 16 to 2
    over the first 15 characters, then 36 − (Σ − 1) mod 37; `-` is never a check character."""
    total = sum(EIC_ALPHABET.index(c) * (16 - i) for i, c in enumerate(code[:15]))
    n = 36 - (total + 36) % 37
    return n != 36 and EIC_ALPHABET[n] == code[15]


def quarters_of(day):
    """Quarter hours of a delivery day in Europe/Berlin: 92, 96 or 100."""
    from datetime import date, datetime, timedelta, timezone
    from zoneinfo import ZoneInfo
    berlin = ZoneInfo("Europe/Berlin")
    d = date.fromisoformat(day)
    start = datetime(d.year, d.month, d.day, tzinfo=berlin).astimezone(timezone.utc)
    nxt = d + timedelta(days=1)
    end = datetime(nxt.year, nxt.month, nxt.day, tzinfo=berlin).astimezone(timezone.utc)
    return int((end - start).total_seconds() // 900)


def fahrplan_rules(doc):
    """fahrplan-acceptance@1: EIC check characters, the day's quarters, the CNF's series."""
    if not eic_ok(doc["balance_group"]):
        yield ValidationError("the EIC check character is wrong", path=["balance_group"])
    n = quarters_of(doc["day"])
    for i, s in enumerate(doc.get("series", [])):
        if not eic_ok(s["counterparty"]):
            yield ValidationError("the EIC check character is wrong", path=["series", i, "counterparty"])
        for j, q in enumerate(s.get("quarters", [])):
            if not q["from"] <= q["to"] <= n:
                yield ValidationError(f"quarters run from 1 to {n} on {doc['day']}, forward",
                                      path=["series", i, "quarters", j])
    seen = set()
    for i, s in enumerate(doc.get("summary", [])):
        cp = s["counterparty"]
        if not eic_ok(cp):
            yield ValidationError("the EIC check character is wrong", path=["summary", i, "counterparty"])
        if cp == doc["balance_group"] or cp in seen:
            yield ValidationError("a counterparty appears once and is never the Bilanzkreis itself",
                                  path=["summary", i, "counterparty"])
        seen.add(cp)
        for k in ("sell_kw", "buy_kw"):
            if len(s[k]) != n:
                yield ValidationError(f"{doc['day']} has {n} quarters in Europe/Berlin, not {len(s[k])}",
                                      path=["summary", i, k])
    if doc["stage"] == "confirmed":
        codes = {r["code"] for r in doc["reasons"]}
        if "A06" in codes and "series" in doc:
            yield ValidationError("A06 confirms the schedule as submitted: no series changed", path=["series"])
        if codes & {"A07", "A08"} and "series" not in doc:
            yield ValidationError("a partly or wholly rejected schedule names its series", path=["reasons"])


def errors(key, document):
    found = sorted(validator(key).iter_errors(document), key=lambda e: list(e.path))
    if not found:
        found = list(semantic(document))
    if not found and key == "bill@1":
        found = list(bill_arithmetic(document))
    if not found and key == "flex-register@1":
        found = list(register_rules(document))
    if not found and key == "fahrplan-acceptance@1":
        found = list(fahrplan_rules(document))
    if not found and key.startswith("flex-") and key != "flex-register@1":
        found = list(flex_rules(key, document))
    return found


def check_documents(key, example_rel, invalid_rel):
    failures = 0
    example = load(example_rel)
    for e in errors(key, example):
        print(f"FAIL {key} example: {'/'.join(map(str, e.path))}: {e.message}")
        failures += 1
    cases = load(invalid_rel) if invalid_rel else []
    for case in cases:
        document = copy.deepcopy(example)
        document.update(case.get("set", {}))
        for k in case.get("drop", []):
            document.pop(k, None)
        if not errors(key, document):
            print(f"FAIL {key} accepted an invalid case: {case['why']}")
            failures += 1
    print(f"{'ok  ' if not failures else 'FAIL'} {key}: example conforms, {len(cases)} invalid cases refused")
    return failures


LABELS = {"public", "internal", "confidential", "restricted"}
CATEGORIES = {"non-sensitive", "standard", "sensitive", "special-category"}


def check_classification(key, entry):
    """CE-6: every profile says how its events are classified."""
    c = entry.get("classification")
    if not isinstance(c, dict) or c.get("dataclassification") not in LABELS:
        return [f"{key}: catalogue entry needs classification.dataclassification, one of {sorted(LABELS)}"]
    problems = []
    # dataregulation is a comma-separated list (data-classification extension).
    regulations = {r.strip() for r in str(c.get("dataregulation") or "").split(",") if r.strip()}
    if regulations and c.get("datacategory") not in CATEGORIES:
        problems.append(f"{key}: a regulated profile needs datacategory, one of {sorted(CATEGORIES)}")
    if c.get("dataclassification") == "public" and c.get("dataregulation"):
        problems.append(f"{key}: regulated personal data cannot be public")
    return problems


def check_catalog():
    failures = 0
    for entry in catalog.get("profile", []):
        key = f"{entry['name']}@{entry['version']}"
        for problem in check_classification(key, entry):
            print(f"FAIL {problem}")
            failures += 1
        failures += check_documents(key, entry["example"], entry.get("invalid"))
        for extra in entry.get("examples", []):
            for e in errors(key, load(extra)):
                print(f"FAIL {key} {extra}: {'/'.join(map(str, e.path))}: {e.message}")
                failures += 1
        if entry.get("examples"):
            print(f"ok   {key}: {len(entry['examples'])} more examples conform")
        if "digest" in entry:
            got = digest(load(entry["example"]))
            if got != entry["digest"]:
                print(f"FAIL {key} example digest is {got}, catalogue says {entry['digest']}")
                failures += 1
            else:
                print(f"ok   {key}: example digest {got[:19]}… reproduced")
        for doc in entry.get("document", []):
            failures += check_documents(f"{key}#{doc['defs']}", doc["example"], doc.get("invalid"))
    return failures


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--digest":
        for p in sys.argv[2:]:
            print(f"{digest(json.loads(Path(p).read_text()))}  {p}")
        sys.exit(0)
    if len(sys.argv) > 2:
        key, paths = sys.argv[1], sys.argv[2:]
        # a dataschema URN works too: urn:open-utility-stack:erasure:1:confirmation
        m = re.fullmatch(r"urn:open-utility-stack:([a-z0-9-]+):(\d+)(?::([a-z0-9-]+))?", key)
        if m:
            part = ""
            if m[3]:
                defs = schemas[f"{m[1]}@{m[2]}"].get("$defs", {})
                part = next(k for k, v in defs.items() if v.get("$id", "").endswith(":" + m[3]))
            key = f"{m[1]}@{m[2]}" + (f"#{part}" if part else "")
        bad = 0
        for p in paths:
            found = errors(key, json.loads(Path(p).read_text()))
            for e in found:
                print(f"{p}: {'/'.join(map(str, e.path)) or '(root)'}: {e.message}")
            bad += bool(found)
            if not found:
                print(f"{p} conforms to {key}")
        sys.exit(1 if bad else 0)
    sys.exit(1 if check_catalog() else 0)
