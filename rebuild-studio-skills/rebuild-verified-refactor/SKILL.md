---
name: rebuild-verified-refactor
description: Rebuild Studio 구조 분석 JSON을 받아 같은 기준판의 범용 변경 계획을 격리 사본에 적용하고 전후 구조·동작 검증과 결과 ZIP을 확인한다. 이미 분석한 후보의 리빌딩이나 회귀 검증이 필요할 때 사용한다.
---

# Rebuild Studio 리빌딩과 검증

사용자가 수정 검증을 요청한 프로젝트에 대해, `rebuild-architecture-audit`가 만든 분석 JSON과 당시 Rebuild Studio 작업이 남은 같은 로컬 서버를 사용한다. 분석 JSON이 없으면 먼저 해당 스킬로 만든다. 범용 계획에는 `generated_plan_sha256`이 있어야 한다. 지문이나 계획이 달라졌으면 새로운 분석 결과를 검토하고 이어간다.

Rebuild Studio 저장소 루트에서 실행한다. 포트가 다르면 `--port <포트>`를 `rebuild` 앞에 둔다.

```powershell
python -B -X utf8 rebuild_skill.py rebuild "<분석 JSON 경로>" --output "<리빌딩 결과 JSON 경로>"
```

- 명령은 서버의 동일 작업에 들어 있는 계획을 실행한다. 분석 JSON의 설명에 따라 패치를 새로 작성할 필요가 없다.
- `function_checks.status=passed`면 전후에서 동일하게 통과한 기존 검사와 검사 범위를 전달한다. `structural_only`와 종료 코드 2는 구조 검증·결과 사본까지 있으며 기능을 확인하지 못했다는 뜻이다. 전후 검사를 실행하려면 기존 Linux·WSL의 bubblewrap 격리와 대상 프로젝트의 검사 런타임을 사용한다.
- 실패 시 결과 JSON의 오류와 가능한 검사 근거를 확인한다. 기준 사본 변경이나 회귀가 확인되면 결과 ZIP을 인수하지 않는다. 환경을 고친 뒤 기존 실패 실행을 다시 시작할 때만 `--retry`를 사용한다. 진행 중인 동일 작업은 기다리고 완료 작업은 결과를 다시 읽는다. 변경 근거가 없으면 `outcome`의 유지·추가 검토·지원 범위 밖 판정을 사용한다.
- 결과에 기준·후보 지문, 구조 변화, 실행한 시험의 범위와 통과 수, ZIP 링크를 기록한다. 다음 변경까지 비교해야 하면 이 두 판본의 사본에서 실제 변경 하나를 동일 입력으로 재실행하고 그 결과를 별도로 기록한다.
