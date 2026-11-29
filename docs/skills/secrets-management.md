# Check required environment settings without printing their values

[한국어](secrets-management.ko.md) · [Collection](../collections/app-delivery.md)

Give the checker a dotenv file and the required key names when an app fails to start. It reports missing or empty settings and syntax errors. Example mode writes a blank shareable template. Requires python-dotenv.

## Try it

In a fresh folder the commands create a blank template and report the two unfilled key names. Fill in disposable test values and rerun check to see complete.

Run from the extracted skill directory.

```sh
python scripts/check_env.py example demo.env APP_API_KEY APP_REGION
python scripts/check_env.py check demo.env APP_API_KEY APP_REGION
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill secrets-management
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/secrets-management.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/secrets-management/SKILL.md)
