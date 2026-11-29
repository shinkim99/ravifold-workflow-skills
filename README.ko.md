# Ravifold Workflow Skills

![Ravifold cover](docs/ravifold-cover.webp)

[English](README.md) · [한국어](README.ko.md)

설계·리팩터링, 실험 데이터 처리, 출처 검수와 배포 확인을 위한 독립 Agent Skills 18개입니다.

[릴리스와 설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/tag/v0.1.0) · [SHA-256 체크섬](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/SHA256SUMS.txt)

ZIP 하나를 풀어서 생긴 스킬 폴더를 사용하는 런타임의 스킬 폴더 안에 넣습니다. 각 폴더의 `SKILL.md`에서 실행 예제와 필요한 의존성을 확인할 수 있습니다. Python 예제는 3.10 이상, TypeScript 캐시 예제는 Node.js 24에서 실행합니다. 브라우저 예제 세 곳은 Chromium에서 확인했습니다.

설치 ZIP을 격리 폴더에서 풀어 원본과 대조하고 예제를 실행했습니다. 공개 학술 검색은 Crossref와 Europe PMC에서 같은 DOI를 직접 확인했습니다. 예제 데이터는 합성입니다. 실제 런타임의 자동 선택과 기존 앱 배선은 별도 검증 항목입니다.

| 스킬 | 용도 | 설치 |
|---|---|---|
| [api-cost-tracking](skills/api-cost-tracking/SKILL.md) | 사용자가 제공한 일자별 단가와 토큰 사용량을 모델·단계별로 대조 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/api-cost-tracking.zip) |
| [brand-asset-embedding](skills/brand-asset-embedding/SKILL.md) | currentColor·SVG 미디어 규칙·테마별 이미지 적용 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/brand-asset-embedding.zip) |
| [chart-interaction](skills/chart-interaction/SKILL.md) | 차트 모드별 줌·팬·리셋 범위 보존 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/chart-interaction.zip) |
| [chart-render](skills/chart-render/SKILL.md) | 동일 정규화 데이터로 분포·추세 차트와 PNG·SVG 내보내기 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/chart-render.zip) |
| [conflict-preserving-local-mirror](skills/conflict-preserving-local-mirror/SKILL.md) | SHA-256 기준으로 한쪽 편집 반영, 양쪽 편집·삭제 보존 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/conflict-preserving-local-mirror.zip) |
| [data-library](skills/data-library/SKILL.md) | IndexedDB 데이터 분류·즐겨찾기·검증된 JSON 복원 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/data-library.zip) |
| [generation-guarded-status-cache](skills/generation-guarded-status-cache/SKILL.md) | 중복 상태 조회 병합, 늦은 응답 격리 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/generation-guarded-status-cache.zip) |
| [human-edit-ai-candidate-preservation](skills/human-edit-ai-candidate-preservation/SKILL.md) | 사람 편집을 유지하며 오래된 저장 거절, AI 결과는 후보로 보존 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/human-edit-ai-candidate-preservation.zip) |
| [keyword-grade-screening](skills/keyword-grade-screening/SKILL.md) | 키워드·분류 코드 선별과 별도 검토 등급 기록 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/keyword-grade-screening.zip) |
| [multi-model-cross-validation](skills/multi-model-cross-validation/SKILL.md) | 모델별 주장과 상충하는 검토 근거의 출처 보존 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/multi-model-cross-validation.zip) |
| [nextjs-deploy-restart](skills/nextjs-deploy-restart/SKILL.md) | 배포 뒤 문서와 같은 출처의 정적 자산 GET 검증 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/nextjs-deploy-restart.zip) |
| [rawdata-ingest](skills/rawdata-ingest/SKILL.md) | CSV 헤더·단위 정규화와 원본·메타데이터 중복 대조 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/rawdata-ingest.zip) |
| [refactor-for-change](skills/refactor-for-change/SKILL.md) | HTTP 동작 고정과 다음 변경 리허설로 수정 범위 검증 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/refactor-for-change.zip) |
| [report-generation](skills/report-generation/SKILL.md) | 편집·검토·인용을 Markdown에 담고 저장 파일 바이트 확인 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/report-generation.zip) |
| [scholarly-api-search](skills/scholarly-api-search/SKILL.md) | Crossref·Europe PMC 공개 조회 및 재조회 DOI·출처 대조 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/scholarly-api-search.zip) |
| [secrets-management](skills/secrets-management/SKILL.md) | dotenv 필수 키 확인, BOM 검출과 빈 예제 생성 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/secrets-management.zip) |
| [settings-secrets-isolation](skills/settings-secrets-isolation/SKILL.md) | 일반 설정, 비밀값, 클라이언트 전용 TLS 신뢰 설정 분리 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/settings-secrets-isolation.zip) |
| [theme-logo-consistency](skills/theme-logo-consistency/SKILL.md) | 테마 선택 복원과 로고 이미지 오류 시 텍스트 표시 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.1.0/theme-logo-consistency.zip) |

[MIT License](LICENSE)
