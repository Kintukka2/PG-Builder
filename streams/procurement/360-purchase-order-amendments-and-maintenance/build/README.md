# Builder for 360 Purchase Order Amendments and Maintenance v0.1

The scripts that built `CLAUDE-360-Purchase Order Amendments and Maintenance PG v0.1.docx` on master template release 2.4 (ADO 17891). Kept so v0.1 can be rebuilt or audited before it goes out; once a version is sent or edited in Word, later versions are edited in the Word file, not rebuilt.

| File | Role |
|---|---|
| `pgparts.py` | Template parts copied from master template 2.4, shared with the [340 builder](../../340-procurement-purchase-requisitions/build/README.md). |
| `content_360.py` | The guide's content and its review comments (G360 items, with their round 1 question numbers). |
| `build.py` | Takes the template's front matter, Additional Resources and footers, replaces Part 1 to Part 3, and adds the comments, numbering, Contents entries and the link to the approval thresholds list: `python3 build.py "<out>.docx"` |
| `to_md.py`, `md_head.md` | Builds the Markdown preview from the Word file. |

After a build, run `tools/pg_links.py "<guide>.docx" --fix`, `tools/question_pages.py "<guide>.docx" --contents --write-contents`, then `tools/pg_check.py "<guide>.docx" --level draft`.
