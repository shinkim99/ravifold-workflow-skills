import argparse
import json
import re
from pathlib import Path


FIELDS = ("request_id", "plan_sha256", "step_id", "runtime", "executor", "project")


def compare(expected, observed):
    for key in FIELDS:
        if not isinstance(expected.get(key), str) or not expected[key].strip():
            raise ValueError(f"expected {key} is required")
    if not re.fullmatch("[a-f0-9]{64}", expected["plan_sha256"]):
        raise ValueError("expected plan_sha256 must be lowercase SHA-256")
    missing = [key for key in FIELDS if not observed.get(key)]
    mismatch = [key for key in FIELDS if key not in missing and observed[key] != expected[key]]
    return {"matches": not missing and not mismatch, "missing": missing, "mismatch": mismatch}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Compare a handoff plan and receipt")
    p.add_argument("record", nargs="?", type=Path)
    p.add_argument("--demo", action="store_true")
    a = p.parse_args()
    if a.demo:
        row = dict(zip(FIELDS, ("demo-1", "0" * 64, "step-1", "claude-code", "reviewer", "demo")))
        assert compare(row, row)["matches"]
        result = compare(row, row | {"plan_sha256": "1" * 64})
        assert result["mismatch"] == ["plan_sha256"]
        print("Matched receipt and stale plan verified")
    elif a.record:
        try:
            data = json.loads(a.record.read_text(encoding="utf-8"))
            result = compare(data["expected"], data["observed"])
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as err:
            p.error(str(err))
        print(json.dumps(result))
        raise SystemExit(0 if result["matches"] else 1)
    else:
        p.error("supply a record or --demo")
