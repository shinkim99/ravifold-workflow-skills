---
name: secrets-management
description: Check required dotenv key names and generate a blank example file from an explicit list. Use when setting up an environment template or diagnosing a UTF-8 BOM.
---

# Environment file checks

Record required key names as part of the application's configuration contract. Keep actual values in the application's existing credential source. Validate the local dotenv file without printing values or resolving variable interpolation. Generate the example from a separate, explicit list of names. Check that it contains empty placeholders.

From the skill directory, install `python-dotenv` in the current environment, then use [the checker](scripts/check_env.py):

```sh
python scripts/check_env.py check /path/to/local.env APP_API_KEY APP_REGION
python scripts/check_env.py example /path/to/.env.example APP_API_KEY APP_REGION
```

`check` exits 1 for a missing or empty required entry, 2 for an invalid or unreadable file, and 0 for a complete set of the specified names. The source file is opened read-only. `example` refuses to overwrite an existing destination. Verify behavior with disposable values you own.
