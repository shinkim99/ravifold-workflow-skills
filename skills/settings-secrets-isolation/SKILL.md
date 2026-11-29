---
name: settings-secrets-isolation
description: Separate validated application settings from injected secrets and configure a client-specific TLS trust bundle. Use to keep secrets out of diagnostics or shared settings.
---

# Settings and secrets isolation

Read ordinary settings and credentials at the composition boundary. Give each downstream component only the values it needs. Expose a deliberately constructed diagnostics payload with public settings and a credential presence flag. Keep TLS verification enabled and load a custom trust bundle into the individual client's context when needed.

[The Python example](scripts/settings.py) uses explicit numeric validation, a redacted credential representation and a client-local TLS context. Run `python scripts/settings.py --demo` from the skill directory. The demo uses synthetic settings and confirms that diagnostics contain no credential value. It checks context flags locally. Test connectivity with your own trusted endpoint and CA configuration before use.
