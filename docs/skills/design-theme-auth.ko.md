# 로그인 전후의 화면과 테마 확인하기

[English](design-theme-auth.md) · [스킬 모음](../collections/app-delivery.ko.md)

테마 설정과 검증된 사용자 표시 이름을 받아 로그인 링크 또는 작업 화면을 렌더링합니다. 로그인 전후에 같은 테마를 적용하고 이름에 포함된 HTML 특수문자를 텍스트로 표시합니다.

## 사용 예

데모는 어두운 로그인 화면, 밝은 작업 화면, 이름에 꺾쇠가 있는 경우를 검사합니다. 인증 여부는 연동한 세션 검증기가 결정합니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/screen.py --demo
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill design-theme-auth
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/design-theme-auth.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/design-theme-auth/SKILL.md)
