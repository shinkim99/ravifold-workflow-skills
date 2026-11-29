"""Screen local document metadata and reconcile precomputed grade evidence."""

import argparse
import json
from pathlib import Path


def terms(values):
    if not isinstance(values, list) or any(not isinstance(value, str) or not value.strip() for value in values):
        raise ValueError("expected a list of nonempty terms")
    return [value.strip().casefold() for value in values]


def screen(payload):
    include, exclude, classes = (terms(payload[key]) for key in ("include", "exclude", "classes"))
    grades = payload["grades"]
    observed = set()
    rows = []
    for doc in payload["documents"]:
        identifier = doc["id"]
        if not isinstance(identifier, str) or not identifier.strip() or identifier in observed:
            raise ValueError("document IDs must be nonempty and unique")
        observed.add(identifier)
        content = doc["text"].casefold()
        negative = [term for term in exclude if term in content]
        positive = [term for term in include if term in content]
        matched = [code for code in terms(doc["class_codes"]) if any(code.startswith(prefix) for prefix in classes)]
        passed = not negative and (bool(positive or matched) or not (include or classes))
        row = {"id": identifier, "included": positive, "excluded": negative, "classes": matched,
               "status": "pending" if passed else "excluded"}
        if identifier in grades:
            review = grades[identifier]
            if not passed or review["grade"] not in ("A", "B", "C", "D") or not review["evidence"].strip():
                raise ValueError(f"unusable supplied review for {identifier}")
            row.update(status="reviewed", grade=review["grade"], evidence=review["evidence"])
        rows.append(row)
    if set(grades) - observed:
        raise ValueError("grades include unknown documents")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(screen(json.loads(args.input.read_text(encoding="utf-8"))), indent=2))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        parser.exit(2, f"{error}\n")


if __name__ == "__main__":
    main()
