# 브라우저에 저장한 기록과 즐겨찾기 복원하기

[English](data-library.md) · [스킬 모음](../collections/research-workbench.ko.md)

측정 목록을 내보냈다가 다시 가져올 때 씁니다. IndexedDB 기록을 JSON으로 저장하고, 가져올 때 같은 ID를 갱신하면서 다른 ID와 즐겨찾기 값을 유지합니다.

## 사용 예

스킬 폴더에서 로컬 서버를 열고 /references/demo.html을 방문하세요. 즐겨찾기를 포함한 왕복 수입과 잘못된 수입 뒤 기존 데이터 보존을 검사합니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python -m http.server 8000 --bind 127.0.0.1
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill data-library
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/data-library.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/data-library/SKILL.md)
