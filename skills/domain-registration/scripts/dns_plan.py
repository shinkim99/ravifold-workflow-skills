import argparse
from ipaddress import ip_address
import json
from pathlib import Path
import re


LABEL = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\Z")


def hostname(value):
    name = value.rstrip(".").lower()
    if len(name) > 253 or "." not in name or not all(LABEL.fullmatch(label) for label in name.split(".")):
        raise ValueError("invalid absolute DNS name")
    return name


def rows(payload):
    zone = hostname(payload["zone"])
    result, types = set(), {}
    for item in payload["records"]:
        name = hostname(item["name"])
        kind = item["type"]
        ttl = item["ttl"]
        if name != zone and not name.endswith("." + zone):
            raise ValueError("record is outside the declared zone")
        if type(ttl) is not int or ttl < 0:
            raise ValueError("invalid TTL")
        if kind in {"A", "AAAA"}:
            addr = ip_address(item["value"])
            if addr.version != (4 if kind == "A" else 6):
                raise ValueError("IP version and record type differ")
            value = str(addr)
        elif kind == "CNAME":
            value = hostname(item["value"])
            if name == zone or name == value:
                raise ValueError("example supports CNAMEs on non-apex labels only and requires a different target")
        else:
            raise ValueError("expected A, AAAA, or CNAME")
        result.add((name, kind, value, ttl))
        types.setdefault(name, []).append(kind)
    if any("CNAME" in kinds and len(kinds) != 1 for kinds in types.values()):
        raise ValueError("a CNAME must be the only supplied record for its name")
    return zone, result


def compare(plan, observed):
    zone, intended = rows(plan)
    other, seen = rows(observed)
    if other != zone:
        raise ValueError("observation is for a different zone")
    return {"matches": intended == seen, "missing": sorted(intended - seen), "additional": sorted(seen - intended)}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Validate a DNS reconciliation plan")
    p.add_argument("plan", nargs="?", type=Path)
    p.add_argument("--observed", type=Path)
    p.add_argument("--demo", action="store_true")
    a = p.parse_args()
    try:
        if a.demo:
            entry = {"name": "site.example.com", "type": "A", "value": "192.0.2.10", "ttl": 300}
            plan = {"zone": "example.com", "records": [entry]}
            diff = compare(plan, plan | {"records": [entry | {"value": "192.0.2.20"}]})
            assert compare(plan, plan)["matches"] and len(diff["missing"]) == 1 and len(diff["additional"]) == 1
            print(json.dumps(diff))
        elif a.plan:
            plan = json.loads(a.plan.read_text(encoding="utf-8"))
            if a.observed:
                result = compare(plan, json.loads(a.observed.read_text(encoding="utf-8")))
                print(json.dumps(result))
                raise SystemExit(0 if result["matches"] else 1)
            zone, records = rows(plan)
            print(json.dumps({"zone": zone, "records": sorted(records)}))
        else:
            p.error("supply a plan or --demo")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as err:
        p.error(str(err))
