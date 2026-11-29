# Code changes and edit preservation

[Ravifold tools](../../README.md) · [한국어](change-and-editing.ko.md)

Verify a refactor against the current behavior, preserve divergent edits, and keep late responses from overwriting current results.

Start with the refactoring rehearsal. The synthetic HTTP service checks the same responses across four routes, then rehearses a future JSON format change. The example reduces the policy edits from two files to one.

| Skill | Use | Install ZIP |
|---|---|---|
| [Refactor for the next change](../skills/refactor-for-change.md) | 반복된 기능 추가로 한 정책이 여러 곳에 흩어지거나 수정 범위를 설명하기 어려운 프로그램을 정리한다. 기존 동작을 진입점에서 고정하고 다음 변경을 리허설하여 구조 개선 여부를 검증한다. 기능 완성 후 구조 검토, 리팩터링, 레거시 단순화 요청에 사용한다. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/refactor-for-change.zip) |
| [Preview how two edited copies would merge](../skills/conflict-preserving-local-mirror.md) | Reconcile a canonical local file and its mirror using a recorded SHA-256 baseline. Preserve divergent edits and keep deletions local pending explicit review. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/conflict-preserving-local-mirror-v0.2.1/conflict-preserving-local-mirror.zip) |
| [Keep a human edit when the AI draft arrives late](../skills/human-edit-ai-candidate-preservation.md) | Keep human edits in the authoritative document, reject saves based on stale revisions, and preserve generated output in a separate candidate. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/human-edit-ai-candidate-preservation-v0.2.1/human-edit-ai-candidate-preservation.zip) |
| [Keep late reads from replacing fresh status](../skills/generation-guarded-status-cache.md) | Coalesce concurrent status reads and prevent stale server or browser responses from overriding a newer generation. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/generation-guarded-status-cache.zip) |

[Collection v0.2.0 checksums](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt)
