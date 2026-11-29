---
name: report-generation
description: Assemble edited analyses, review comments, and citations into a Markdown report, then verify the stored artifact against a receipt.
---

# Report generation

Start from the human-edited analysis. Preserve draft contributions and their citations in a separate section. Link the summary to the edited body. Preserve unresolved review comments and explicit references. Record the expected output SHA-256 and length from the producer before publishing any completion status. Reopen the stored artifact and compare. A matching artifact is evidence of storage. Delivery and acceptance use their own receipts.

Run from this folder:

```sh
python scripts/render_report.py references/report.json report.md > receipt.json
python scripts/check_report_readback.py report.md --receipt receipt.json
```

Keep the producer receipt from the original write. The checker reads its digest and byte count directly and reports `matched`, `different`, `missing`, or `unreadable`. A same-length edit still changes the digest. A trusted digest from another source can be supplied with `--sha256` and optional `--bytes`.

Use the SHA and byte count printed by the first command, or an independently issued receipt. The example writes Markdown in UTF-8 with LF line endings and refuses to overwrite an existing file. This package handles Markdown and checks the stored bytes of any format. Use a separately verified renderer if the workflow also needs PDF. [Example report input](references/report.json)
