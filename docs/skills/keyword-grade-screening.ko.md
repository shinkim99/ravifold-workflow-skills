# 자료를 먼저 선별하고 근거 있는 등급만 붙이기

[English](keyword-grade-screening.md) · [스킬 모음](../collections/research-workbench.ko.md)

문서 ID·텍스트·분류 코드에 포함어와 제외어를 적용합니다. 통과한 문서에 독립 검토 결과가 있으면 등급과 근거를 붙이고, 나머지는 검토 대기로 둡니다.

## 사용 예

예제 세 건 가운데 a는 등급 A, b는 분류 코드로 통과한 검토 대기, c는 제외어 때문에 제외됩니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/screen.py references/fixture.json
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill keyword-grade-screening
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/keyword-grade-screening.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/keyword-grade-screening/SKILL.md)
