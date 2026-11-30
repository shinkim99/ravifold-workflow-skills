# Preview a catalog entry for a verified skill ZIP

[한국어](oss-radar-register-skill.ko.md) · [Collection](../collections/agent-operations.md)

Supply an existing catalog, proposed row and ZIP when a skill is released. The preview checks the pinned release URL and trusted checksum, then prints the catalog with the matching name and runtime updated.

## Try it

The demo registers a skill, updates its description and checks that there is still one row for that runtime. A mismatched expected checksum is rejected.

Run from the extracted skill directory.

```sh
python scripts/catalog.py --demo
```

## From package validation to catalog preview

Before running `oss-radar-register-skill`, use [Skill Package Validator](https://github.com/shinkim99/skill-package-validator) to check the archive layout and references. Get the archive and `SHA256SUMS.txt` from the same pinned release. Use that release digest for both the validator's `--sha256` and the proposed row's `sha256`.

```sh
python validate_package.py chart-render.zip --sha256 EXPECTED_SHA256
python catalog.py catalog.json proposed-row.json chart-render.zip
```

Run the second command after validation passes. The proposed row contains `name`, `runtime`, `description`, `download`, and `sha256`. Point each command to the script in its extracted skill's `scripts/` folder. Review the resulting catalog JSON to confirm the updated row. The workflow was verified with the public [chart-render v0.2.2 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/tag/chart-render-v0.2.2).

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill oss-radar-register-skill
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/oss-radar-register-skill.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/oss-radar-register-skill/SKILL.md)
