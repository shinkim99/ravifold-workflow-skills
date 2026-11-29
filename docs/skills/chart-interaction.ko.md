# 차트별 확대 위치 기억하기

[English](chart-interaction.md) · [스킬 모음](../collections/research-workbench.ko.md)

추세 차트를 확대했다가 분포 화면을 보고 돌아왔을 때 원래 구간부터 이어서 살펴볼 수 있습니다. 모드별 숫자 축 범위를 주면 확대·이동·초기화 후 표시할 범위를 돌려줍니다.

## 사용 예

0–100 축에서 50을 중심으로 2배 확대하면 25–75입니다. 오른쪽으로 30 이동하면 축 끝에서 50–100으로 멈춥니다. Node.js 테스트가 이 값을 확인합니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
node --test scripts/viewport.test.mjs
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill chart-interaction
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/chart-interaction.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/chart-interaction/SKILL.md)
