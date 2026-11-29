# Application UI and delivery

[Ravifold tools](../../README.md) · [한국어](app-delivery.ko.md)

Prepare application themes, branding, settings, and authentication integration. Verify deployment assets and the packaged Windows executable.

Start with the Next.js deployment check. It catches missing static files even when the document returns 200. The Windows example builds and executes a real binary. Authentication, DNS, and tunnel examples verify local contracts and configuration candidates.

| Skill | Use | Install ZIP |
|---|---|---|
| [Check a Next.js page and its deployed assets](../skills/nextjs-deploy-restart.md) | Verify a Next.js production deployment by checking a document and the same-origin static assets referenced by it. Use after builds and restarts or to diagnose incomplete deployment. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/nextjs-deploy-restart.zip) |
| [Run a real input through a packaged Windows app](../skills/desktop-app-packaging.md) | Build a local Windows executable with PyInstaller and verify the packaged application's normal input and self-check before release. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/desktop-app-packaging.zip) |
| [Preview Cloudflare Tunnel routing](../skills/cloudflare-deploy.md) | Prepare loopback-only Cloudflare Tunnel ingress, check hostname matches and validate a candidate configuration before a controlled deployment. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/cloudflare-deploy.zip) |
| [Compare intended DNS records with an export](../skills/domain-registration.md) | Prepare and validate an explicit DNS change plan for an owned zone, then compare exported live records with the intended records. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/domain-registration.zip) |
| [Check which routes require sign-in](../skills/auth-login-gate.md) | Protect application routes with a verified session and a default-deny route policy. Use after integrating a trusted login provider. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/auth-login-gate.zip) |
| [Preview sign-in and workspace views across themes](../skills/design-theme-auth.md) | Render a theme-aware login screen and private application header while using an existing verified session gate. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/design-theme-auth.zip) |
| [Keep a logo legible across themes](../skills/brand-asset-embedding.md) | Embed a placeholder or owned logo that adapts to light and dark themes using currentColor, SVG media rules, or an explicit image pair. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/brand-asset-embedding.zip) |
| [Keep the brand name visible when a logo fails](../skills/theme-logo-consistency.md) | Keep a user's theme selection across reloads and show a readable name when the logo image fails. Use for light/dark application headers and offline assets. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/theme-logo-consistency.zip) |
| [Check required environment settings without printing their values](../skills/secrets-management.md) | Check required dotenv key names and generate a blank example file from an explicit list. Use when setting up an environment template or diagnosing a UTF-8 BOM. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/secrets-management.zip) |
| [Separate credentials from configuration diagnostics](../skills/settings-secrets-isolation.md) | Separate validated application settings from injected secrets and configure a client-specific TLS trust bundle. Use to keep secrets out of diagnostics or shared settings. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/settings-secrets-isolation.zip) |
| [Run a Windows background job and keep its exit status](../skills/silent-process-launcher.md) | Start one explicitly selected local Windows background executable and report its managed PID and exit code. Use for visible, auditable noninteractive jobs. | [ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/silent-process-launcher.zip) |

[Collection v0.2.0 checksums](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt)
