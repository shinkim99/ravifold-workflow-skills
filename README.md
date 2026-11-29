# Ravifold Workflow Skills

![Ravifold folded-paper cover](docs/ravifold-cover.webp)

**A Ravifold project**

[English](README.md) · [한국어](README.ko.md)

30 portable skills for software changes, research workflows, project setup and release verification. [Install ZIPs](https://github.com/shinkim99/ravifold-workflow-skills/releases/tag/v0.2.0) · [SHA-256 checksums](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt)

Unzip a package and place the resulting skill folder in your agent runtime’s skill directory. Read the included `SKILL.md` for its dependencies and runnable example.

The standalone packages were checked with synthetic inputs and tested from extracted copies. A Windows executable was actually built and run. The authentication, DNS and tunnel examples cover local integration contracts and configuration candidates. Verify live deployment and agent auto-selection in your environment.

| Skill | Scope | Install |
|---|---|---|
| [api-cost-tracking](skills/api-cost-tracking/SKILL.md) | Calculate stage-level model costs using explicitly dated user-supplied token rates and measured usage. Use to reconcile provider totals and to report unpriced rows. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/api-cost-tracking.zip) |
| [auth-login-gate](skills/auth-login-gate/SKILL.md) | Protect application routes with a verified session and a default-deny route policy. Use after integrating a trusted login provider. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/auth-login-gate.zip) |
| [brand-asset-embedding](skills/brand-asset-embedding/SKILL.md) | Embed a placeholder or owned logo that adapts to light and dark themes using currentColor, SVG media rules, or an explicit image pair. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/brand-asset-embedding.zip) |
| [chart-interaction](skills/chart-interaction/SKILL.md) | Manage zoom, pan, reset and independent axis ranges for each chart mode. Use to keep viewport state consistent across chart views and adapter changes. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/chart-interaction.zip) |
| [chart-render](skills/chart-render/SKILL.md) | Render distribution and trend views from the same normalized measurement records. Use for comparing chart values and exporting a PNG or SVG. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/chart-render.zip) |
| [cloudflare-deploy](skills/cloudflare-deploy/SKILL.md) | Prepare loopback-only Cloudflare Tunnel ingress, check hostname matches and validate a candidate configuration before a controlled deployment. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/cloudflare-deploy.zip) |
| [codex-claudecode-bridge](skills/codex-claudecode-bridge/SKILL.md) | Check that a handoff receipt refers to the same task, step, plan revision, and named executor as an explicitly approved dispatch. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/codex-claudecode-bridge.zip) |
| [conflict-preserving-local-mirror](skills/conflict-preserving-local-mirror/SKILL.md) | Reconcile a canonical local file and its mirror using a recorded SHA-256 baseline. Preserve divergent edits and keep deletions local pending explicit review. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/conflict-preserving-local-mirror.zip) |
| [data-library](skills/data-library/SKILL.md) | Store small local measurement records in IndexedDB with classification and favorites. Use to validate a portable JSON export and restore it in one transaction. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/data-library.zip) |
| [design-theme-auth](skills/design-theme-auth/SKILL.md) | Render a theme-aware login screen and private application header while using an existing verified session gate. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/design-theme-auth.zip) |
| [desktop-app-packaging](skills/desktop-app-packaging/SKILL.md) | Build a local Windows executable with PyInstaller and verify the packaged application's normal input and self-check before release. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/desktop-app-packaging.zip) |
| [domain-registration](skills/domain-registration/SKILL.md) | Prepare and validate an explicit DNS change plan for an owned zone, then compare exported live records with the intended records. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/domain-registration.zip) |
| [generation-guarded-status-cache](skills/generation-guarded-status-cache/SKILL.md) | Coalesce concurrent status reads and prevent stale server or browser responses from overriding a newer generation. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/generation-guarded-status-cache.zip) |
| [human-edit-ai-candidate-preservation](skills/human-edit-ai-candidate-preservation/SKILL.md) | Keep human edits in the authoritative document, reject saves based on stale revisions, and preserve generated output in a separate candidate. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/human-edit-ai-candidate-preservation.zip) |
| [instruction-file-generation](skills/instruction-file-generation/SKILL.md) | Draft a project AGENTS.md or CLAUDE.md from an explicit workspace purpose, entry point, checks, and constraints. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/instruction-file-generation.zip) |
| [keyword-grade-screening](skills/keyword-grade-screening/SKILL.md) | Screen document records with local keyword and classification filters, then attach independently reviewed grade evidence without silently grading missing results. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/keyword-grade-screening.zip) |
| [limit](skills/limit/SKILL.md) | Summarize a Context Meter JSON measurement with a comparison threshold and its observation time. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/limit.zip) |
| [loop-rag-injection](skills/loop-rag-injection/SKILL.md) | Hash-check an explicitly selected local source and its approved byte range before recording retrieval evidence for a task. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/loop-rag-injection.zip) |
| [multi-model-cross-validation](skills/multi-model-cross-validation/SKILL.md) | Track model claims and independent review outcomes with evidence before assigning confidence to a report. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/multi-model-cross-validation.zip) |
| [nextjs-deploy-restart](skills/nextjs-deploy-restart/SKILL.md) | Verify a Next.js production deployment by checking a document and the same-origin static assets referenced by it. Use after builds and restarts or to diagnose incomplete deployment. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/nextjs-deploy-restart.zip) |
| [oss-radar-register-skill](skills/oss-radar-register-skill/SKILL.md) | Prepare a local skill catalog update after verifying a public GitHub release URL and an independently trusted ZIP hash. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/oss-radar-register-skill.zip) |
| [raphael-project-assembly](skills/raphael-project-assembly/SKILL.md) | Assemble a small analysis starter from pinned templates and verify the generated workspace in an isolated folder. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/raphael-project-assembly.zip) |
| [rawdata-ingest](skills/rawdata-ingest/SKILL.md) | Normalize explicitly mapped CSV records and audit input file identity. Use for changing equipment headers, units, missing measurements, and repeated imports. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/rawdata-ingest.zip) |
| [refactor-for-change](skills/refactor-for-change/SKILL.md) | 반복된 기능 추가로 한 정책이 여러 곳에 흩어지거나 수정 범위를 설명하기 어려운 프로그램을 정리한다. 기존 동작을 진입점에서 고정하고 다음 변경을 리허설하여 구조 개선 여부를 검증한다. 기능 완성 후 구조 검토, 리팩터링, 레거시 단순화 요청에 사용한다. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/refactor-for-change.zip) |
| [report-generation](skills/report-generation/SKILL.md) | Assemble edited analyses, review comments, and citations into a Markdown report, then verify the stored artifact against a receipt. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/report-generation.zip) |
| [scholarly-api-search](skills/scholarly-api-search/SKILL.md) | Search public scholarly indexes and compare replayed query results by DOI while retaining provider record IDs. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/scholarly-api-search.zip) |
| [secrets-management](skills/secrets-management/SKILL.md) | Check required dotenv key names and generate a blank example file from an explicit list. Use when setting up an environment template or diagnosing a UTF-8 BOM. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/secrets-management.zip) |
| [settings-secrets-isolation](skills/settings-secrets-isolation/SKILL.md) | Separate validated application settings from injected secrets and configure a client-specific TLS trust bundle. Use to keep secrets out of diagnostics or shared settings. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/settings-secrets-isolation.zip) |
| [silent-process-launcher](skills/silent-process-launcher/SKILL.md) | Start one explicitly selected local Windows background executable and report its managed PID and exit code. Use for visible, auditable noninteractive jobs. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/silent-process-launcher.zip) |
| [theme-logo-consistency](skills/theme-logo-consistency/SKILL.md) | Keep a user's theme selection across reloads and show a readable name when the logo image fails. Use for light/dark application headers and offline assets. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/theme-logo-consistency.zip) |

## The Ravifold collection

These 30 Workflow Skills and the five skills in the projects below are available on GitHub.

- [Context Meter for Codex and Claude Code](https://github.com/shinkim99/codex-context-meter)
- [Skill Package Validator](https://github.com/shinkim99/skill-package-validator)
- [Cycle Rate Audit and CNT Percolation Audit](https://github.com/shinkim99/ravifold-research-skills)

[MIT License](LICENSE)
