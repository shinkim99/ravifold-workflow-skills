# 배포 뒤 HTML과 정적 파일을 함께 확인하기

[English](nextjs-deploy-restart.md) · [스킬 모음](../collections/app-delivery.ko.md)

배포 직후 첫 페이지가 열려도 자바스크립트나 CSS가 빠져 화면이 멈출 수 있습니다. 페이지 URL에서 같은 출처의 /_next/static/ 링크를 찾아 실제로 읽어 봅니다.

## 사용 예

로컬 데모에서 정상 페이지는 통과하고 CSS가 404인 페이지와 정적 자산이 없는 페이지는 실패합니다. 별도 CDN을 쓰는 배포에는 해당 환경의 점검도 필요합니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/verify_deploy.py --demo
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill nextjs-deploy-restart
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/nextjs-deploy-restart.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/nextjs-deploy-restart/SKILL.md)
