# 기록 순서를 살려 추세와 분포 그리기

[English](chart-render.md) · [스킬 모음](../collections/research-workbench.ko.md)

시간과 온도를 담은 측정 JSON을 받아 PNG나 SVG를 만듭니다. 추세에서는 결측 위치에 선이 끊기고, 분포에서는 측정한 값만 집계합니다. Matplotlib이 필요합니다.

## 사용 예

같은 시각의 온도가 20, 0, 15 순서로 들어오면 그 순서대로 점을 잇습니다. 기본 예제의 출력 요약에는 관측 2개와 결측 1개가 표시됩니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/render_chart.py references/measurements.json trend.svg --view trend
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill chart-render
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/chart-render-v0.2.1/chart-render.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/chart-render-v0.2.1/SHA256SUMS.txt) · [실행 지침](../../skills/chart-render/SKILL.md)
