# Start an analysis project from verified template files

[한국어](raphael-project-assembly.ko.md) · [Collection](../collections/agent-operations.md)

Start an analysis with a known pair of source and test files. The assembler verifies template bytes against a manifest and writes the analysis function, tests and a receipt into a new directory.

## Try it

After creating the folder, run python -m unittest discover -s tests inside it. The test includes zero and ten, skips a missing reading and verifies a mean of five.

Run from the extracted skill directory.

```sh
python scripts/assemble.py new-analysis
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill raphael-project-assembly
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/raphael-project-assembly.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/raphael-project-assembly/SKILL.md)
