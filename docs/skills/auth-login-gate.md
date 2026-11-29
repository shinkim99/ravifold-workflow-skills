# Check which routes require sign-in

[한국어](auth-login-gate.ko.md) · [Collection](../collections/app-delivery.md)

Keep a health check public while requiring sign-in for a workspace. Wrap the WSGI app with your session verifier and the specific method and path pairs you want to expose.

## Try it

The public GET returns 200. On the protected route the anonymous request gets 401 and the verified test session gets 200. Connect your own login provider through the verifier.

Run from the extracted skill directory.

```sh
python scripts/gate.py
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill auth-login-gate
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/auth-login-gate.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/auth-login-gate/SKILL.md)
