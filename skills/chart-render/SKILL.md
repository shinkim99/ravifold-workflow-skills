---
name: chart-render
description: Turn equipment CSV or normalized time and temperature records into matching trend and distribution charts. Use for comparing chart values and exporting PNG or SVG.
---

# Chart rendering

Select a view based on the question. Use a distribution for the spread of observed values, a trend for elapsed time, and a table for exact values. Reuse the measurements and units accepted by ingestion. Keep recorded zeroes. Treat null as a gap in a trend and exclude it from distribution counts. Display skipped row counts. Keep filters and unit selection consistent when the user switches views.

The renderer consumes `measurement-records/1` JSON with `units` and `records` containing `elapsed_s` and `temperature_c`. Install Matplotlib in your environment. For raw measurements, normalize the CSV with the `rawdata-ingest` adapter shipped in the chart release ZIP. In a repository checkout, the same adapter and its sample are in `skills/rawdata-ingest`. Run from the extracted `chart-render` folder:

```sh
python scripts/normalize_csv.py references/measurements.csv normalized.json
python scripts/render_chart.py normalized.json trend.png --view trend
python scripts/render_chart.py normalized.json distribution.svg --view distribution
```

The adapter accepts seconds and Celsius or milliseconds and Kelvin. Select `--delimiter tab` or `--delimiter semicolon` for those formats. For already-normalized input, pass the JSON directly to the renderer. You can try this route with the included [normalized fixture](references/measurements.json):

```sh
python scripts/render_chart.py references/measurements.json trend.png --view trend
python scripts/render_chart.py references/measurements.json distribution.svg --view distribution
```

The trend view sorts by elapsed time and keeps the supplied row order for observations sharing a timestamp. This preserves the recorded sequence when a logger writes several readings in one clock tick.

The renderer prints the same data range and observation count for either view. It adds human-readable provenance metadata to PNG. Check displayed units and source counts, then open both exports. CSV exports intended for desktop Excel can use a UTF-8 BOM if the consuming workflow requires it.
