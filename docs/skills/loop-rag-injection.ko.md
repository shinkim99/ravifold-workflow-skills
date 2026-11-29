# 인용한 원문의 판본과 바이트 구간 확인하기

[English](loop-rag-injection.md) · [스킬 모음](../collections/agent-operations.ko.md)

에이전트에 전달한 문구를 나중에 같은 원문에서 찾을 때 씁니다. 프로젝트 안의 파일 경로, 전체 해시, 시작·끝 바이트와 작업 ID로 구간 영수증을 생성합니다.

## 사용 예

데모는 원문의 지정 구간 해시를 확인하고 파일 밖까지 이어지는 범위를 거절합니다. 한글 파일에서도 오프셋 단위는 바이트입니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/receipt.py --demo
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill loop-rag-injection
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/loop-rag-injection.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/loop-rag-injection/SKILL.md)
