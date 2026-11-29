---
name: conflict-preserving-local-mirror
description: Reconcile a canonical local file and its mirror using a recorded SHA-256 baseline. Preserve divergent edits and keep deletions local pending explicit review.
---

# Conflict-preserving local mirror

Start with explicit canonical and mirror locations and the SHA-256 from the last successful reconciliation. Use a separate resolved root for each side. Only reconcile the files in the application's allowed set. Provide a single writer that can serialize edits across the comparison and copy operations.

- When both files have the same bytes, record their digest as the new baseline.
- When only one file differs from the baseline, move those bytes to the other side. Preserve the prior canonical revision if your application receives an edit from the mirror.
- When two existing files differ with no baseline, or both differ from the baseline, preserve the mirror under `_conflicts` and keep each input file. Continue from the same baseline after review.
- When a side disappears after an established baseline, record the deletion and wait for explicit review. At first sync, one existing side can seed the absent side.

[Reference reconciler](scripts/reconcile.py) applies this policy to an explicitly provided two-file pair. From the skill folder, run `python -B scripts/reconcile.py --demo` to exercise divergence, a mirror edit, and a missing file. This example uses one process, ordinary local files, and an in-memory baseline. Integrations must provide a durable baseline and their own multi-writer coordination.
