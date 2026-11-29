# 작업 인계 영수증과 승인 계획 대조하기

[English](codex-claudecode-bridge.md) · [스킬 모음](../collections/agent-operations.ko.md)

다른 에이전트로 작업을 넘긴 뒤 같은 요청과 판본이 도착했는지 확인합니다. 예정값과 수신값을 JSON으로 주면 요청 ID, 계획 해시, 단계, 런타임, 실행자, 프로젝트별 차이를 돌려줍니다.

## 사용 예

데모는 일치하는 영수증을 통과시키고 이전 계획의 해시가 들어간 영수증에서 plan_sha256을 지목합니다. 로컬에서 영수증을 읽는 예제입니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/compare.py --demo
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill codex-claudecode-bridge
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/codex-claudecode-bridge.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/codex-claudecode-bridge/SKILL.md)
