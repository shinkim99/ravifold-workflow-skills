# 앱 화면과 배포

[라피폴드 도구](../../README.ko.md) · [English](app-delivery.md)

테마·로고부터 설정과 인증 연결까지 앱을 준비하고, 배포 뒤 화면이 불러오는 파일과 Windows 실행 파일을 확인합니다.

먼저 `nextjs-deploy-restart` 예제를 실행해 보세요. 문서가 200이어도 필요한 정적 파일이 빠진 경우를 찾아냅니다. Windows 예제는 실제 실행 파일의 빌드와 동작을 확인합니다. 인증·DNS·터널은 로컬 예제로 연결 계약과 설정 후보를 점검합니다.

| 스킬 | 용도 | 설치 ZIP |
|---|---|---|
| [nextjs-deploy-restart](../../skills/nextjs-deploy-restart/SKILL.md) | 배포 뒤 문서와 같은 출처의 정적 자산 GET 검증 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/nextjs-deploy-restart.zip) |
| [desktop-app-packaging](../../skills/desktop-app-packaging/SKILL.md) | PyInstaller로 합성 Windows 실행 파일을 빌드해 실제 실행 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/desktop-app-packaging.zip) |
| [cloudflare-deploy](../../skills/cloudflare-deploy/SKILL.md) | 루프백 접근만 허용하는 터널 라우팅 후보와 기본 404 검증 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/cloudflare-deploy.zip) |
| [domain-registration](../../skills/domain-registration/SKILL.md) | 소유 도메인의 DNS 변경 계획을 검증하고 관측 레코드와 비교 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/domain-registration.zip) |
| [auth-login-gate](../../skills/auth-login-gate/SKILL.md) | 검증된 세션을 받는 기본 거부 방식의 공개·보호 경로 확인 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/auth-login-gate.zip) |
| [design-theme-auth](../../skills/design-theme-auth/SKILL.md) | 인증 상태를 반영하는 로그인·작업 화면의 테마 예제 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/design-theme-auth.zip) |
| [brand-asset-embedding](../../skills/brand-asset-embedding/SKILL.md) | currentColor·SVG 미디어 규칙·테마별 이미지 적용 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/brand-asset-embedding.zip) |
| [theme-logo-consistency](../../skills/theme-logo-consistency/SKILL.md) | 테마 선택 복원과 로고 이미지 오류 시 텍스트 표시 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/theme-logo-consistency.zip) |
| [secrets-management](../../skills/secrets-management/SKILL.md) | dotenv 필수 키 확인, BOM 검출과 빈 예제 생성 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/secrets-management.zip) |
| [settings-secrets-isolation](../../skills/settings-secrets-isolation/SKILL.md) | 일반 설정, 비밀값, 클라이언트 전용 TLS 신뢰 설정 분리 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/settings-secrets-isolation.zip) |
| [silent-process-launcher](../../skills/silent-process-launcher/SKILL.md) | 사용자가 지정한 Windows 작업 기동, PID·종료 상태 확인 및 중복 실행 거부 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/silent-process-launcher.zip) |

[설치 파일의 SHA-256 체크섬](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt)
