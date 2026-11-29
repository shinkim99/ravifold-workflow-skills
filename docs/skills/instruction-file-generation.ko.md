# 프로젝트 지침을 만들고 수동 편집 여부 확인하기

[English](instruction-file-generation.md) · [스킬 모음](../collections/agent-operations.ko.md)

프로젝트 목적, 진입 명령, 검증 명령을 주면 AGENTS.md 또는 CLAUDE.md를 생성합니다. 사람이 지침을 고친 뒤에는 같은 명령에 --verify를 붙여 차이를 확인할 수 있습니다.

## 사용 예

새 폴더에서 아래 명령으로 파일을 만들고 --verify를 붙여 재실행하면 matched가 나옵니다. 파일을 바꾸면 different, 파일이 빠지면 missing을 표시합니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/generate.py --kind AGENTS --purpose "Analyze samples" --entry "python app.py" --check "python -m unittest" --output AGENTS.md
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill instruction-file-generation
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/instruction-file-generation-v0.2.1/instruction-file-generation.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/instruction-file-generation-v0.2.1/SHA256SUMS.txt) · [실행 지침](../../skills/instruction-file-generation/SKILL.md)
