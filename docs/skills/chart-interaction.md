# Keep the zoom position for each chart

[한국어](chart-interaction.ko.md) · [Collection](../collections/research-workbench.md)

Return to the same interval after switching from a trend chart to a distribution. Give each mode a numeric domain and use the returned interval when zooming, panning or resetting.

## Try it

On a 0–100 axis a 2× zoom about 50 returns 25–75. Panning right by 30 stops at 50–100. The Node.js tests check those intervals.

Run from the extracted skill directory.

```sh
node --test scripts/viewport.test.mjs
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill chart-interaction
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/chart-interaction.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/chart-interaction/SKILL.md)
