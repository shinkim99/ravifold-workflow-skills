# 방법을 선택하는 기준

| 현장 질문 | 적용 방법 | 근거 |
|---|---|---|
| 어디부터 고칠까? | 자주 같이 바뀐 모듈을 찾고 실제 변경 요청 하나를 따라간다. 일괄 포맷이나 코드 생성 커밋은 함께 바뀐 이유에서 분리한다. | [Adam Tornhill, SREcon 발표 자료](https://www.usenix.org/system/files/srecon24emea_slides-tornhill.pdf) |
| 구조를 바꿀 때 기존 동작을 어떻게 보호할까? | 같은 외부 예제와 검사기를 작은 변경 사이마다 실행한다. 느린 외부 서비스는 해당 경계에서만 대체하고 실제로 시험한 범위를 기록한다. | [Martin Fowler의 실습 설명](https://martinfowler.com/articles/2024-refactoring-code-samples.html), [Emily Bache와 Fowler의 YouTube 실습](https://www.youtube.com/watch?v=TjIrKEaOiVw) |
| REA가 필요한가? | 소스가 있는 자사 프로그램은 진입점·호출자·실행 관측으로 흐름을 그린다. 원본 REA는 소스가 없는 아티팩트까지 다루는 별도 도구다. 이번 소스 정리 과정에는 설치가 필요하지 않다. | [REA 원 저장소](https://github.com/morluto/rea) |
| Ponytail은 어디에 쓰나? | 계획 리뷰 시 기존 기능 재사용, 불필요한 레이어, 더 작은 수정 가능성을 점검한다. 코드 삭제 승인이나 구조 개선의 자동 판정기로 사용하지 않는다. | [Ponytail 원 저장소](https://github.com/DietrichGebert/ponytail) |
| 레이어가 다시 섞이는 걸 어떻게 알까? | Python 패키지 사이에 합의된 의존 방향이 있고 반복 위반될 때 금지된 import나 계층 계약을 기계 검사한다. 작은 단일 파일에는 보통 큰 이득이 없다. | [Import Linter 계약 종류](https://import-linter.readthedocs.io/en/stable/contract_types.html) |
| JS 미사용 표시를 믿을 수 있나? | 해당 저장소의 실제 entry와 플러그인 설정을 먼저 맞춘다. 누락된 entry로 생긴 오탐을 삭제로 처리하면 실행 시에만 문제가 나타날 수 있다. | [Knip 이슈 해석 가이드](https://knip.dev/guides/handling-issues) |

이 표의 적용 방법은 원저자 자료를 바탕으로 한 이 프로젝트의 선택이다. 발표 페이지나 영상 소개에서 확인한 내용을 전체 영상 시청 결과로 간주하지 않는다.
