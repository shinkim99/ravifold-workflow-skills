# Ravifold · 라피폴드

![Ravifold folded-paper cover](docs/ravifold-cover.webp)

[English](README.md)

라피폴드는 코딩 에이전트의 작업을 확인하고, 연구 데이터를 검수하고, 배포 결과를 살펴보는 도구를 만듭니다.

## 여기서 시작하세요

### Context Meter

Windows 팝업에서 Codex와 Claude Code의 남은 토큰을 확인하세요. 큰 패널에서는 80% 참고선까지의 거리도 토큰으로 볼 수 있습니다. [예제와 설치](https://github.com/shinkim99/codex-context-meter/blob/main/README.ko.md)

### Research Audit Skills

배터리 충방전에서 완료 사이클과 방전 용량의 질량 기준을 확인하고, CNT 전도도는 측정 방향과 독립 시편 수를 검토하세요. [예제와 설치](https://github.com/shinkim99/ravifold-research-skills/blob/main/README.ko.md)

### Skill Package Validator

업로드 전 릴리스 폴더의 ZIP과 체크섬을 한 번에 대조하고, 빠진 참조와 닫히지 않은 코드 블록을 찾아보세요. [예제와 설치](https://github.com/shinkim99/skill-package-validator/blob/main/README.ko.md)

## 작업별 스킬 모음

- [연구 데이터와 보고](docs/collections/research-workbench.ko.md) · 장비 CSV를 공통 형식으로 정리하고, 같은 측정값으로 차트를 만든 뒤 결과 보고서의 저장 사본까지 확인합니다. 문헌 검색 결과는 DOI와 제공자별 출처를 함께 남깁니다.
- [코드 변경과 편집 보존](docs/collections/change-and-editing.ko.md) · 기존 동작을 확인한 상태에서 리팩터링을 검증하고, 편집 충돌이나 늦게 도착한 응답이 최신 결과를 덮지 않도록 합니다.
- [앱 화면과 배포](docs/collections/app-delivery.ko.md) · 테마·로고부터 설정과 인증 연결까지 앱을 준비하고, 배포 뒤 화면이 불러오는 파일과 Windows 실행 파일을 확인합니다.
- [에이전트 작업 운영](docs/collections/agent-operations.ko.md) · 새 프로젝트 지침을 만들고, 모델 사용량과 비용을 읽고, 작업 인계와 참조 자료의 근거를 확인합니다.

[워크플로 전체 ZIP과 체크섬](https://github.com/shinkim99/ravifold-workflow-skills/releases/tag/v0.2.0)

[Rebuild Studio 스킬 문서](rebuild-studio-skills/README.md)는 별도로 제공하며 실행하려면 Rebuild Studio 프로그램에 접근할 수 있어야 합니다.
