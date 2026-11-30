# 라피폴드 · Ravifold

[English](README.md)

코딩 에이전트가 수정한 동작을 확인하고, 긴 작업에서 남은 컨텍스트를 살펴보는 도구입니다.

## Refactor for Change · 다음 변경으로 리팩터링 검증하기

검색 API와 상태 API의 JSON 형식을 바꿀 때마다 두 파일을 고치고 있나요? 에이전트에게 **다음에 들어올 변경 하나**를 주고, 리팩터링 전후 사본에서 각각 적용해 보세요. 예제에서는 네 HTTP 경로의 응답을 보존하면서 다음 수정에 필요한 파일이 **2개에서 1개**로 줄었습니다.

> “JSON 응답 끝에 줄바꿈 하나를 추가해 줘. 구조 변경 전후에 어느 파일을 고쳐야 하는지와 실제 응답 차이를 보여 줘.”

[예제 결과와 한 스킬 설치](docs/skills/refactor-for-change.ko.md) · [실행 코드](skills/refactor-for-change/scripts/rehearsal.py)

## Context Meter · 현재 채팅의 남은 토큰 보기

긴 작업을 계속할지 인계를 준비할지 판단할 때, Codex 채팅의 최근 측정값을 확인하세요. 작은 Windows 팝업은 남은 토큰을, 큰 패널은 **80% 참고선까지 남은 토큰**도 표시합니다. 예를 들어 최근 입력이 363,523이고 실효 한도가 475,000이면 전체 여유는 111,477토큰, 80% 선까지는 16,477토큰입니다. **Claude Cowork는 미지원입니다.**

설치 후 Codex에서 `$codex-context-meter popup`으로 엽니다.

[팝업 화면과 설치 안내](https://github.com/shinkim99/codex-context-meter/blob/main/README.ko.md) · [Codex용 ZIP](https://github.com/shinkim99/codex-context-meter/releases/download/v0.1.2/codex-context-meter.zip) · [저장한 JSON으로 기준선 확인](docs/skills/limit.ko.md)

<details>
<summary>남은 토큰과 80% 선이 표시된 패널 보기</summary>

![최근 입력과 남은 토큰을 표시하는 Context Meter 패널](https://raw.githubusercontent.com/shinkim99/codex-context-meter/v0.1.2/docs/context-headroom.png)

</details>

## Chart Render · 장비 CSV에서 추세와 분포 만들기

대표 스킬 `chart-render`에 `rawdata-ingest`의 CSV 정규화 어댑터를 묶었습니다. 시간·온도 CSV나 측정 JSON으로 PNG·SVG를 만들고, 두 차트의 관측 건수·결측 건수·온도 범위를 확인할 수 있습니다.

[사용 예제와 설치](docs/skills/chart-render.ko.md) · [묶음 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/chart-render-v0.2.2/chart-render.zip)

## 작업별 스킬 모음

- [연구 데이터와 보고](docs/collections/research-workbench.ko.md) · 장비 CSV를 공통 형식으로 정리하고, 같은 측정값으로 차트를 만든 뒤 결과 보고서의 저장 사본까지 확인합니다. 문헌 검색 결과는 DOI와 제공자별 출처를 함께 남깁니다.
- [코드 변경과 편집 보존](docs/collections/change-and-editing.ko.md) · 기존 동작을 확인한 상태에서 리팩터링을 검증하고, 편집 충돌이나 늦게 도착한 응답이 최신 결과를 덮지 않도록 합니다.
- [앱 화면과 배포](docs/collections/app-delivery.ko.md) · 테마·로고부터 설정과 인증 연결까지 앱을 준비하고, 배포 뒤 화면이 불러오는 파일과 Windows 실행 파일을 확인합니다.
- [에이전트 작업 운영](docs/collections/agent-operations.ko.md) · 새 프로젝트 지침을 만들고, 모델 사용량과 비용을 읽고, 작업 인계와 참조 자료의 근거를 확인합니다.

[워크플로 전체 ZIP과 체크섬](https://github.com/shinkim99/ravifold-workflow-skills/releases/tag/v0.2.0)

## 다른 라피폴드 도구

### Research Audit Skills

배터리 충방전에서 완료 사이클과 방전 용량의 질량 기준을 확인하고, CNT 전도도는 측정 방향과 독립 시편 수를 검토하세요. [예제와 설치](https://github.com/shinkim99/ravifold-research-skills/blob/main/README.ko.md)

### Skill Package Validator

업로드 전 릴리스 폴더의 ZIP과 체크섬을 한 번에 대조하고, 빠진 참조와 닫히지 않은 코드 블록을 찾아보세요. [예제와 설치](https://github.com/shinkim99/skill-package-validator/blob/main/README.ko.md)

[Rebuild Studio 스킬 문서](rebuild-studio-skills/README.md)는 별도로 제공하며 실행하려면 Rebuild Studio 프로그램에 접근할 수 있어야 합니다.

![Ravifold](docs/ravifold-cover.webp)
