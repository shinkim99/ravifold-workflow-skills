# Check a Next.js page and its deployed assets

[한국어](nextjs-deploy-restart.ko.md) · [Collection](../collections/app-delivery.md)

A deployed page can return HTML even when its JavaScript or CSS is missing. Give the probe a page URL and it fetches the referenced same-origin /_next/static/ assets.

## Try it

The local demo passes a healthy page and fails one with a missing stylesheet and one without static assets. Deployments using a separate CDN need a probe for that host.

Run from the extracted skill directory.

```sh
python scripts/verify_deploy.py --demo
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill nextjs-deploy-restart
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/nextjs-deploy-restart.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/nextjs-deploy-restart/SKILL.md)
