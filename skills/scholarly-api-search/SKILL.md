---
name: scholarly-api-search
description: Search public scholarly indexes and compare replayed query results by DOI while retaining provider record IDs.
---

# Scholarly API search and replay

Record the research question before translating it into provider syntax. Save each exact query, its provider and request URL, and each result identifier. An HTTP failure means retrieval failed. Zero records in a valid response means an empty result. Keep results without a DOI in their original provider context. Use equality of normalized DOIs to compare replay and fallback outcomes.

From the skill folder, run the offline example or perform explicit public queries:

```sh
python scripts/check_search_replay.py references/replay.json
python scripts/search_public.py "thermal conductivity" "thermal conductivity" --limit 5 --output evidence.json
python scripts/check_search_replay.py evidence.json
```

The two query arguments are the requested query and an optional provider-specific fallback expression. The helper sends them to Crossref and Europe PMC respectively. It requests one page per provider and uses public endpoints. Review missing and additional DOI counts alongside provider scope. Avoid credentials and sensitive text in captured URLs or queries. [Offline replay fixture](references/replay.json)
