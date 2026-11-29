# 앱 화면과 배포

[라피폴드 도구](../../README.ko.md) · [English](app-delivery.md)

테마·로고부터 설정과 인증 연결까지 앱을 준비하고, 배포 뒤 화면이 불러오는 파일과 Windows 실행 파일을 확인합니다.

먼저 `nextjs-deploy-restart` 예제를 실행해 보세요. 문서가 200이어도 필요한 정적 파일이 빠진 경우를 찾아냅니다. Windows 예제는 실제 실행 파일의 빌드와 동작을 확인합니다. 인증·DNS·터널은 로컬 예제로 연결 계약과 설정 후보를 점검합니다.

| 스킬 | 용도 | 설치 ZIP |
|---|---|---|
| [배포 뒤 HTML과 정적 파일을 함께 확인하기](../skills/nextjs-deploy-restart.ko.md) | 배포 뒤 문서와 같은 출처의 정적 자산 GET 검증 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/nextjs-deploy-restart.zip) |
| [빌드한 Windows 실행 파일에 실제 입력 넣어 보기](../skills/desktop-app-packaging.ko.md) | PyInstaller로 합성 Windows 실행 파일을 빌드해 실제 실행 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/desktop-app-packaging.zip) |
| [터널이 어느 로컬 서비스로 연결될지 확인하기](../skills/cloudflare-deploy.ko.md) | 루프백 접근만 허용하는 터널 라우팅 후보와 기본 404 검증 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/cloudflare-deploy.zip) |
| [DNS 변경 계획과 내보낸 레코드 대조하기](../skills/domain-registration.ko.md) | 소유 도메인의 DNS 변경 계획을 검증하고 관측 레코드와 비교 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/domain-registration.zip) |
| [로그인이 필요한 경로 확인하기](../skills/auth-login-gate.ko.md) | 검증된 세션을 받는 기본 거부 방식의 공개·보호 경로 확인 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/auth-login-gate.zip) |
| [로그인 전후의 화면과 테마 확인하기](../skills/design-theme-auth.ko.md) | 인증 상태를 반영하는 로그인·작업 화면의 테마 예제 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/design-theme-auth.zip) |
| [테마가 바뀌어도 읽히는 로고 넣기](../skills/brand-asset-embedding.ko.md) | currentColor·SVG 미디어 규칙·테마별 이미지 적용 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/brand-asset-embedding.zip) |
| [로고가 빠져도 이름과 테마 유지하기](../skills/theme-logo-consistency.ko.md) | 테마 선택 복원과 로고 이미지 오류 시 텍스트 표시 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/theme-logo-consistency.zip) |
| [값을 공개하지 않고 필수 환경 설정 확인하기](../skills/secrets-management.ko.md) | dotenv 필수 키 확인, BOM 검출과 빈 예제 생성 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/secrets-management.zip) |
| [설정 진단에서 인증 값 분리하기](../skills/settings-secrets-isolation.ko.md) | 일반 설정, 비밀값, 클라이언트 전용 TLS 신뢰 설정 분리 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/settings-secrets-isolation.zip) |
| [Windows 백그라운드 작업의 종료 결과 받기](../skills/silent-process-launcher.ko.md) | 사용자가 지정한 Windows 작업 기동, PID·종료 상태 확인 및 중복 실행 거부 | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/silent-process-launcher.zip) |

[v0.2.0 묶음의 SHA-256 체크섬](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt)
