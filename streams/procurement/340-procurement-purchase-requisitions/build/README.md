# Builder for 340 Procurement (Purchase Requisitions) v3.5

The scripts that built `CLAUDE-340-Procurement (Purchase Requisitions) PG v3.5.docx` on master template release 2.4, with 361 RLPO (Reverse-Logic POs) folded in (ADO 17890). Kept to audit how v3.5 was first built. **Do not rebuild v3.5 with it:** the PG Admin then edited v3.5 in Word (14 December 2026, register decision 18), so the Word file is the source from here on.

| File | Role |
|---|---|
| `pgparts.py` | Template parts, copied from the XML of master template 2.4: Part and topic headings with automatic numbers, bookmarks and Contents entries; PG Body Text, Bullet 1.2, Bullet-nav, Notes, Important and Off-system boxes; concept, Stream, Process, roles, Topic Overview, report and procedure tables; nested tables of the three kinds (Fields, Options, Cases); pictures; review comments. Every table cell ends with a paragraph (OOXML), also after a nested table. |
| `content_340.py` | The guide's content: Part 1, topics 1 to 7 and Part 3, the review comments (G340 items, with their round 1 question numbers) and the keywords. |
| `build.py` | Takes the template's cover, Contents, version history, About this guide, Additional Resources and footers; replaces Part 1 to Part 3; carries the published 340 screenshots, with their callouts, from the stored file (commit `7fa59df`), masks the requester's name in one of them, and adds the Site = RLPO crop (from the SOP in `../../361-rlpo-reverse-logic-pos/sources/`) and the Attention information crop (from Q3401): `python3 build.py "<out>.docx"` |
| `to_md.py`, `md_head.md` | Builds the Markdown preview from the Word file. |

After a build, run `tools/pg_links.py "<guide>.docx" --fix` (links to other guides, D-096) and `tools/question_pages.py "<guide>.docx" --contents --write-contents` (Contents page numbers), then `tools/pg_check.py "<guide>.docx" --level draft`.

After the PG Admin's Word edits, 5.1 and 5.2 (PO amendments) were removed from the Word file on 14 December 2026 and linked to 360 (D-133). `content_340.py` still holds them, as the record of what v3.5 was built from.
