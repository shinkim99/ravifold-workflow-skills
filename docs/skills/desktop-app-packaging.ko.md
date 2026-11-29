# 빌드한 Windows 실행 파일에 실제 입력 넣어 보기

[English](desktop-app-packaging.md) · [스킬 모음](../collections/app-delivery.ko.md)

Python 스크립트를 배포할 때 실행 파일이 생성되고 계산까지 되는지 확인합니다. 프로젝트 환경에 PyInstaller를 설치하고 새 출력 디렉터리를 지정하세요.

## 사용 예

빌드 도구가 실행 파일에 온도 0과 20을 넘겨 개수 2와 평균 10을 확인합니다. 성공하면 파일명, 바이트 수와 SHA-256을 반환합니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/build.py --output demo-package
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill desktop-app-packaging
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/desktop-app-packaging.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/desktop-app-packaging/SKILL.md)
