---
name: nextjs-deploy-restart
description: Verify a Next.js production deployment by checking a document and the same-origin static assets referenced by it. Use after builds and restarts or to diagnose incomplete deployment.
---

# Next.js deployment verification

Build a candidate into its own output directory. Use the service's existing release procedure to switch traffic after a health check. Keep the previously verified release available for rollback. Confirm the serving document renders and the emitted script and stylesheet URLs return bytes from the same release. Include representative routes such as an authenticated landing page when your test environment can safely provide its own authorization.

Run [the same-origin asset checker](scripts/verify_deploy.py) from this folder against a URL you operate:

```sh
python scripts/verify_deploy.py http://127.0.0.1:3000/
python scripts/verify_deploy.py --demo
```

The probe uses GET to read the document and check its referenced `/_next/static/` assets. It fails when the document is redirected, has no matching assets, or links to an asset returning an unsuccessful, empty, or HTML response. Check deployments with separate CDN hosts or protected routes using their deployment-specific probes. The demo starts an ephemeral local fixture with a healthy route and two broken routes.
