# Builder for 398 RCTI and RCI and 399 Customer and Supplier Netting v1.1

The scripts that moved the published v1.0 of both guides onto master template release 2.4 (21 December 2026). Adapted from the [360 builder](../../../procurement/360-purchase-order-amendments-and-maintenance/build/README.md). Kept so v1.1 can be rebuilt or audited before it goes out; once a version is sent or edited in Word, later versions are edited in the Word file, not rebuilt.

| File | Role |
|---|---|
| `pgparts.py` | Template parts copied from master template 2.4 (from the 360 builder). |
| `content_398.py` | 398's content and its review comments (G398 items). 399's is in [`../../399-customer-and-supplier-netting/build/content_399.py`](../../399-customer-and-supplier-netting/build/content_399.py). |
| `build.py` | Takes the template's front matter, Additional Resources and footers, replaces Part 1 to Part 3, and adds the version history rows, comments, numbering and Contents entries: `python3 build.py 398 "<out>.docx"` or `python3 build.py 399 "<out>.docx"` |
| `to_md.py` | Builds the Markdown preview from the Word file: `python3 to_md.py "<guide>.docx" "<preview>.md" <header.md>` |

After a build, run `tools/pg_links.py "<guide>.docx" --fix`, `tools/question_pages.py "<guide>.docx" --contents --write-contents`, then `tools/pg_check.py "<guide>.docx" --level draft`.
