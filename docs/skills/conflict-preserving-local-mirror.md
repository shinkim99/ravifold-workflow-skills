# Preview how two edited copies would merge

[한국어](conflict-preserving-local-mirror.ko.md) · [Collection](../collections/change-and-editing.md)

One colleague updated the owner and another changed the date. Supply the common base and both edited files to preview the combined text with Git’s three-way merge.

## Try it

Edits on separate lines combine. Competing edits to one line show conflict markers. The three inputs retain their bytes. The demo exercises copy preservation; the skill instructions include the preview command.

Run from the extracted skill directory.

```sh
python -B scripts/reconcile.py --demo
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill conflict-preserving-local-mirror
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/conflict-preserving-local-mirror-v0.2.1/conflict-preserving-local-mirror.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/conflict-preserving-local-mirror-v0.2.1/SHA256SUMS.txt) · [Skill instructions](../../skills/conflict-preserving-local-mirror/SKILL.md)
