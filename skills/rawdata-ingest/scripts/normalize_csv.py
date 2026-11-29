"""Map two example CSV schemas to a shared measurement record."""

import argparse
import csv
import json
import math
from pathlib import Path


FORMATS = (("elapsed_s", "temperature_c"), ("elapsed_ms", "temperature_k"))
DELIMITERS = {"comma": ",", "tab": "\t", "semicolon": ";"}


def number(value):
    result = float(value)
    if not math.isfinite(result):
        raise ValueError("expected a finite number")
    return result


def normalize(source, delimiter=","):
    with source.open(encoding="utf-8-sig", newline="") as stream:
        table = csv.DictReader(stream, delimiter=delimiter)
        headers = table.fieldnames or []
        matches = [pair for pair in FORMATS if set(pair).issubset(headers)]
        if len(headers) != len(set(headers)) or len(matches) != 1:
            raise ValueError("CSV needs one unambiguous supported header pair")
        elapsed, temperature = matches[0]
        records = []
        for row in table:
            try:
                if None in row or any(value is None for value in row.values()):
                    raise ValueError("column count differs from the header")
                seconds = number(row[elapsed])
                value = row[temperature].strip()
                celsius = number(value) if value else None
                if elapsed == "elapsed_ms":
                    seconds /= 1000
                    if celsius is not None:
                        celsius = round(celsius - 273.15, 12)
                records.append({"elapsed_s": seconds, "temperature_c": celsius})
            except ValueError as error:
                raise ValueError(f"line {table.line_num}: {error}") from error
    if not records:
        raise ValueError("CSV has no measurement rows")
    return {"schema": "measurement-records/1", "units": {"elapsed_s": "s", "temperature_c": "°C"},
            "records": sorted(records, key=lambda row: row["elapsed_s"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--delimiter", choices=DELIMITERS, default="comma",
                        help="Column separator in the source export (default: comma)")
    args = parser.parse_args()
    try:
        result = normalize(args.source, DELIMITERS[args.delimiter])
        with args.output.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    except (OSError, csv.Error, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
