# 에이전트 작업 운영

[라피폴드 도구](../../README.ko.md) · [English](agent-operations.md)

새 프로젝트 지침을 만들고, 모델 사용량과 비용을 읽고, 작업 인계와 참조 자료의 근거를 확인합니다.

먼저 `codex-claudecode-bridge`에서 승인 계획의 SHA와 수신 영수증을 대조하는 예제를 보세요. `loop-rag-injection`은 승인한 로컬 원문에서 지정한 바이트 범위를 확인합니다.

| 스킬 | 용도 | 설치 ZIP |
|---|---|---|
| [codex-claudecode-bridge](../../skills/codex-claudecode-bridge/SKILL.md) | 승인 계획의 요청·단계·판본·실행자를 수신 영수증과 대조 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/codex-claudecode-bridge.zip) |
| [loop-rag-injection](../../skills/loop-rag-injection/SKILL.md) | 승인된 로컬 원문의 해시와 바이트 범위를 결속한 영수증 생성 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/loop-rag-injection.zip) |
| [instruction-file-generation](../../skills/instruction-file-generation/SKILL.md) | 확인된 진입점과 검증 명령으로 새 AGENTS.md·CLAUDE.md 작성 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/instruction-file-generation-v0.2.1/instruction-file-generation.zip) |
| [raphael-project-assembly](../../skills/raphael-project-assembly/SKILL.md) | 고정 해시를 대조해 합성 분석 프로젝트를 조립하고 생성된 테스트 실행 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/raphael-project-assembly.zip) |
| [api-cost-tracking](../../skills/api-cost-tracking/SKILL.md) | 사용자가 제공한 일자별 단가와 토큰 사용량을 모델·단계별로 대조 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/api-cost-tracking.zip) |
| [limit](../../skills/limit/SKILL.md) | Context Meter의 JSON에서 관측 시각과 기준선 계산 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/limit.zip) |
| [oss-radar-register-skill](../../skills/oss-radar-register-skill/SKILL.md) | 공개 ZIP·체크섬 확인 후 이름과 런타임 기준으로 카탈로그 갱신 미리보기 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/oss-radar-register-skill.zip) |

[설치 파일의 SHA-256 체크섬](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt)
