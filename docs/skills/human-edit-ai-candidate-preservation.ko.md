# 사람의 수정본과 늦게 온 AI 초안을 함께 보존하기

[English](human-edit-ai-candidate-preservation.md) · [스킬 모음](../collections/change-and-editing.ko.md)

AI가 초안을 만드는 사이 사람이 문서를 편집할 수 있습니다. 저장에는 읽었던 리비전을 요구하고, 생성 결과는 별도 후보 ID로 보관해 검토 후 적용합니다.

## 사용 예

데모에서는 늦은 초안이 도착해도 사람 문서가 그대로 남고, 오래된 저장·승인 요청은 거절됩니다. 한 프로세스의 메모리 내 예제입니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python -B scripts/document.py
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill human-edit-ai-candidate-preservation
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/human-edit-ai-candidate-preservation-v0.2.1/human-edit-ai-candidate-preservation.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/human-edit-ai-candidate-preservation-v0.2.1/SHA256SUMS.txt) · [실행 지침](../../skills/human-edit-ai-candidate-preservation/SKILL.md)
