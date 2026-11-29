# Ravifold Workflow Skills

![Ravifold cover](docs/ravifold-cover.webp)

[English](README.md) · [한국어](README.ko.md)

18 independent Agent Skills for refactoring software, preparing measurement data, preserving edits and evidence, and checking releases.

[Release and install ZIPs](https://github.com/shinkim99/ravifold-workflow-skills/releases/tag/v0.1.0) · [SHA-256 checksums](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/SHA256SUMS.txt)

Unzip a package and place its skill folder in the skill directory for your agent runtime. Read `SKILL.md` inside the folder for the example and dependencies. The Python examples require Python 3.10 or later. The TypeScript cache example uses Node.js 24. Three browser examples were checked in Chromium.

The packaged files were extracted and compared with the release source. The sample workflows ran from those extracted folders. A live scholarly replay matched one DOI across Crossref and Europe PMC. The included fixtures are synthetic. Agent auto-selection and integration into production applications have separate acceptance tests.

| Skill | Scope | Install |
|---|---|---|
| [api-cost-tracking](skills/api-cost-tracking/SKILL.md) | Calculate stage-level model costs using explicitly dated user-supplied token rates and measured usage. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/api-cost-tracking.zip) |
| [brand-asset-embedding](skills/brand-asset-embedding/SKILL.md) | Embed a placeholder or owned logo that adapts to light and dark themes using currentColor, SVG media rules, or an explicit image pair. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/brand-asset-embedding.zip) |
| [chart-interaction](skills/chart-interaction/SKILL.md) | Manage zoom, pan, reset and independent axis ranges for each chart mode. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/chart-interaction.zip) |
| [chart-render](skills/chart-render/SKILL.md) | Render distribution and trend views from the same normalized measurement records. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/chart-render.zip) |
| [conflict-preserving-local-mirror](skills/conflict-preserving-local-mirror/SKILL.md) | Reconcile a canonical local file and its mirror using a recorded SHA-256 baseline. Preserve divergent edits and keep deletions local pending explicit review. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/conflict-preserving-local-mirror.zip) |
| [data-library](skills/data-library/SKILL.md) | Store small local measurement records in IndexedDB with classification and favorites. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/data-library.zip) |
| [generation-guarded-status-cache](skills/generation-guarded-status-cache/SKILL.md) | Coalesce concurrent status reads and prevent stale server or browser responses from overriding a newer generation. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/generation-guarded-status-cache.zip) |
| [human-edit-ai-candidate-preservation](skills/human-edit-ai-candidate-preservation/SKILL.md) | Keep human edits in the authoritative document, reject saves based on stale revisions, and preserve generated output in a separate candidate. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/human-edit-ai-candidate-preservation.zip) |
| [keyword-grade-screening](skills/keyword-grade-screening/SKILL.md) | Screen document records with local keyword and classification filters, then attach independently reviewed grade evidence without silently grading missing results. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/keyword-grade-screening.zip) |
| [multi-model-cross-validation](skills/multi-model-cross-validation/SKILL.md) | Track model claims and independent review outcomes with evidence before assigning confidence to a report. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/multi-model-cross-validation.zip) |
| [nextjs-deploy-restart](skills/nextjs-deploy-restart/SKILL.md) | Verify a Next.js production deployment by checking a document and the same-origin static assets referenced by it. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/nextjs-deploy-restart.zip) |
| [rawdata-ingest](skills/rawdata-ingest/SKILL.md) | Normalize explicitly mapped CSV records and audit input file identity. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/rawdata-ingest.zip) |
| [refactor-for-change](skills/refactor-for-change/SKILL.md) | 반복된 기능 추가로 한 정책이 여러 곳에 흩어지거나 수정 범위를 설명하기 어려운 프로그램을 정리한다. 기존 동작을 진입점에서 고정하고 다음 변경을 리허설하여 구조 개선 여부를 검증한다. 기능 완성 후 구조 검토, 리팩터링, 레거시 단순화 요청에 사용한다. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/refactor-for-change.zip) |
| [report-generation](skills/report-generation/SKILL.md) | Assemble edited analyses, review comments, and citations into a Markdown report, then verify the stored artifact against a receipt. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/report-generation.zip) |
| [scholarly-api-search](skills/scholarly-api-search/SKILL.md) | Search public scholarly indexes and compare replayed query results by DOI while retaining provider record IDs. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/scholarly-api-search.zip) |
| [secrets-management](skills/secrets-management/SKILL.md) | Check required dotenv key names and generate a blank example file from an explicit list. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/secrets-management.zip) |
| [settings-secrets-isolation](skills/settings-secrets-isolation/SKILL.md) | Separate validated application settings from injected secrets and configure a client-specific TLS trust bundle. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/settings-secrets-isolation.zip) |
| [theme-logo-consistency](skills/theme-logo-consistency/SKILL.md) | Keep a user's theme selection across reloads and show a readable name when the logo image fails. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/theme-logo-consistency.zip) |

[MIT License](LICENSE)
