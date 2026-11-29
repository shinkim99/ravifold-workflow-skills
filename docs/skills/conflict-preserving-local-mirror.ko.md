# 두 사람이 고친 사본을 원문 보존 상태로 비교하기

[English](conflict-preserving-local-mirror.md) · [스킬 모음](../collections/change-and-editing.ko.md)

한 사람은 문서의 담당자를, 다른 사람은 날짜를 고쳤을 때 씁니다. 공통 원문과 두 편집본을 주면 Git의 3-way 병합으로 합쳐질 텍스트를 미리 볼 수 있습니다.

## 사용 예

서로 다른 줄은 함께 반영되고 같은 줄을 다르게 고치면 충돌 표시가 남습니다. 세 파일은 그대로 유지됩니다. 아래 데모는 사본 보존을 시험하며 미리보기 명령은 실행 지침에 있습니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python -B scripts/reconcile.py --demo
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill conflict-preserving-local-mirror
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/conflict-preserving-local-mirror-v0.2.1/conflict-preserving-local-mirror.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/conflict-preserving-local-mirror-v0.2.1/SHA256SUMS.txt) · [실행 지침](../../skills/conflict-preserving-local-mirror/SKILL.md)
