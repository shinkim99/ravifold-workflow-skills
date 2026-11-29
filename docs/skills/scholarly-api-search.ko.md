# 두 문헌 검색에서 겹치거나 빠진 DOI 찾기

[English](scholarly-api-search.md) · [스킬 모음](../collections/research-workbench.ko.md)

Crossref와 Europe PMC에 쓴 검색식과 결과를 출처별로 보존합니다. 저장된 검색 기록을 다시 읽으면 두 번의 검색에서 공통·누락·추가된 DOI를 확인할 수 있습니다.

## 사용 예

오프라인 예제에서는 대문자 DOI URL과 같은 논문의 짧은 DOI가 공통 1건으로 잡힙니다. DOI가 없는 결과도 별도로 남습니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/check_search_replay.py references/replay.json
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill scholarly-api-search
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/scholarly-api-search.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/scholarly-api-search/SKILL.md)
