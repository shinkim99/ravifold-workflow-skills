# Verify the report that actually reached disk

[한국어](report-generation.ko.md) · [Collection](../collections/research-workbench.md)

Render Markdown from a JSON report containing edits, reviews and citations. Keep the producer receipt and compare it with the saved file before handing the report to someone else.

## Try it

Run the two commands in sequence to verify the saved bytes. A one-byte edit changes the digest even when the length is identical. An absent file yields missing.

Run from the extracted skill directory.

```sh
python scripts/render_report.py references/report.json report.md > receipt.json
python scripts/check_report_readback.py report.md --receipt receipt.json
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill report-generation
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/report-generation-v0.2.1/report-generation.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/report-generation-v0.2.1/SHA256SUMS.txt) · [Skill instructions](../../skills/report-generation/SKILL.md)
