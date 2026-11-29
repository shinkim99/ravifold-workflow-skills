# Normalize measurement tables with different delimiters and units

[한국어](rawdata-ingest.ko.md) · [Collection](../collections/research-workbench.md)

Convert supported time and temperature exports to JSON in seconds and degrees Celsius. The adapter recognizes explicit column signatures, converts units and preserves the distinction between zero and a missing reading.

## Try it

The same two rows produced the same records in comma, tab and semicolon exports. Set --delimiter tab or --delimiter semicolon for those formats.

Run from the extracted skill directory.

```sh
python scripts/normalize_csv.py references/measurements.csv measurements.json
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill rawdata-ingest
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/rawdata-ingest-v0.2.1/rawdata-ingest.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/rawdata-ingest-v0.2.1/SHA256SUMS.txt) · [Skill instructions](../../skills/rawdata-ingest/SKILL.md)
