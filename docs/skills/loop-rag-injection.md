# Verify the exact source passage behind a citation

[한국어](loop-rag-injection.ko.md) · [Collection](../collections/agent-operations.md)

Trace a passage supplied to an agent back to its source. Provide a project-relative path, file digest, byte offsets and task ID to obtain a receipt for the selected bytes.

## Try it

The demo verifies a passage digest and rejects a selection extending beyond the file. Offsets count bytes, including in UTF-8 text.

Run from the extracted skill directory.

```sh
python scripts/receipt.py --demo
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill loop-rag-injection
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/loop-rag-injection.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/loop-rag-injection/SKILL.md)
