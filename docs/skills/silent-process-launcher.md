# Run a Windows background job and keep its exit status

[한국어](silent-process-launcher.ko.md) · [Collection](../collections/app-delivery.md)

Start a chosen executable without a new console window and capture its managed PID and exit status. A second launch using the same active task key is rejected. Use it with jobs whose output is bounded.

## Try it

Run this from PowerShell 7 on Windows to print the child pwsh version. Pass child arguments as an array to preserve a value containing spaces or Korean characters.

Run from the extracted skill directory.

```powershell
./scripts/run-job.ps1 -TaskKey version-demo -ExecutablePath (Get-Command pwsh.exe).Source -ChildArguments @('--version')
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill silent-process-launcher
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/silent-process-launcher.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/silent-process-launcher/SKILL.md)
