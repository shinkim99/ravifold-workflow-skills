# Keep late reads from replacing fresh status

[한국어](generation-guarded-status-cache.ko.md) · [Collection](../collections/change-and-editing.md)

Use this when an old status reappears after refresh or restart. The cache coalesces concurrent reads and prevents a read started before invalidation from refilling the new cache.

## Try it

The Node.js 24 tests resolve old and new requests in different orders. They also check that a response arriving after the view stops does not update the screen.

Run from the extracted skill directory.

```sh
node --test scripts/cache.test.mts
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill generation-guarded-status-cache
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/generation-guarded-status-cache.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/generation-guarded-status-cache/SKILL.md)
