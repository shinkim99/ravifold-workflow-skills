# Ravifold

[한국어](README.ko.md)

Check what changed after your coding agent edits a project, and see how much context is left during a long session.

## Refactor for Change

Do you edit two files every time you change the JSON format for search and status? Give the agent **one change you expect to make next** and rehearse it on both versions of the code. In the example, four HTTP routes keep their original responses, and the next change touches **one file instead of two**.

> “Append a newline to every JSON response. Show me which files you had to edit before and after the refactor, and what the endpoints returned.”

[See the results and install this skill](docs/skills/refactor-for-change.md) · [Run the example](skills/refactor-for-change/scripts/rehearsal.py)

## Context Meter

Check the latest context reading before continuing a long Codex session. A small Windows popup shows the remaining tokens. The larger panel also shows **how far you are from the 80% reference line**. At 363,523 tokens out of an effective 475,000, you have 111,477 tokens left and 16,477 before that line. **Claude Cowork is unsupported.**

After installation, open the popup with `$codex-context-meter popup` in Codex.

[See the popup and installation guide](https://github.com/shinkim99/codex-context-meter) · [Download for Codex](https://github.com/shinkim99/codex-context-meter/releases/download/v0.1.2/codex-context-meter.zip) · [Check a saved JSON reading](docs/skills/limit.md)

<details>
<summary>View the remaining tokens and the 80% line in the panel</summary>

![Context Meter panel showing recent input and remaining tokens](https://raw.githubusercontent.com/shinkim99/codex-context-meter/v0.1.2/docs/context-headroom.png)

</details>

## Chart Render · From equipment CSV to trend and distribution charts

The `chart-render` skill ships with the CSV adapter from `rawdata-ingest`. Export PNG and SVG from time and temperature CSV or normalized JSON, then check that both views agree on observation count, missing count, and temperature range.

[Worked example and installation](docs/skills/chart-render.md) · [Bundle ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/chart-render-v0.2.2/chart-render.zip)

## Skill collections

- [Research data and reporting](docs/collections/research-workbench.md) · Normalize equipment CSV files, chart the same measurements, and verify the saved report. Compare literature searches by DOI while retaining each provider record.
- [Code changes and edit preservation](docs/collections/change-and-editing.md) · Verify a refactor against the current behavior, preserve divergent edits, and keep late responses from overwriting current results.
- [Application UI and delivery](docs/collections/app-delivery.md) · Prepare application themes, branding, settings, and authentication integration. Verify deployment assets and the packaged Windows executable.
- [Agent workflow operations](docs/collections/agent-operations.md) · Prepare project instructions, read model usage and costs, and verify handoffs and the selected source evidence.

[Workflow archive and checksums](https://github.com/shinkim99/ravifold-workflow-skills/releases/tag/v0.2.0)

## More Ravifold tools

### Research Audit Skills

Audit completed battery cycles and the mass basis used for discharge capacity. Review CNT conductivity by measurement direction and independent specimens. [Examples and installation](https://github.com/shinkim99/ravifold-research-skills)

### Skill Package Validator

Verify a release folder in one command. Check the expected ZIPs and checksums, then find missing references or unclosed code blocks before uploading. [Examples and installation](https://github.com/shinkim99/skill-package-validator)

[Rebuild Studio skill definitions](rebuild-studio-skills/README.md) are available separately and require access to the Rebuild Studio application.

![Ravifold](docs/ravifold-cover.webp)
