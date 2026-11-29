# 저장된 보고서가 생성한 파일과 같은지 확인하기

[English](report-generation.md) · [스킬 모음](../collections/research-workbench.ko.md)

편집 내용, 검토 결과와 인용을 담은 JSON에서 Markdown을 만들고 생성 영수증을 남깁니다. 저장된 파일을 그 영수증과 대조하면 다른 사본을 전달하는 실수를 찾을 수 있습니다.

## 사용 예

두 명령을 순서대로 실행하면 일치 여부를 확인할 수 있습니다. 길이를 유지한 채 한 바이트를 바꿔도 해시가 달라지고, 파일이 빠지면 missing을 반환합니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/render_report.py references/report.json report.md > receipt.json
python scripts/check_report_readback.py report.md --receipt receipt.json
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill report-generation
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/report-generation-v0.2.1/report-generation.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/report-generation-v0.2.1/SHA256SUMS.txt) · [실행 지침](../../skills/report-generation/SKILL.md)
