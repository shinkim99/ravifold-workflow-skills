---
name: loop-rag-injection
description: Hash-check an explicitly selected local source and its approved byte range before recording retrieval evidence for a task.
---

Use the existing search service to find candidates. Record the reviewed relative path, SHA-256, exact byte range, and task ID. Pass only that selected range to the consumer and record its receipt. The example verifies bytes and emits a receipt fingerprint. Preserve a distinct application result and follow the project's existing save path.

Run `python scripts/receipt.py --demo`, or give a source root and a selection JSON object containing `task_id`, `path`, `sha256`, `start`, and `end` (exclusive).
