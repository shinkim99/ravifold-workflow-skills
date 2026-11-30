# 장비 CSV에서 추세와 분포 그리기

[English](chart-render.md) · [스킬 모음](../collections/research-workbench.ko.md)

대표 스킬 `chart-render`는 측정값을 추세와 분포 차트로 출력합니다. 원본 CSV는 묶음에 포함된 [rawdata-ingest 어댑터](rawdata-ingest.ko.md)로 먼저 정규화합니다. 이미 `measurement-records/1` 형식의 JSON이 있으면 바로 차트를 만들 수 있습니다. Python과 Matplotlib이 필요합니다.

## 사용 예

압축을 푼 `chart-render` 폴더에서 실행하세요.

```sh
python scripts/normalize_csv.py references/measurements.csv normalized.json
python scripts/render_chart.py normalized.json trend.png --view trend
python scripts/render_chart.py normalized.json distribution.svg --view distribution
```

두 출력 요약에 관측 2건, 결측 1건, 온도 범위 0~20.5°C가 표시됩니다. 실측한 0°C는 집계에 남고, 결측 위치에서 추세선이 끊깁니다. 같은 시각에 여러 값이 있으면 추세선은 입력 순서를 유지합니다.

CSV는 초·섭씨(`elapsed_s`, `temperature_c`) 또는 밀리초·켈빈(`elapsed_ms`, `temperature_k`) 헤더를 사용할 수 있습니다. 탭이나 세미콜론 파일은 정규화할 때 `--delimiter tab` 또는 `--delimiter semicolon`을 지정합니다. 정규화 파일과 차트는 새 이름으로 저장하세요.

## 선택 · 차트 결과를 보고서로 남기기

보고서가 필요하면 차트 명령의 출력 요약에서 관측·결측 건수와 범위를 `summary`에 옮기고, 해석은 `analysis`에 작성합니다. `references`에는 정규화한 JSON과 출력 차트의 링크를 넣습니다. [report-generation](report-generation.ko.md) 예제처럼 Markdown을 만든 뒤 생성 영수증으로 저장 사본을 대조합니다. 공개 합성 예제에서 이 수동 인계와 SHA-256 일치를 확인했습니다.

## 이 스킬 설치

ZIP을 풀어 `SKILL.md`가 들어 있는 `chart-render` 폴더를 사용하는 에이전트의 스킬 경로로 옮기세요. 원본 파일의 해시·중복 검사에는 독립 배포된 [rawdata-ingest](rawdata-ingest.ko.md)를 사용합니다.

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/chart-render-v0.2.2/chart-render.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/chart-render-v0.2.2/SHA256SUMS.txt) · [실행 지침](../../skills/chart-render/SKILL.md)
