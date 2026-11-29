# DNS 변경 계획과 내보낸 레코드 대조하기

[English](domain-registration.md) · [스킬 모음](../collections/app-delivery.ko.md)

관리하는 도메인의 변경 계획과 관측한 레코드를 주면 누락되거나 추가된 항목을 찾습니다. A·AAAA·CNAME의 이름, 값, TTL을 로컬에서 검사합니다.

## 사용 예

같은 IPv6 주소의 축약·전개 표기는 같은 값으로 읽습니다. 데모에서는 서로 다른 A 레코드 두 값을 대조해 빠진 값과 추가된 값을 보여 줍니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/dns_plan.py --demo
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill domain-registration
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/domain-registration.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/domain-registration/SKILL.md)
