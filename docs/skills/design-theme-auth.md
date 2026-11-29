# Preview sign-in and workspace views across themes

[한국어](design-theme-auth.ko.md) · [Collection](../collections/app-delivery.md)

Render a sign-in link or a workspace from a theme preference and a verified display name. Both views use the same theme, and HTML characters in the name appear as text.

## Try it

The demo checks a dark sign-in screen, a light workspace and a display name containing angle brackets. Your session adapter supplies the verified identity.

Run from the extracted skill directory.

```sh
python scripts/screen.py --demo
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill design-theme-auth
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/design-theme-auth.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/design-theme-auth/SKILL.md)
