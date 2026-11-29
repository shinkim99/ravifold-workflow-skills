"""Render one view from normalized measurements and print a shared summary."""

import argparse
import json
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def numeric(value):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError("expected a finite JSON number")
    return value


def render(source, output, view):
    if output.suffix.lower() not in {".png", ".svg"}:
        raise ValueError("output file needs a .png or .svg suffix")
    payload = json.loads(source.read_text(encoding="utf-8"))
    if payload["schema"] != "measurement-records/1" or payload["units"] != {"elapsed_s": "s", "temperature_c": "°C"}:
        raise ValueError("expected measurement-records/1 with seconds and °C")
    records = [(numeric(row["elapsed_s"]), math.nan if row["temperature_c"] is None
                else numeric(row["temperature_c"])) for row in payload["records"]]
    records.sort(key=lambda point: point[0])
    observed = [value for _, value in records if not math.isnan(value)]
    if not observed:
        raise ValueError("no observed temperatures")
    skipped = len(records) - len(observed)
    fig, axes = plt.subplots(layout="constrained")
    try:
        if view == "trend":
            x, y = zip(*records)
            axes.plot(x, y, marker="o")
            axes.set(xlabel="Elapsed time (s)", ylabel="Temperature (°C)")
        else:
            axes.hist(observed, bins="auto")
            axes.set(xlabel="Temperature (°C)", ylabel="Count")
        axes.set(title=f"{len(observed)} observations, {skipped} missing")
        metadata = {"Description": "Source schema measurement-records/1"}
        with output.open("xb") as stream:
            fig.savefig(stream, format=output.suffix[1:].lower(), metadata=metadata)
    finally:
        plt.close(fig)
    return {"observed": len(observed), "missing": skipped, "min_c": min(observed), "max_c": max(observed)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--view", choices=("trend", "distribution"), required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(render(args.source, args.output, args.view)))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
