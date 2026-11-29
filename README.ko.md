# Ravifold Workflow Skills · 라피폴드

![Ravifold folded-paper cover](docs/ravifold-cover.webp)

**라피폴드(Ravifold) 제작**

[English](README.md) · [한국어](README.ko.md)

코드 구조 개선, 연구 데이터 처리, 프로젝트 구성과 배포에 쓸 수 있는 독립 스킬 30개입니다. [전체 설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/tag/v0.2.0) · [SHA-256 체크섬](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt)

ZIP을 풀고 나온 스킬 폴더를 사용하는 런타임의 스킬 폴더에 복사합니다. 각 `SKILL.md`의 실행 예제와 의존성을 확인하세요.

공개판은 합성 입력과 독립 실행 예제로 확인했습니다. Windows 실행 파일은 실제 빌드하고 실행했습니다. 인증·DNS·터널 예제는 로컬에서 검증한 연결 계약과 설정 후보를 제공합니다. 실서비스 연결과 에이전트 자동 선택을 사용하려면 해당 환경에서 확인합니다.

| 스킬 | 용도 | 설치 |
|---|---|---|
| [api-cost-tracking](skills/api-cost-tracking/SKILL.md) | 사용자가 제공한 일자별 단가와 토큰 사용량을 모델·단계별로 대조 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/api-cost-tracking.zip) |
| [auth-login-gate](skills/auth-login-gate/SKILL.md) | 검증된 세션을 받는 기본 거부 방식의 공개·보호 경로 확인 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/auth-login-gate.zip) |
| [brand-asset-embedding](skills/brand-asset-embedding/SKILL.md) | currentColor·SVG 미디어 규칙·테마별 이미지 적용 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/brand-asset-embedding.zip) |
| [chart-interaction](skills/chart-interaction/SKILL.md) | 차트 모드별 줌·팬·리셋 범위 보존 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/chart-interaction.zip) |
| [chart-render](skills/chart-render/SKILL.md) | 동일 정규화 데이터로 분포·추세 차트와 PNG·SVG 내보내기 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/chart-render.zip) |
| [cloudflare-deploy](skills/cloudflare-deploy/SKILL.md) | 루프백 접근만 허용하는 터널 라우팅 후보와 기본 404 검증 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/cloudflare-deploy.zip) |
| [codex-claudecode-bridge](skills/codex-claudecode-bridge/SKILL.md) | 승인 계획의 요청·단계·판본·실행자를 수신 영수증과 대조 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/codex-claudecode-bridge.zip) |
| [conflict-preserving-local-mirror](skills/conflict-preserving-local-mirror/SKILL.md) | SHA-256 기준으로 한쪽 편집 반영, 양쪽 편집·삭제 보존 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/conflict-preserving-local-mirror.zip) |
| [data-library](skills/data-library/SKILL.md) | IndexedDB 데이터 분류·즐겨찾기·검증된 JSON 복원 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/data-library.zip) |
| [design-theme-auth](skills/design-theme-auth/SKILL.md) | 인증 상태를 반영하는 로그인·작업 화면의 테마 예제 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/design-theme-auth.zip) |
| [desktop-app-packaging](skills/desktop-app-packaging/SKILL.md) | PyInstaller로 합성 Windows 실행 파일을 빌드해 실제 실행 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/desktop-app-packaging.zip) |
| [domain-registration](skills/domain-registration/SKILL.md) | 소유 도메인의 DNS 변경 계획을 검증하고 관측 레코드와 비교 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/domain-registration.zip) |
| [generation-guarded-status-cache](skills/generation-guarded-status-cache/SKILL.md) | 중복 상태 조회 병합, 늦은 응답 격리 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/generation-guarded-status-cache.zip) |
| [human-edit-ai-candidate-preservation](skills/human-edit-ai-candidate-preservation/SKILL.md) | 사람 편집을 유지하며 오래된 저장 거절, AI 결과는 후보로 보존 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/human-edit-ai-candidate-preservation.zip) |
| [instruction-file-generation](skills/instruction-file-generation/SKILL.md) | 확인된 진입점과 검증 명령으로 새 AGENTS.md·CLAUDE.md 작성 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/instruction-file-generation.zip) |
| [keyword-grade-screening](skills/keyword-grade-screening/SKILL.md) | 키워드·분류 코드 선별과 별도 검토 등급 기록 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/keyword-grade-screening.zip) |
| [limit](skills/limit/SKILL.md) | Context Meter의 JSON에서 관측 시각과 기준선 계산 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/limit.zip) |
| [loop-rag-injection](skills/loop-rag-injection/SKILL.md) | 승인된 로컬 원문의 해시와 바이트 범위를 결속한 영수증 생성 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/loop-rag-injection.zip) |
| [multi-model-cross-validation](skills/multi-model-cross-validation/SKILL.md) | 모델별 주장과 상충하는 검토 근거의 출처 보존 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/multi-model-cross-validation.zip) |
| [nextjs-deploy-restart](skills/nextjs-deploy-restart/SKILL.md) | 배포 뒤 문서와 같은 출처의 정적 자산 GET 검증 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/nextjs-deploy-restart.zip) |
| [oss-radar-register-skill](skills/oss-radar-register-skill/SKILL.md) | 공개 ZIP·체크섬 확인 후 이름과 런타임 기준으로 카탈로그 갱신 미리보기 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/oss-radar-register-skill.zip) |
| [raphael-project-assembly](skills/raphael-project-assembly/SKILL.md) | 고정 해시를 대조해 합성 분석 프로젝트를 조립하고 생성된 테스트 실행 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/raphael-project-assembly.zip) |
| [rawdata-ingest](skills/rawdata-ingest/SKILL.md) | CSV 헤더·단위 정규화와 원본·메타데이터 중복 대조 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/rawdata-ingest.zip) |
| [refactor-for-change](skills/refactor-for-change/SKILL.md) | HTTP 동작 고정과 다음 변경 리허설로 수정 범위 검증 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/refactor-for-change.zip) |
| [report-generation](skills/report-generation/SKILL.md) | 편집·검토·인용을 Markdown에 담고 저장 파일 바이트 확인 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/report-generation.zip) |
| [scholarly-api-search](skills/scholarly-api-search/SKILL.md) | Crossref·Europe PMC 공개 조회 및 재조회 DOI·출처 대조 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/scholarly-api-search.zip) |
| [secrets-management](skills/secrets-management/SKILL.md) | dotenv 필수 키 확인, BOM 검출과 빈 예제 생성 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/secrets-management.zip) |
| [settings-secrets-isolation](skills/settings-secrets-isolation/SKILL.md) | 일반 설정, 비밀값, 클라이언트 전용 TLS 신뢰 설정 분리 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/settings-secrets-isolation.zip) |
| [silent-process-launcher](skills/silent-process-launcher/SKILL.md) | 사용자가 지정한 Windows 작업 기동, PID·종료 상태 확인 및 중복 실행 거부 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/silent-process-launcher.zip) |
| [theme-logo-consistency](skills/theme-logo-consistency/SKILL.md) | 테마 선택 복원과 로고 이미지 오류 시 텍스트 표시 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/theme-logo-consistency.zip) |

## 라피폴드 전체 컬렉션

위 워크플로 스킬 30개와 아래 5개를 GitHub에서 받을 수 있습니다.

- [Context Meter for Codex and Claude Code](https://github.com/shinkim99/codex-context-meter)
- [Skill Package Validator](https://github.com/shinkim99/skill-package-validator)
- [Cycle Rate Audit and CNT Percolation Audit](https://github.com/shinkim99/ravifold-research-skills)

[MIT License](LICENSE)
