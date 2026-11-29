---
name: keyword-grade-screening
description: Screen document records with local keyword and classification filters, then attach independently reviewed grade evidence without silently grading missing results.
---

# Keyword and grade screening

Declare the query objective, inclusion and exclusion terms, classification prefixes and review rubric before evaluating a set. Retain stable document IDs and each reason for passing or excluding a record. Define the precedence for conflicting conditions. The reference uses explicit exclusion first, then a matching class or included keyword.

Review only the first-stage pass set. Require an explicit grade and a short evidence statement from the reviewer. Keep review failures and absent replies pending. A caller can use a human reviewer or a model under its existing policy. The portable tool consumes supplied grade records and does not contact providers.

Run `python scripts/screen.py references/fixture.json` from the skill folder. Compare the output with the [fixture](references/fixture.json), which covers a local pass, a class pass awaiting review, and an explicit exclusion.
