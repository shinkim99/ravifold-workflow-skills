# Separate credentials from configuration diagnostics

[한국어](settings-secrets-isolation.ko.md) · [Collection](../collections/app-delivery.md)

Keep the credential in a separate object when checking a timeout or a custom CA bundle. Diagnostics expose the timeout and whether a credential and custom CA are present.

## Try it

The demo uses a synthetic value and verifies that it stays out of diagnostics and object representations. It also checks certificate and hostname verification on the TLS context.

Run from the extracted skill directory.

```sh
python scripts/settings.py --demo
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill settings-secrets-isolation
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/settings-secrets-isolation.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/settings-secrets-isolation/SKILL.md)
