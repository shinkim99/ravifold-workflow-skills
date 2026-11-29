# Restore saved browser records and favorites

[한국어](data-library.ko.md) · [Collection](../collections/research-workbench.md)

Export a measurement list from IndexedDB and import it later. Imports update matching IDs and preserve unrelated records and the favorite flag carried by each record.

## Try it

Start the local server from the skill directory and visit /references/demo.html. The demo checks a favorite through a round trip and verifies that an invalid import leaves existing data intact.

Run from the extracted skill directory.

```sh
python -m http.server 8000 --bind 127.0.0.1
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill data-library
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/data-library.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/data-library/SKILL.md)
