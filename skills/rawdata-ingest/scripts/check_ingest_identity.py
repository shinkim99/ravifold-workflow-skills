"""Compare local raw bytes and metadata with a prior ingest manifest."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import sys


SCHEMA = "raw-ingest-audit/1"
SHA = re.compile(r"[a-fA-F0-9]{64}\Z", re.ASCII)


def digest_file(path):
    h = sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def digest_metadata(value):
    if not isinstance(value, dict):
        raise ValueError("metadata must be a JSON object")
    packed = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    return sha256(packed.encode("utf-8")).hexdigest()


def sha_field(record, field):
    value = record[field]
    if not isinstance(value, str) or not SHA.fullmatch(value):
        raise ValueError(f"{field} must be a SHA-256")
    return value.lower()


def identity(record):
    name = record["dataset_id"]
    if not isinstance(name, str) or not name.strip():
        raise ValueError("dataset_id must be a nonempty string")
    return name


def check(raw_file, evidence):
    if not isinstance(evidence, dict) or evidence.get("schema") != SCHEMA:
        raise ValueError(f"Expected schema {SCHEMA}")
    if not isinstance(evidence.get("existing"), list):
        raise ValueError("existing must be an array from the prior manifest")
    existing = {}
    for entry in evidence["existing"]:
        key = identity(entry)
        if key in existing:
            raise ValueError("Duplicate dataset_id in prior manifest")
        existing[key] = (sha_field(entry, "raw_sha256"), sha_field(entry, "metadata_sha256"))
    candidate = evidence["candidate"]
    key = identity(candidate)
    actual = digest_file(raw_file)
    metadata = digest_metadata(candidate["metadata"])
    same_bytes = sorted(other for other, pair in existing.items() if other != key and pair[0] == actual)
    if sha_field(candidate, "metadata_source_sha256") != actual:
        status = "metadata_source_mismatch"
    elif key in existing:
        prior_raw, prior_metadata = existing[key]
        if actual != prior_raw:
            status = "changed_raw"
        elif metadata != prior_metadata:
            status = "changed_metadata"
        else:
            status = "duplicate"
    elif same_bytes:
        status = "same_bytes_other_id"
    else:
        status = "new"
    return {"status": status, "dataset_id": key, "raw_sha256": actual,
            "metadata_sha256": metadata, "other_ids_with_same_bytes": same_bytes}


def unique_keys(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError(f"Duplicate input field: {key}")
        fields[key] = value
    return fields


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw_file", type=Path)
    parser.add_argument("evidence", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.evidence.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)
        result = check(args.raw_file, payload)
        code = 0 if result["status"] in {"new", "duplicate"} else 1
    except (OSError, KeyError, TypeError, ValueError) as error:
        result, code = {"status": "invalid_input", "error": str(error)}, 2
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return code


if __name__ == "__main__":
    sys.exit(main())
