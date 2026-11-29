# 다음 변경을 위한 리팩터링

[English](refactor-for-change.md) · [스킬 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/refactor-for-change.zip) · [체크섬](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt)

검색 API의 응답 형식을 바꿨는데 상태 API에도 같은 수정이 필요했다면, 다음 요청 때도 두 파일을 찾아다니게 됩니다. 이 스킬은 에이전트에게 실제로 예정된 변경 하나를 주고, 리팩터링 전후에 그 변경을 각각 적용해 보게 합니다. 기존 사용자가 받는 응답과 다음에 고칠 파일을 둘 다 확인할 수 있습니다.

## 에이전트에게 이렇게 요청하세요

> 검색과 상태 API에서 JSON 응답 형식을 따로 관리하고 있어. `refactor-for-change`로 두 진입점의 기존 응답을 먼저 기록해 줘. 다음 요청은 ‘모든 JSON 응답 끝에 줄바꿈 한 개 추가’야. 리팩터링 전후 사본에 각각 적용하고 바뀐 파일과 응답 차이를 보여 줘.

## 예제에서 실제로 달라진 점

| 확인 항목 | 기존 구조 | 리팩터링 후 |
|---|---|---|
| 다음 요청을 적용할 파일 | `status_api.py`, `search_api.py` | `response_policy.py` |
| 구조를 바꾼 직후 | 네 경로의 응답을 기준으로 저장 | 네 경로 모두 상태 코드·미디어 타입·길이·본문 일치 |
| 다음 요청을 적용한 뒤 | 두 JSON 응답에 LF 한 개 추가 | 같은 두 응답에 같은 바이트 추가. HTML·404 본문도 기존과 일치 |

이 수치는 함께 제공하는 작은 HTTP 서비스에서 얻었습니다. 자신의 프로젝트에서는 두 경로가 정말 같은 정책을 따라야 하는지부터 확인하세요.

## 설치하고 예제 실행하기

프로젝트에서 아래 명령으로 이 스킬 하나를 선택할 수 있습니다. 수동 설치와 예제 실행 방법은 아래에 있습니다.

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill refactor-for-change
```

1. 위 ZIP을 풀면 `refactor-for-change` 폴더 안에 `SKILL.md`, `scripts`, `references`가 있습니다.
2. 프로젝트에서 사용할 에이전트의 스킬 디렉터리에 그 폴더를 복사하세요. Codex는 `.agents/skills/refactor-for-change/`, Claude Code는 `.claude/skills/refactor-for-change/`를 사용할 수 있습니다.
3. 압축을 푼 `refactor-for-change` 폴더에서 아래 명령을 실행하세요. Python 표준 라이브러리로 임시 폴더와 로컬 HTTP 서버에서 예제를 실행합니다.

```sh
python -B scripts/rehearsal.py
```

출력의 `before_files`와 `after_files`에서 다음 요청의 수정 범위를 확인하세요. `behavior_preserved: 4`는 구조 변경 전후 응답이 일치한 경로 수이고, `rehearsal_agreement: 4`는 다음 요청까지 적용한 두 사본의 응답이 일치한 경로 수입니다.

[스킬 지침](../../skills/refactor-for-change/SKILL.md) · [실행 예제](../../skills/refactor-for-change/scripts/rehearsal.py) · [방법과 출처](../../skills/refactor-for-change/references/methods.md)
