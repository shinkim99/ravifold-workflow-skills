# 늦게 도착한 조회가 최신 상태를 덮지 않게 하기

[English](generation-guarded-status-cache.md) · [스킬 모음](../collections/change-and-editing.ko.md)

새로고침이나 재시작 직후 예전 상태가 다시 표시되는 화면에 씁니다. 같은 세대의 중복 조회는 합치고, 무효화 전에 시작한 조회가 최신 캐시를 갱신하지 않도록 합니다.

## 사용 예

Node.js 24 테스트는 오래된 요청과 새 요청을 서로 다른 순서로 완료합니다. 화면이 닫힌 뒤 도착한 응답을 반영하지 않는지도 확인합니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
node --test scripts/cache.test.mts
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill generation-guarded-status-cache
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/generation-guarded-status-cache.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/generation-guarded-status-cache/SKILL.md)
