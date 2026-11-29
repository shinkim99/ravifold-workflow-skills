# Preview Cloudflare Tunnel routing

[한국어](cloudflare-deploy.ko.md) · [Collection](../collections/app-delivery.md)

Turn a list of hostnames and local ports into a Cloudflare Tunnel ingress fragment. Inspect where each address will send traffic before changing the live configuration.

## Try it

The demo routes two hosts to their assigned loopback ports and sends an unknown host to the 404 rule. Validate the merged configuration with cloudflared before switching traffic.

Run from the extracted skill directory.

```sh
python scripts/ingress.py --demo
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill cloudflare-deploy
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/cloudflare-deploy.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/cloudflare-deploy/SKILL.md)
