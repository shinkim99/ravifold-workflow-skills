"""Validate dotenv syntax and required names without displaying values."""

import argparse
from io import StringIO
import json
from pathlib import Path
import re

from dotenv.parser import parse_stream


KEY_NAME = re.compile(r"[A-Za-z_][A-Za-z_0-9]*\Z")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("check", "example"))
    parser.add_argument("path", type=Path)
    parser.add_argument("names", nargs="+")
    args = parser.parse_args()
    if not all(KEY_NAME.fullmatch(name) for name in args.names):
        parser.error("invalid required key name")
    names = list(dict.fromkeys(args.names))
    try:
        if args.mode == "example":
            with args.path.open("x", encoding="utf-8", newline="\n") as stream:
                stream.writelines(f"{name}=\n" for name in names)
            print(json.dumps({"status": "written", "count": len(names)}))
            return 0
        payload = args.path.read_bytes()
        if payload.startswith(b"\xef\xbb\xbf"):
            print(json.dumps({"status": "utf8_bom"}))
            return 2
        entries = list(parse_stream(StringIO(payload.decode("utf-8"))))
        bad_lines = [entry.original.line for entry in entries if entry.error]
        if bad_lines:
            print(json.dumps({"status": "invalid_syntax", "lines": bad_lines}))
            return 2
        values = {entry.key: entry.value for entry in entries if entry.key is not None}
    except (OSError, UnicodeError):
        print(json.dumps({"status": "file_error"}))
        return 2
    missing = [name for name in names if not values.get(name)]
    print(json.dumps({"status": "missing" if missing else "complete", "missing": missing}))
    return int(bool(missing))


if __name__ == "__main__":
    raise SystemExit(main())
