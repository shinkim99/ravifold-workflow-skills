# Screen a document set before recording grades

[한국어](keyword-grade-screening.ko.md) · [Collection](../collections/research-workbench.md)

Apply inclusion terms, exclusions and classification prefixes to document records. Attach a grade and its evidence when a separate review is supplied, and keep other eligible documents pending.

## Try it

Of the three fixture records, a receives grade A, b passes by classification and awaits review, and c is excluded by a negative term.

Run from the extracted skill directory.

```sh
python scripts/screen.py references/fixture.json
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill keyword-grade-screening
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/keyword-grade-screening.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/keyword-grade-screening/SKILL.md)
