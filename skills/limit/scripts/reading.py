import argparse
from datetime import datetime
import json
from pathlib import Path


def summarize(data, threshold):
    if data.get("status") == "waiting":
        return {"status": "waiting"}
    used, capacity = data["input"], data["capacity"]
    when = datetime.fromisoformat(data["measuredAt"])
    if type(used) is not int or used < 0 or type(capacity) is not int or capacity < 1 or when.tzinfo is None:
        raise ValueError("expected measured token counts and a timezone-aware observation time")
    line = (capacity * threshold + 99) // 100
    return {"status": "measured", "input": used, "capacity": capacity, "percent": f"{used / capacity:.1%}",
            "measuredAt": when.isoformat(), "threshold_tokens": line, "at_threshold": used >= line}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Summarize saved Context Meter data")
    p.add_argument("measurement", type=Path)
    p.add_argument("--threshold", type=int, default=80)
    args = p.parse_args()
    if not 1 <= args.threshold <= 100:
        p.error("threshold must be between 1 and 100")
    try:
        result = summarize(json.loads(args.measurement.read_text(encoding="utf-8")), args.threshold)
    except (OSError, KeyError, ValueError, TypeError) as err:
        p.error(str(err))
    print(json.dumps(result))
