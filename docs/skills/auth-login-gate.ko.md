# 로그인이 필요한 경로 확인하기

[English](auth-login-gate.md) · [스킬 모음](../collections/app-delivery.ko.md)

상태 확인 페이지는 공개하고 작업 화면은 로그인한 사람에게만 보여 줄 때 씁니다. WSGI 앱에 세션 검증 함수와 공개할 HTTP 메서드·경로 쌍을 전달합니다.

## 사용 예

예제의 공개 GET 요청은 200입니다. 보호 경로에 대한 익명 요청은 401이고 검증된 테스트 세션은 200입니다. 실제 로그인 서비스는 호출자가 연결합니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/gate.py
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill auth-login-gate
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/auth-login-gate.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/auth-login-gate/SKILL.md)
