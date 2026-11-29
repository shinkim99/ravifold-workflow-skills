# 설치 ZIP을 확인하고 카탈로그 변경 미리 보기

[English](oss-radar-register-skill.md) · [스킬 모음](../collections/agent-operations.ko.md)

같은 스킬이 새 버전으로 나왔을 때 기존 카탈로그와 신규 행, ZIP을 입력합니다. 고정 릴리스 주소와 체크섬을 확인한 뒤 이름·런타임 조합에 맞는 행을 갱신한 JSON을 출력합니다.

## 사용 예

데모는 최초 등록과 설명 변경 뒤에도 해당 런타임 행이 하나인지 확인합니다. 기대 체크섬과 다른 ZIP은 거절합니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/catalog.py --demo
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill oss-radar-register-skill
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/oss-radar-register-skill.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/oss-radar-register-skill/SKILL.md)
