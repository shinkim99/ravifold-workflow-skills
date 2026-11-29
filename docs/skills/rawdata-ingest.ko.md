# 구분자와 단위가 다른 측정표 읽기

[English](rawdata-ingest.md) · [스킬 모음](../collections/research-workbench.ko.md)

장비가 내보낸 시간·온도 표를 초·섭씨 기준 JSON으로 바꿉니다. 지원하는 열 이름을 확인해 단위를 변환하고 실측 0과 빈 측정값을 구분합니다.

## 사용 예

같은 두 행을 쉼표·탭·세미콜론으로 읽어 같은 측정 레코드를 얻었습니다. 탭 파일은 --delimiter tab, 세미콜론 파일은 --delimiter semicolon을 지정하세요.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/normalize_csv.py references/measurements.csv measurements.json
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill rawdata-ingest
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/rawdata-ingest-v0.2.1/rawdata-ingest.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/rawdata-ingest-v0.2.1/SHA256SUMS.txt) · [실행 지침](../../skills/rawdata-ingest/SKILL.md)
