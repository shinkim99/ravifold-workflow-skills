"""Audit scholarly search replay metadata without calling providers."""

import argparse
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


SCHEMA = "scholarly-search-replay/1"
DOI = re.compile(r"10\.\d{4,9}/\S+\Z", re.ASCII)
DOI_PREFIX = re.compile(r"^(?:doi:\s*|https?://(?:dx\.)?doi\.org/)", re.I)


def required_text(record, key):
    value = record[key]
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{key} must be a nonempty string")
    return value


def source_url(record):
    value = required_text(record, "source_url")
    url = urlsplit(value)
    if url.scheme not in {"http", "https"} or not url.hostname or url.username or url.password:
        raise ValueError("source_url requires an HTTP(S) source without credentials")
    return value


def normalize_doi(value):
    if not isinstance(value, str):
        raise ValueError("DOI must be text or null")
    text = value.strip()
    bare = DOI_PREFIX.sub("", text, count=1)
    if bare != text:
        bare = unquote(bare)
    bare = bare.casefold()
    if not DOI.fullmatch(bare):
        raise ValueError("DOI is malformed")
    return bare


def inspect_attempt(attempt):
    label = required_text(attempt, "attempt")
    provider = required_text(attempt, "provider")
    original = required_text(attempt, "original_query")
    executed = required_text(attempt, "executed_query")
    endpoint = source_url(attempt)
    records = attempt["results"]
    if not isinstance(records, list):
        raise ValueError("results must be an array")
    doi_sources, unresolved = {}, []
    for record in records:
        origin = {"source_id": required_text(record, "source_id"), "source_url": source_url(record)}
        value = record.get("doi")
        if value is None:
            unresolved.append(origin)
            continue
        canonical = normalize_doi(value)
        doi_sources.setdefault(canonical, []).append(origin)
    return {"attempt": label, "provider": provider, "original_query": original,
            "executed_query": executed, "source_url": endpoint,
            "doi_sources": doi_sources, "without_doi": unresolved}


def audit(payload):
    if not isinstance(payload, dict) or payload.get("schema") != SCHEMA:
        raise ValueError(f"Expected schema {SCHEMA}")
    if not isinstance(payload.get("attempts"), list) or len(payload["attempts"]) < 2:
        raise ValueError("Provide the original attempt and at least one replay or fallback")
    attempts = [inspect_attempt(row) for row in payload["attempts"]]
    if len({row["attempt"] for row in attempts}) != len(attempts):
        raise ValueError("Attempt names must be unique")
    original, *followups = attempts
    expected = original["doi_sources"].keys()
    comparisons = []
    for row in followups:
        observed = row["doi_sources"].keys()
        comparisons.append({
            "attempt": row["attempt"],
            "original_query_preserved": row["original_query"] == original["original_query"],
            "provider_changed": row["provider"] != original["provider"],
            "executed_query_changed": row["executed_query"] != original["executed_query"],
            "shared_dois": sorted(expected & observed),
            "missing_dois": sorted(expected - observed),
            "additional_dois": sorted(observed - expected),
        })
    preserved = all(row["original_query_preserved"] for row in comparisons)
    return {"status": "checked" if preserved else "original_query_changed",
            "attempts": attempts, "comparisons": comparisons}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    args = parser.parse_args()
    try:
        result = audit(json.loads(args.evidence.read_text(encoding="utf-8-sig")))
        code = 0 if result["status"] == "checked" else 1
    except (OSError, ValueError, KeyError, TypeError) as error:
        result, code = {"status": "invalid_input", "error": str(error)}, 2
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return code


if __name__ == "__main__":
    sys.exit(main())
