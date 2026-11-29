# Price model calls by stage

[한국어](api-cost-tracking.ko.md) · [Collection](../collections/agent-operations.md)

Supply your rate card and usage rows to see what drafting and review each cost. Rows for models missing from the rate card appear in a separate list with their row numbers.

## Try it

At the example rates, drafting costs USD 0.0060 and review costs USD 0.0038. Together they cost USD 0.0098.

Run from the extracted skill directory.

```sh
python scripts/calculate.py references/rates.json references/usage.json
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill api-cost-tracking
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/api-cost-tracking.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/api-cost-tracking/SKILL.md)
