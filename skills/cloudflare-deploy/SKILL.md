---
name: cloudflare-deploy
description: Prepare loopback-only Cloudflare Tunnel ingress, check hostname matches and validate a candidate configuration before a controlled deployment.
---

Confirm ownership of the destination hostname, service port, Access policy and rollback target. Generate an ingress candidate for the existing tunnel. Keep the final HTTP 404 fallback and place any broad rules after exact hostnames. Read the [Cloudflare ingress documentation](https://developers.cloudflare.com/tunnel/features/locally-managed-tunnels/configuration-file/).

Run `python scripts/ingress.py --demo` for a synthetic two-route case, or `python scripts/ingress.py plan.json` to print an ingress fragment. Plan entries contain `hostname` and `port`. Merge the fragment into the operator's existing configuration and use `cloudflared tunnel ingress validate` plus `cloudflared tunnel ingress rule` before switching traffic. The local example only covers ingress generation and rule selection.
