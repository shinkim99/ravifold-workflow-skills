# Windows 백그라운드 작업의 종료 결과 받기

[English](silent-process-launcher.md) · [스킬 모음](../collections/app-delivery.ko.md)

선택한 실행 파일을 새 콘솔 창 없이 실행하고 관리 중인 PID와 종료 코드를 받습니다. 같은 작업 키가 실행 중이면 중복 실행을 거절합니다. 출력량이 제한된 작업에 맞습니다.

## 사용 예

Windows PowerShell 7 세션에서 아래 예제를 실행하면 자식 pwsh의 버전을 출력합니다. 인자는 배열로 전달하므로 공백과 한글을 포함한 값도 하나로 유지할 수 있습니다.

압축을 푼 스킬 폴더에서 실행하세요.

```powershell
./scripts/run-job.ps1 -TaskKey version-demo -ExecutablePath (Get-Command pwsh.exe).Source -ChildArguments @('--version')
```

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill silent-process-launcher
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/silent-process-launcher.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/silent-process-launcher/SKILL.md)
