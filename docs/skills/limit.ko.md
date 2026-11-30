# 저장된 컨텍스트 측정값이 기준선에 닿았는지 확인하기

[English](limit.md) · [스킬 모음](../collections/agent-operations.ko.md)

`limit`은 Context Meter가 저장한 JSON의 측정 시각, 최근 입력, 실효 한도로 기준선을 계산합니다. 현재 세션을 직접 측정하는 기능은 Codex용 Context Meter에서 제공합니다. Claude Cowork의 현재 사용량은 미지원입니다.

## 사용 예

예제는 1,000토큰 중 799토큰을 썼으므로 사용률 79.9%이고 80% 선은 800토큰입니다. 측정을 기다리는 입력은 waiting으로 유지됩니다.

압축을 푼 스킬 폴더에서 실행하세요.

```sh
python scripts/reading.py references/reading.json --threshold 80
```

## Codex에서 현재 측정값 저장하기

[Codex용 Context Meter ZIP](https://github.com/shinkim99/codex-context-meter/releases/download/v0.1.2/codex-context-meter.zip)과 아래 `limit` ZIP을 풉니다. Windows PowerShell에서 두 스킬 폴더가 들어 있는 디렉터리로 이동해 실행하세요. `limit`에는 Python 3.11 이상을 사용하세요.

```powershell
$reading = python ./codex-context-meter/scripts/context_meter.py status --json
if ($LASTEXITCODE -eq 0) {
    Set-Content -LiteralPath meter.json -Value $reading -Encoding ascii
    python ./limit/scripts/reading.py meter.json --threshold 80
}
```

실제 작업 중인 Codex 세션에서 실행하세요. 측정값 또는 대기 상태가 그대로 전달됩니다. `limit`은 저장한 입력의 관측 시각을 유지하고 기준선 도달 여부를 계산합니다.

## 이 스킬 설치

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill limit
```

[설치 ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/limit.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [실행 지침](../../skills/limit/SKILL.md) · [Context Meter](https://github.com/shinkim99/codex-context-meter/blob/main/README.ko.md)
