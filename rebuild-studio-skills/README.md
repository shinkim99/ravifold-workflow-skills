# Rebuild Studio 스킬

이 배포판에는 Codex 스킬 문서 두 개와 MIT 라이선스가 들어 있습니다. 실행에는 기존 Rebuild Studio 프로그램과 로컬 서버에 대한 별도 접근 권한이 필요합니다.

| 스킬 | 역할 |
| --- | --- |
| [`rebuild-architecture-audit`](rebuild-architecture-audit/SKILL.md) | 기준 사본의 구조를 분석하고 변경 후보와 판본 정보를 JSON으로 저장합니다. |
| [`rebuild-verified-refactor`](rebuild-verified-refactor/SKILL.md) | 같은 분석 JSON을 받아 격리 사본에서 변경을 적용하고 전후 구조와 기능을 검증합니다. |

두 ZIP은 각각 이름이 같은 스킬 폴더를 포함합니다. Codex 프로젝트의 `.agents/skills/` 아래에 폴더를 넣고, Rebuild Studio에 접근할 수 있는 환경에서 실행하세요. 패키지에는 프로그램 소스나 실행 파일이 들어 있지 않습니다.

---

These two MIT-licensed Codex skill definitions require a separately available Rebuild Studio installation and its local server. The analysis skill saves a revision-bound JSON report. The rebuild skill consumes that report and checks the baseline and candidate in isolated snapshots. Each ZIP contains a named skill folder with its instructions and license.
