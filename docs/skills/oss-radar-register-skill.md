# Preview a catalog entry for a verified skill ZIP

[한국어](oss-radar-register-skill.ko.md) · [Collection](../collections/agent-operations.md)

Supply an existing catalog, proposed row and ZIP when a skill is released. The preview checks the pinned release URL and trusted checksum, then prints the catalog with the matching name and runtime updated.

## Try it

The demo registers a skill, updates its description and checks that there is still one row for that runtime. A mismatched expected checksum is rejected.

Run from the extracted skill directory.

```sh
python scripts/catalog.py --demo
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill oss-radar-register-skill
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/oss-radar-register-skill.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/oss-radar-register-skill/SKILL.md)
