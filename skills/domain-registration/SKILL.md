---
name: domain-registration
description: Prepare and validate an explicit DNS change plan for an owned zone, then compare exported live records with the intended records.
---

Confirm the DNS zone and intended host before preparing records. Use A for an IPv4 label, AAAA for IPv6, or a single CNAME for a hostname target. Record the old values and TTL for rollback. The helper checks an offline plan or compares it to an exported set for one zone. Apply changes through the existing DNS owner and check the authoritative response and TLS behavior separately.

Run `python scripts/dns_plan.py --demo`. For a preview use `python scripts/dns_plan.py plan.json --observed export.json`. Each file contains `zone` and `records` entries with `name`, `type`, `value`, and `ttl`.
