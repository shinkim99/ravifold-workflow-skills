# Generate project instructions and check for edits

[한국어](instruction-file-generation.ko.md) · [Collection](../collections/agent-operations.md)

Generate AGENTS.md or CLAUDE.md from the project purpose, entry point and verification commands. Add --verify to the same invocation to check a file after someone edits it.

## Try it

Run the example in a new directory and repeat it with --verify to see matched. An edit yields different; an absent file yields missing.

Run from the extracted skill directory.

```sh
python scripts/generate.py --kind AGENTS --purpose "Analyze samples" --entry "python app.py" --check "python -m unittest" --output AGENTS.md
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill instruction-file-generation
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/instruction-file-generation-v0.2.1/instruction-file-generation.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/instruction-file-generation-v0.2.1/SHA256SUMS.txt) · [Skill instructions](../../skills/instruction-file-generation/SKILL.md)
