# Check a saved context reading against a threshold

[한국어](limit.ko.md) · [Collection](../collections/agent-operations.md)

Read a saved Context Meter JSON containing the timestamp, recent input and effective capacity. Select a threshold to calculate its token count and whether the reading reached it. For a live popup, open Context Meter from the project home page.

## Try it

The fixture uses 799 tokens out of 1,000. Usage reads 79.9% and the 80% line is 800 tokens. A waiting reading stays waiting.

Run from the extracted skill directory.

```sh
python scripts/reading.py references/reading.json --threshold 80
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill limit
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/limit.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/limit/SKILL.md) · [Context Meter](https://github.com/shinkim99/codex-context-meter)
