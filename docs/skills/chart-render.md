# Plot a trend without losing acquisition order

[한국어](chart-render.ko.md) · [Collection](../collections/research-workbench.md)

Turn a measurement JSON with elapsed time and temperature into PNG or SVG. Missing temperatures create gaps in the trend and are excluded from the histogram. Requires Matplotlib.

## Try it

Three readings at the same timestamp retain their input order, including a sequence of 20, 0 and 15. The bundled fixture reports two observations and one missing value.

Run from the extracted skill directory.

```sh
python scripts/render_chart.py references/measurements.json trend.svg --view trend
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill chart-render
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/chart-render-v0.2.1/chart-render.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/chart-render-v0.2.1/SHA256SUMS.txt) · [Skill instructions](../../skills/chart-render/SKILL.md)
