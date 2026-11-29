---
name: rebuild-architecture-audit
description: Rebuild Studio로 Python·JS·TS 프로젝트의 기준판과 구조를 분석하고 리빌딩 후보 및 판본을 기록한다. 구조 점수, 수정 범위, 변경 우선순위 또는 리빌딩 전 기준이 필요할 때 사용한다.
---

# Rebuild Studio 구조 분석

Rebuild Studio 저장소와 로컬 서버를 사용한다. 이미 실행 중인 서버의 로컬 포트를 사용하거나 저장소에서 `python -B -X utf8 dashboard_server.py`로 시작한다. JS·TS 구문 분석에는 저장소의 `npm ci --ignore-scripts`로 준비한 TypeScript가 필요하다.

1. 사용자가 분석하려는 프로젝트 위치를 확인한다. 이 단계는 기준 사본을 저장하고 구조와 변경 후보를 조사한다.
2. Rebuild Studio 저장소 루트에서 실행한다. 포트가 다르면 `--port <포트>`를 `analyze` 앞에 둔다.

   ```powershell
   python -B -X utf8 rebuild_skill.py analyze "<프로젝트 경로>" --output "<분석 JSON 경로>"
   ```

3. JSON의 구조 점수, 측정 범위, 미확인, 후보와 근거 위치를 전달한다. `static_checks`는 정적 검사다. 구조 점수나 후보 목록에서 기존 기능 통과를 추정하지 않는다. 후보가 비어 있으면 관측된 분석 범위와 함께 보고한다.
4. 후속 리빌딩에는 이 JSON 파일과 같은 로컬 서버를 넘긴다. `job_id`, `baseline_fingerprint`, `generated_plan_sha256`는 서버의 기준 사본과 범용 변경 계획을 지정한다. JSON은 그대로 보존한다. `generated_plan_sha256`이 비어 있으면 대시보드의 프로젝트 전용 계획을 사용하거나 추가 검토가 필요하다.
