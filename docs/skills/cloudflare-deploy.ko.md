# 터널이 어느 로컬 서비스로 연결될지 확인하기

[English](cloudflare-deploy.md) · [스킬 모음](../collections/app-delivery.ko.md)

호스트명과 로컬 포트 목록을 주면 Cloudflare Tunnel의 ingress 설정 조각을 생성합니다. 트래픽 전환 전에 각 주소가 어느 프로세스에 연결될지 살펴볼 수 있습니다.

## 사용 예

예제의 두 호스트는 각각 지정한 루프백 포트에 연결되고 미등록 호스트는 404 규칙에 걸립니다. 생성한 조각은 운영 설정에 합친 뒤 cloudflared로 검증하세요.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/ingress.py --demo
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill cloudflare-deploy
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/cloudflare-deploy.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/cloudflare-deploy/SKILL.md)
