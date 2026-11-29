---
name: data-library
description: Store small local measurement records in IndexedDB with classification and favorites. Use to validate a portable JSON export and restore it in one transaction.
---

# Local measurement library

Keep a stable record identifier, measurement family and favorite state. The example stores summary records. Store raw files separately under the application's retention policy and link them by stable ID. Use versioned JSON for portable exports. Validate the entire import before opening the write transaction. Offer the user an explicit merge decision for conflicting IDs.

[Module and schema](scripts/library.mjs) use IndexedDB and an atomic merge that overwrites imported IDs. It leaves unrelated records in place. Serve this folder locally with `python -m http.server 8000 --bind 127.0.0.1` and open `/references/demo.html` in a browser. The [demo](references/demo.html) checks favorite state through a JSON round trip and tests an invalid import without changing the destination.
