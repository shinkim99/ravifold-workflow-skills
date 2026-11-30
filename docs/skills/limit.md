# Check a saved context reading against a threshold

[한국어](limit.ko.md) · [Collection](../collections/agent-operations.md)

`limit` checks a saved Context Meter JSON containing the measurement timestamp, recent input and effective capacity against a threshold. Use the Codex Context Meter for live session measurements. Live usage in Claude Cowork is unsupported.

## Try it

The fixture uses 799 tokens out of 1,000. Usage reads 79.9% and the 80% line is 800 tokens. A waiting reading stays waiting.

Run from the extracted skill directory.

```sh
python scripts/reading.py references/reading.json --threshold 80
```

## Save the current Codex measurement

Extract the [Codex Context Meter ZIP](https://github.com/shinkim99/codex-context-meter/releases/download/v0.1.2/codex-context-meter.zip) and the `limit` ZIP below. In Windows PowerShell, start from the directory that contains both skill folders. Use Python 3.11 or later for `limit`.

```powershell
$reading = python ./codex-context-meter/scripts/context_meter.py status --json
if ($LASTEXITCODE -eq 0) {
    Set-Content -LiteralPath meter.json -Value $reading -Encoding ascii
    python ./limit/scripts/reading.py meter.json --threshold 80
}
```

Run this from the Codex session being measured. A waiting reading stays waiting. `limit` preserves the observation timestamp and reports whether the saved reading reached the threshold.

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill limit
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/limit.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/limit/SKILL.md) · [Context Meter](https://github.com/shinkim99/codex-context-meter)
