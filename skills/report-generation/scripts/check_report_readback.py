"""Read a saved report and compare its bytes with an independent receipt."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys


def readback(path, expected_sha, expected_bytes):
    digest = hashlib.sha256()
    total = 0
    try:
        with path.open("rb") as report:
            for chunk in iter(lambda: report.read(1024 * 1024), b""):
                digest.update(chunk)
                total += len(chunk)
    except FileNotFoundError:
        return {"status": "missing"}
    except OSError:
        return {"status": "unreadable"}
    observed_sha = digest.hexdigest()
    same = bool(total) and observed_sha == expected_sha
    if expected_bytes is not None:
        same = same and total == expected_bytes
    return {"status": "matched" if same else "different", "bytes": total, "sha256": observed_sha}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, help="Actual saved artifact to reopen")
    parser.add_argument("--sha256", required=True, help="Digest independently recorded for the expected artifact")
    parser.add_argument("--bytes", type=int, help="Expected serialized size, when recorded")
    args = parser.parse_args()
    if not re.fullmatch(r"[\da-fA-F]{64}", args.sha256, re.ASCII):
        parser.error("--sha256 must be a full hexadecimal SHA-256")
    if args.bytes is not None and args.bytes <= 0:
        parser.error("--bytes must be positive")
    result = readback(args.report, args.sha256.lower(), args.bytes)
    print(json.dumps(result))
    return 0 if result["status"] == "matched" else 1


if __name__ == "__main__":
    sys.exit(main())
