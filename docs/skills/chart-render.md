# Plot equipment CSV as a trend and distribution

[한국어](chart-render.ko.md) · [Collection](../collections/research-workbench.md)

The `chart-render` skill exports trend and distribution charts. The bundle includes the [rawdata-ingest adapter](rawdata-ingest.md) for raw CSV. If your input already uses `measurement-records/1` JSON, send it directly to the renderer. Requires Python and Matplotlib.

## Try it

Run from the extracted `chart-render` folder.

```sh
python scripts/normalize_csv.py references/measurements.csv normalized.json
python scripts/render_chart.py normalized.json trend.png --view trend
python scripts/render_chart.py normalized.json distribution.svg --view distribution
```

Both runs report two observations, one missing value, and a range of 0–20.5°C. The observed zero stays in the count, and the missing value leaves a gap in the trend. Readings sharing a timestamp keep their input order.

CSV headers can use seconds and Celsius (`elapsed_s`, `temperature_c`) or milliseconds and Kelvin (`elapsed_ms`, `temperature_k`). Use `--delimiter tab` or `--delimiter semicolon` for those exports. Give normalized files and charts new output names.

## Optional · Record the chart results in a report

For a report, copy the chart command's observation count, missing count, and range into `summary`. Write the interpretation in `analysis` and link the normalized JSON and rendered chart in `references`. Follow the [report-generation](report-generation.md) example to render Markdown and check the saved file against the producer's receipt. This manual handoff and SHA-256 readback were verified with the public synthetic fixture.

## Install this skill

Extract the ZIP and move the `chart-render` folder containing `SKILL.md` into your agent's skill directory. Use the standalone [rawdata-ingest skill](rawdata-ingest.md) to audit source-file hashes and duplicate imports.

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/chart-render-v0.2.2/chart-render.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/chart-render-v0.2.2/SHA256SUMS.txt) · [Skill instructions](../../skills/chart-render/SKILL.md)
