---
name: instruction-file-generation
description: Draft a project AGENTS.md or CLAUDE.md from an explicit workspace purpose, entry point, checks, and constraints.
---

Verify the commands from the real project before adding them. Capture the project purpose, ordinary entry point, and checks the next agent needs. Keep local requirements in the narrowest applicable file. Use the generator for a new file. Review existing instruction files and edit them in place when they already exist.

Run `python scripts/generate.py --kind AGENTS --purpose "Analyze samples" --entry "python app.py" --check "python -m unittest" --output AGENTS.md`. The generator writes only the named output and refuses replacement.

Add `--verify` to the same command to check an existing file against the generated UTF-8/LF bytes. It reports `matched` (exit 0), `different` or `missing` (exit 1). Invalid arguments and read errors exit 2. Verification leaves hand edits intact.
