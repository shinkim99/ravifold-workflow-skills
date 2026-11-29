# 코드 변경과 편집 보존

[라피폴드 도구](../../README.ko.md) · [English](change-and-editing.md)

기존 동작을 확인한 상태에서 리팩터링을 검증하고, 편집 충돌이나 늦게 도착한 응답이 최신 결과를 덮지 않도록 합니다.

먼저 `refactor-for-change`를 보세요. 합성 HTTP 예제의 네 경로가 같은 응답을 반환하는지 확인하고, 다음 JSON 형식 변경을 리허설합니다. 예제에서는 수정할 정책 파일이 두 개에서 하나로 줄었습니다.

| 스킬 | 용도 | 설치 ZIP |
|---|---|---|
| [refactor-for-change](../../skills/refactor-for-change/SKILL.md) | HTTP 동작 고정과 다음 변경 리허설로 수정 범위 검증 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/refactor-for-change.zip) |
| [conflict-preserving-local-mirror](../../skills/conflict-preserving-local-mirror/SKILL.md) | SHA-256 기준으로 한쪽 편집 반영, 양쪽 편집·삭제 보존 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/conflict-preserving-local-mirror-v0.2.1/conflict-preserving-local-mirror.zip) |
| [human-edit-ai-candidate-preservation](../../skills/human-edit-ai-candidate-preservation/SKILL.md) | 사람 편집을 유지하며 오래된 저장 거절, AI 결과는 후보로 보존 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/human-edit-ai-candidate-preservation-v0.2.1/human-edit-ai-candidate-preservation.zip) |
| [generation-guarded-status-cache](../../skills/generation-guarded-status-cache/SKILL.md) | 중복 상태 조회 병합, 늦은 응답 격리 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/generation-guarded-status-cache.zip) |

[설치 파일의 SHA-256 체크섬](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt)
