# Compare DOI coverage across literature searches

[한국어](scholarly-api-search.ko.md) · [Collection](../collections/research-workbench.md)

Keep the original query, provider-specific query and result provenance for Crossref and Europe PMC. Replay a saved record to see shared, missing and additional DOIs.

## Try it

In the offline fixture an uppercase DOI URL and a bare DOI for the same work count as one shared match. Records without a DOI remain visible separately.

Run from the extracted skill directory.

```sh
python scripts/check_search_replay.py references/replay.json
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill scholarly-api-search
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/scholarly-api-search.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/scholarly-api-search/SKILL.md)
