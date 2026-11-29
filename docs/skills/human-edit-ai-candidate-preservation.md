# Keep a human edit when the AI draft arrives late

[한국어](human-edit-ai-candidate-preservation.ko.md) · [Collection](../collections/change-and-editing.md)

Let someone keep editing while a generator runs. Manual saves carry the revision the editor saw. Generated drafts receive a candidate ID and can be applied after review.

## Try it

In the demo the human text survives the late draft, and stale saves and approvals are rejected. The example uses one in-memory writer.

Run from the extracted skill directory.

```sh
python -B scripts/document.py
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill human-edit-ai-candidate-preservation
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/human-edit-ai-candidate-preservation-v0.2.1/human-edit-ai-candidate-preservation.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/human-edit-ai-candidate-preservation-v0.2.1/SHA256SUMS.txt) · [Skill instructions](../../skills/human-edit-ai-candidate-preservation/SKILL.md)
