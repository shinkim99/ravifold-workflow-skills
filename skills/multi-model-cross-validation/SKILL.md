---
name: multi-model-cross-validation
description: Track model claims and independent review outcomes with evidence before assigning confidence to a report.
---

# Cross-validation claim ledger

Enter explicit claims with their originating model and stage. Ask reviewers to test individual statements against evidence and record contradictory results. Agreement among models leaves factual verification to the underlying sources. Keep original citations, review arguments and source IDs next to your authoritative record. The included ledger preserves submitted records and exposes a Markdown summary.

Run `python scripts/demo.py` from this folder. The synthetic example exercises [the ledger](scripts/claim_ledger.py) for one explicit claim and prints a Markdown review. Provider requests and credentials belong in the caller's environment.
