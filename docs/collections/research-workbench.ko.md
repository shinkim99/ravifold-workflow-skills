# 연구 데이터와 보고

[라피폴드 도구](../../README.ko.md) · [English](research-workbench.md)

장비 CSV를 공통 형식으로 정리하고, 같은 측정값으로 차트를 만든 뒤 결과 보고서의 저장 사본까지 확인합니다. 문헌 검색 결과는 DOI와 제공자별 출처를 함께 남깁니다.

먼저 `rawdata-ingest`와 `chart-render`의 예제를 이어서 실행해 보세요. 섭씨·켈빈 입력을 같은 레코드로 맞추고 0과 결측값을 구분합니다. 이어서 `report-generation`으로 보고서를 만든 뒤 저장된 파일의 SHA-256을 대조할 수 있습니다.

| 스킬 | 용도 | 설치 ZIP |
|---|---|---|
| [rawdata-ingest](../../skills/rawdata-ingest/SKILL.md) | CSV 헤더·단위 정규화와 원본·메타데이터 중복 대조 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/rawdata-ingest-v0.2.1/rawdata-ingest.zip) |
| [chart-render](../../skills/chart-render/SKILL.md) | 동일 정규화 데이터로 분포·추세 차트와 PNG·SVG 내보내기 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/chart-render-v0.2.1/chart-render.zip) |
| [chart-interaction](../../skills/chart-interaction/SKILL.md) | 차트 모드별 줌·팬·리셋 범위 보존 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/chart-interaction.zip) |
| [data-library](../../skills/data-library/SKILL.md) | IndexedDB 데이터 분류·즐겨찾기·검증된 JSON 복원 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/data-library.zip) |
| [scholarly-api-search](../../skills/scholarly-api-search/SKILL.md) | Crossref·Europe PMC 공개 조회 및 재조회 DOI·출처 대조 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/scholarly-api-search.zip) |
| [keyword-grade-screening](../../skills/keyword-grade-screening/SKILL.md) | 키워드·분류 코드 선별과 별도 검토 등급 기록 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/keyword-grade-screening.zip) |
| [multi-model-cross-validation](../../skills/multi-model-cross-validation/SKILL.md) | 모델별 주장과 상충하는 검토 근거의 출처 보존 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/multi-model-cross-validation.zip) |
| [report-generation](../../skills/report-generation/SKILL.md) | 편집·검토·인용을 Markdown에 담고 저장 파일 바이트 확인 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/report-generation-v0.2.1/report-generation.zip) |

[설치 파일의 SHA-256 체크섬](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt)
