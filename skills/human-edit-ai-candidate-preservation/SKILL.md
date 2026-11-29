---
name: human-edit-ai-candidate-preservation
description: Keep human edits in the authoritative document, reject saves based on stale revisions, and preserve generated output in a separate candidate.
---

# Preserve a human edit while generation runs

Give editors the SHA-256 of the bytes they loaded. Require the read revision when saving a manual edit. Serialize the compare and replace under the same writer. A stale save returns a conflict with the current revision so the client can reload or merge. HTTP applications can use `If-Match` and `412 Precondition Failed` for this contract.

Store generated text as a candidate with its starting revision even if the document has changed. Show the candidate separately and let a reviewer explicitly apply it against the current revision. Retain the original authoritative text when a save or generation result is rejected.

Pass the integer ID returned by `retain_candidate` to `get_candidate` and `accept_candidate`. Both raise `IndexError` for an unissued ID. A rejected selection preserves the current document and revision.

Run `python -B scripts/document.py` in this folder. [The runnable example](scripts/document.py) checks a late generator result, a rejected stale save, and explicit acceptance. It uses one in-memory writer protected by a lock. A persistent implementation needs atomic file replacement or a database compare-and-set, plus durable candidate and revision storage.
