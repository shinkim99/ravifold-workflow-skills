---
name: auth-login-gate
description: Protect application routes with a verified session and a default-deny route policy. Use after integrating a trusted login provider.
---

Keep the public route allowlist small. Integrate the gate after the identity provider callback and existing session verification. Store the validated identity in the request context and gate every protected method. Use TLS and the provider's session expiry and CSRF protection for state changes. Keep the provider's login, logout, storage and revocation contracts.

Run `python scripts/gate.py` to run the WSGI demonstration. It checks an explicit public route, an anonymous request, a forged header and a verified synthetic session. The verifier callback must be supplied by the actual login integration.
