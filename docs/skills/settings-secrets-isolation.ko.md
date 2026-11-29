# 설정 진단에서 인증 값 분리하기

[English](settings-secrets-isolation.md) · [스킬 모음](../collections/app-delivery.ko.md)

요청 시간 제한이나 사용자 CA 설정을 확인할 때 인증 값은 별도 객체에 둡니다. 진단 출력은 시간 제한, 인증 값 유무와 사용자 CA 사용 여부만 담습니다.

## 사용 예

예제는 합성 값을 넣어 진단과 객체 표시에 자격 값이 없는지 확인합니다. 생성된 TLS 컨텍스트의 인증서 검증과 호스트명 검사도 점검합니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/settings.py --demo
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill settings-secrets-isolation
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/settings-secrets-isolation.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/settings-secrets-isolation/SKILL.md)
