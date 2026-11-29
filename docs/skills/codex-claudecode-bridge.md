# Match a handoff receipt to the approved plan

[한국어](codex-claudecode-bridge.ko.md) · [Collection](../collections/agent-operations.md)

Check that a handoff reached the intended executor with the approved revision. Supply expected and observed JSON records to compare the request, plan digest, step, runtime, executor and project.

## Try it

The demo accepts a matching receipt and identifies plan_sha256 when the receipt carries a stale plan digest. The comparison runs locally on the supplied records.

Run from the extracted skill directory.

```sh
python scripts/compare.py --demo
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill codex-claudecode-bridge
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/codex-claudecode-bridge.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/codex-claudecode-bridge/SKILL.md)
