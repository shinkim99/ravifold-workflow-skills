# Agent workflow operations

[Ravifold tools](../../README.md) · [한국어](agent-operations.ko.md)

Prepare project instructions, read model usage and costs, and verify handoffs and the selected source evidence.

Start with the handoff verifier, which compares the approved plan SHA with the receipt. The source evidence example checks the selected byte range in an approved local file.

| Skill | Use | Install ZIP |
|---|---|---|
| [codex-claudecode-bridge](../../skills/codex-claudecode-bridge/SKILL.md) | Check that a handoff receipt refers to the same task, step, plan revision, and named executor as an explicitly approved dispatch. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/codex-claudecode-bridge.zip) |
| [loop-rag-injection](../../skills/loop-rag-injection/SKILL.md) | Hash-check an explicitly selected local source and its approved byte range before recording retrieval evidence for a task. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/loop-rag-injection.zip) |
| [instruction-file-generation](../../skills/instruction-file-generation/SKILL.md) | Draft a project AGENTS.md or CLAUDE.md from an explicit workspace purpose, entry point, checks, and constraints. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/instruction-file-generation-v0.2.1/instruction-file-generation.zip) |
| [raphael-project-assembly](../../skills/raphael-project-assembly/SKILL.md) | Assemble a small analysis starter from pinned templates and verify the generated workspace in an isolated folder. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/raphael-project-assembly.zip) |
| [api-cost-tracking](../../skills/api-cost-tracking/SKILL.md) | Calculate stage-level model costs using explicitly dated user-supplied token rates and measured usage. Use to reconcile provider totals and to report unpriced rows. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/api-cost-tracking.zip) |
| [limit](../../skills/limit/SKILL.md) | Summarize a Context Meter JSON measurement with a comparison threshold and its observation time. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/limit.zip) |
| [oss-radar-register-skill](../../skills/oss-radar-register-skill/SKILL.md) | Prepare a local skill catalog update after verifying a public GitHub release URL and an independently trusted ZIP hash. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/oss-radar-register-skill.zip) |

[SHA-256 checksums](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt)
