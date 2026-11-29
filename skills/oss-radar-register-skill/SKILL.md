---
name: oss-radar-register-skill
description: Prepare a local skill catalog update after verifying a public GitHub release URL and an independently trusted ZIP hash.
---

Start from a named skill, runtime and fixed public GitHub release URL. Verify the ZIP against the trusted release checksum. Preserve the existing row for the same name and runtime while updating its release metadata. Preview the resulting JSON before using the project's existing publisher.

Run `python scripts/catalog.py --demo` to check first registration, update, and a rejected mismatched checksum. For an actual preview pass `catalog.json row.json package.zip` and redirect the resulting JSON to a new file. `row.json` holds `name`, `runtime`, `description`, `download`, and its trusted `sha256`.
