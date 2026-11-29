# 값을 공개하지 않고 필수 환경 설정 확인하기

[English](secrets-management.md) · [스킬 모음](../collections/app-delivery.ko.md)

앱이 시작하지 않을 때 .env 파일과 필요한 키 이름을 주면 누락·빈 값·문법 오류를 확인합니다. example 모드는 같은 키로 값이 비어 있는 배포용 템플릿을 만듭니다. python-dotenv가 필요합니다.

## 사용 예

새 폴더에서 아래 두 명령을 실행하면 빈 템플릿을 만든 뒤 누락된 키 이름 두 개를 돌려줍니다. 테스트용 값을 채우고 check를 다시 실행하면 complete가 나옵니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/check_env.py example demo.env APP_API_KEY APP_REGION
python scripts/check_env.py check demo.env APP_API_KEY APP_REGION
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill secrets-management
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/secrets-management.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/secrets-management/SKILL.md)
