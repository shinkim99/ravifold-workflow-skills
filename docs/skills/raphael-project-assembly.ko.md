# 검증한 코드와 테스트로 분석 프로젝트 시작하기

[English](raphael-project-assembly.md) · [스킬 모음](../collections/agent-operations.ko.md)

분석을 시작할 때 기준 코드와 테스트를 한 쌍으로 가져옵니다. 예제의 파일 해시를 매니페스트와 대조한 다음 새 디렉터리에 분석 함수, 테스트, 생성 영수증을 씁니다.

## 사용 예

아래 명령으로 새 폴더를 만든 뒤 그 안에서 python -m unittest discover -s tests를 실행하세요. 테스트는 0과 10을 평균에 넣고 결측값을 제외해 5를 확인합니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/assemble.py new-analysis
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill raphael-project-assembly
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/raphael-project-assembly.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/raphael-project-assembly/SKILL.md)
