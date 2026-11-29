---
name: api-cost-tracking
description: Calculate stage-level model costs using explicitly dated user-supplied token rates and measured usage. Use to reconcile provider totals and to report unpriced rows.
---

# Model cost tracking

Store each request's provider, exact billable model ID, stage, and input/output usage. Specify rates per million tokens as decimal strings with a source date and currency. Apply the rate active for the billing event. Distinguish observed and estimated usage. Cached input, reasoning tokens, batch discounts and ancillary charges need separate rates if they have separate billing treatment.

Run `python scripts/calculate.py references/rates.json references/usage.json` from this folder. The [example rate table](references/rates.json) and [usage rows](references/usage.json) are synthetic. The tool sums unrounded decimal costs by provider and stage in a declared currency and reports unpriced rows separately. An unpriced row exits 1. Supply independently verified rates for real estimates and reconcile against provider usage reports.
