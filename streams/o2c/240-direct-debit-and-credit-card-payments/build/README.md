# Builder for 240 Direct Debit and Credit Card Payments v0.1

The scripts that rebuilt `CLAUDE-240-Direct Debit and Credit Card Payments PG v0.1.docx` on master template release 2.4 (ADO 16894, D-136), from the November training sessions and the SKSoft configuration document in [`../sources/`](../sources/). Kept so v0.1 can be rebuilt or audited before it goes out; once a version is sent or edited in Word, later versions are edited in the Word file, not rebuilt.

| File | Role |
|---|---|
| `pgparts.py` | Template parts copied from master template 2.4, shared with the [360 builder](../../../procurement/360-purchase-order-amendments-and-maintenance/build/README.md). |
| `content_240.py` | The guide's content, its review comments (G240 items) and the screenshots it uses (`SHOTS`, from [`../screenshots/`](../screenshots/README.md)). |
| `build.py` | Takes the template's front matter, Additional Resources and footers, replaces Part 1 to Part 3, and adds the comments, numbering, Contents entries and screenshots: `python3 build.py "<out>.docx"` |
| `to_md.py`, `md_head.md` | Builds the Markdown preview from the Word file. |

After a build, run `tools/pg_links.py "<guide>.docx" --fix`, `tools/question_pages.py "<guide>.docx" --contents --write-contents`, then `tools/pg_check.py "<guide>.docx" --level draft`.
