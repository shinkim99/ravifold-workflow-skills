# Research data and reporting

[Ravifold tools](../../README.md) · [한국어](research-workbench.ko.md)

Normalize equipment CSV files, chart the same measurements, and verify the saved report. Compare literature searches by DOI while retaining each provider record.

Start with the raw data and chart examples. Celsius and Kelvin inputs normalize to the same records while zero stays distinct from a missing value. The reporting example checks the SHA-256 of the saved copy.

| Skill | Use | Install ZIP |
|---|---|---|
| [Normalize measurement tables with different delimiters and units](../skills/rawdata-ingest.md) | Normalize explicitly mapped CSV records and audit input file identity. Use for changing equipment headers, units, missing measurements, and repeated imports. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/rawdata-ingest-v0.2.1/rawdata-ingest.zip) |
| [Plot a trend without losing acquisition order](../skills/chart-render.md) | Render distribution and trend views from the same normalized measurement records. Use for comparing chart values and exporting a PNG or SVG. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/chart-render-v0.2.1/chart-render.zip) |
| [Keep the zoom position for each chart](../skills/chart-interaction.md) | Manage zoom, pan, reset and independent axis ranges for each chart mode. Use to keep viewport state consistent across chart views and adapter changes. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/chart-interaction.zip) |
| [Restore saved browser records and favorites](../skills/data-library.md) | Store small local measurement records in IndexedDB with classification and favorites. Use to validate a portable JSON export and restore it in one transaction. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/data-library.zip) |
| [Compare DOI coverage across literature searches](../skills/scholarly-api-search.md) | Search public scholarly indexes and compare replayed query results by DOI while retaining provider record IDs. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/scholarly-api-search.zip) |
| [Screen a document set before recording grades](../skills/keyword-grade-screening.md) | Screen document records with local keyword and classification filters, then attach independently reviewed grade evidence without silently grading missing results. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/keyword-grade-screening.zip) |
| [Keep the evidence when reviewers disagree](../skills/multi-model-cross-validation.md) | Track model claims and independent review outcomes with evidence before assigning confidence to a report. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/multi-model-cross-validation.zip) |
| [Verify the report that actually reached disk](../skills/report-generation.md) | Assemble edited analyses, review comments, and citations into a Markdown report, then verify the stored artifact against a receipt. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/report-generation-v0.2.1/report-generation.zip) |

[Collection v0.2.0 checksums](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt)
