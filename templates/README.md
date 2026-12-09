# Master template and authoring guide

Every guide starts as a Save As copy of the master template and is completed according to the authoring guide (rule 2.2 in [PG-Rules](../standards/rules/PG-Rules.md)). The template changes only as a numbered release the PG Admin approves, recorded below. Where the authoring guide and the rules differ, the rules govern.

| File | Role |
|---|---|
| [`PG_Word_Template-MASTER TEMPLATE.docx`](PG_Word_Template-MASTER%20TEMPLATE.docx) | The master template. Current release: **v2.1**. |
| [`PG_Template_Authoring_Guide_v2.docx`](PG_Template_Authoring_Guide_v2.docx) | The authoring guide. Current version: **2.1**, matching template release 2.1 and PG Rules v1.7. |
| [`Validation-Register-TEMPLATE.md`](Validation-Register-TEMPLATE.md) | The validation register a new guide starts with (PG-Rules 6.1). Filled in by [`tools/pg_new.py`](../tools/pg_new.py). |
| [`Preview-TEMPLATE.md`](Preview-TEMPLATE.md) | The Markdown preview a new guide starts with. Filled in by `tools/pg_new.py`. |

## Styles the rules name

| Use | Style |
|---|---|
| Body text | PG Body Text |
| Bulleted lists in body text and tables | Bullet 1.2 |
| Navigation paths | Bullet-nav |
| Numbered lists | Numbered list 1.1 |
| Nested tables | PG Nested Table (table style), with the paragraph styles nested-table-heading, nested-table-line and nested-table-bullet |
| Warnings | PG Important Box |
| Notes to the author | ACTION: REVIEW REQUIREMENT, and its Char style for a phrase |

## Releases

| Release | Date | Change |
|---|---|---|
| 1.0 | 2026-11-12 | The master template as supplied. |
| 2.0 | 2026-12-08 | PG Admin's update after the rules review (D-109, D-111). **Key concepts** shows every form a concept can take: an Overview, a two-column table for pairs, a multi-column table, a paragraph, a bulleted list and a numbered list. **Lists:** CW_Bullet 1 is no longer used; bullets use Bullet 1.2, navigation paths the new **Bullet-nav**, and numbered lists the new **Numbered list 1.1**. **Nested tables:** the new **PG Nested Table** table style (light #F2F2F2 header, italic DM Sans 10 pt) and the paragraph styles nested-table-heading, nested-table-line and nested-table-bullet; 2.1 step 2 shows a Field \| What to do table and 2.2 step 2 an Option \| Meaning table. **Responsibility** prompts read *[Role responsible for this task]*. **Part 3** report descriptions ask only what the report shows (rule 2.4). |
| 2.1 | 2026-12-09 | PG Admin's update (D-121): the standalone topic gains step 6, *Check* **[Result]**, with an example of the third kind of nested table, **If… \| Then…** (Cases, D-119, D-120), in the PG Nested Table style and the nested-table styles, and a note on when to use it. Nothing else changes. |

## Authoring guide versions

| Version | Date | Change |
|---|---|---|
| 1.0 | October 2026 | As supplied. |
| 2.0 | 2026-12-08 | Brought in line with template release 2.0 and PG Rules v1.1 (D-111): the style table (Bullet 1.2, Bullet-nav, Numbered list 1.1, PG Nested Table and the nested-table styles, PG Important Box, ACTION: REVIEW REQUIREMENT; CW_Bullet 1 retired); Key concepts in the form the content needs; a new section *Use a nested table for many fields or options*; no Locate steps and the navigation exceptions; Responsibility names a role, never a user group; Part 3 as a quick-access summary; the access and support route (BAU Support team through the D365 issue form); links to other PGs; screenshots by screen check or screen share; the validation register and question rounds with place references; version history (SME first, short description); the BPO as default approver and the stakeholder register; codes from the numbering register for every stream; a clean copy for approval; the final checklist. Pages renumbered (14 pages). |
| 2.1 | 2026-12-09 | Brought in line with template release 2.1 and PG Rules v1.7 (D-121): *Use a nested table for many fields, options or cases* shows all three kinds, with a Cases row (If… \| Then…, up to four short actions for each case); the rule against steps in a nested table and the pre-release checklist name three kinds. |
