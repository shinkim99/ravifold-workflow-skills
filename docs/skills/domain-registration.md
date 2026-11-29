# Compare intended DNS records with an export

[한국어](domain-registration.ko.md) · [Collection](../collections/app-delivery.md)

Compare a planned DNS change with records exported for the same zone. The local check validates names, values and TTLs for A, AAAA and CNAME records and reports missing or additional entries.

## Try it

Expanded and compressed forms of the same IPv6 address compare equal. The demo compares two different A record values and shows which value is missing and which is additional.

Run from the extracted skill directory.

```sh
python scripts/dns_plan.py --demo
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill domain-registration
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/domain-registration.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/domain-registration/SKILL.md)
