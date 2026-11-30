# 설치 ZIP을 확인하고 카탈로그 변경 미리 보기

[English](oss-radar-register-skill.md) · [스킬 모음](../collections/agent-operations.ko.md)

같은 스킬이 새 버전으로 나왔을 때 기존 카탈로그와 신규 행, ZIP을 입력합니다. 고정 릴리스 주소와 체크섬을 확인한 뒤 이름·런타임 조합에 맞는 행을 갱신한 JSON을 출력합니다.

## 사용 예

데모는 최초 등록과 설명 변경 뒤에도 해당 런타임 행이 하나인지 확인합니다. 기대 체크섬과 다른 ZIP은 거절합니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/catalog.py --demo
```

## 패키지 검증에서 카탈로그 미리 보기까지

대표 스킬 `oss-radar-register-skill`을 실행하기 전에 [Skill Package Validator](https://github.com/shinkim99/skill-package-validator/blob/main/README.ko.md)로 ZIP의 구조와 참조를 검사합니다. ZIP과 `SHA256SUMS.txt`는 같은 고정 릴리스에서 받습니다. 체크섬을 릴리스 기록에서 가져와 검사기의 `--sha256`과 등록 행의 `sha256`에 동일하게 사용하세요.

```sh
python validate_package.py chart-render.zip --sha256 EXPECTED_SHA256
python catalog.py catalog.json proposed-row.json chart-render.zip
```

첫 명령이 통과하면 두 번째 명령을 실행합니다. `proposed-row.json`에는 `name`, `runtime`, `description`, `download`, `sha256`이 들어갑니다. 두 스크립트의 경로는 압축을 푼 각 스킬의 `scripts/` 폴더에 맞춰 지정합니다. 카탈로그 JSON 출력에서 해당 행의 변경을 확인할 수 있습니다. 이 연결은 실제 [chart-render v0.2.2 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/tag/chart-render-v0.2.2)으로 검증했습니다.

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill oss-radar-register-skill
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/oss-radar-register-skill.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/oss-radar-register-skill/SKILL.md)
