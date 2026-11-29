# 모델 호출 비용을 작업 단계별로 계산하기

[English](api-cost-tracking.md) · [스킬 모음](../collections/agent-operations.ko.md)

모델별 입력·출력 단가표와 사용 기록을 넣으면 초안 작성과 검토에 각각 얼마가 들었는지 확인할 수 있습니다. 가격표에 없는 모델은 행 번호와 함께 따로 표시합니다.

## 사용 예

예제 단가에서 초안은 0.0060 USD, 검토는 0.0038 USD입니다. 두 단계의 합계는 0.0098 USD입니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/calculate.py references/rates.json references/usage.json
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill api-cost-tracking
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/api-cost-tracking.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/api-cost-tracking/SKILL.md)
