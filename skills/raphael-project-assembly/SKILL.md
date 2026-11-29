---
name: raphael-project-assembly
description: Assemble a small analysis starter from pinned templates and verify the generated workspace in an isolated folder.
---

Review the included templates and their SHA-256 manifest. Assemble only into a new directory. Record the manifest fingerprint next to the output and run the generated project's test before reuse. A failed validation should stop before output. On a partial local write, inspect the new directory before retrying to another target.

Run `python scripts/assemble.py ./new-analysis` and then `python -m unittest discover -s tests` inside the generated directory.
