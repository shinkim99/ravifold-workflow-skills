# 저장된 컨텍스트 측정값이 기준선에 닿았는지 확인하기

[English](limit.md) · [스킬 모음](../collections/agent-operations.ko.md)

Context Meter가 출력한 JSON에 측정 시각, 최근 입력, 실효 한도가 있으면 지정한 기준선까지 계산합니다. 팝업을 보려면 메인 화면의 Context Meter를 여세요.

## 사용 예

예제는 1,000토큰 중 799토큰을 썼으므로 사용률 79.9%이고 80% 선은 800토큰입니다. 측정을 기다리는 입력은 waiting으로 유지됩니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/reading.py references/reading.json --threshold 80
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill limit
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/limit.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/limit/SKILL.md) · [Context Meter](https://github.com/shinkim99/codex-context-meter/blob/main/README.ko.md)
