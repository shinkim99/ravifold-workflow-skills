---
name: codex-claudecode-bridge
description: Check that a handoff receipt refers to the same task, step, plan revision, and named executor as an explicitly approved dispatch.
---

Export the expected binding from an approved plan. Compare it with the recipient's independently produced receipt. A matching binding establishes provenance for the handoff. Confirm the recipient's actual starting action separately.

Run `python scripts/compare.py --demo` for a matching receipt and a stale plan. For actual use, pass one JSON file with `expected` and `observed` objects. No runtime invocation is needed.
