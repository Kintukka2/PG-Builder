# Project Context and Decisions: GL CW1 to D365 Migration Learning

| Field | Value |
|---|---|
| Topic | General ledger (GL) balance migration from CargoWise One (CW1) to D365, proposed for the Record-to-Report (R2R) stream (`CM-03`) |
| Guide | *D365 F&O: CW1 to D365 Migration Procedure Guide*, v0.1 working draft ([Word](o-0001-cw1-to-d365-migration/CLAUDE-O-0001-CW1%20to%20D365%20Migration%20PG%20v0.1.docx) · [Preview](o-0001-cw1-to-d365-migration/PG-CW1-to-D365-Migration-v0.1-DRAFT.md) · [Validation](o-0001-cw1-to-d365-migration/CW1-to-D365-Migration-v0.1-Validation.md)) |
| Last updated | 2026-11-19 |

This topic follows the repository conventions in the [README](../../README.md) and the PG master template and authoring guide in [`templates/`](../../templates/). Decision IDs continue the repository sequence, so they never clash with the AR Collections log ([AR decisions](../o2c/Decisions.md)).

---

## 1. Source documents

Held outside this repository and not modified.

| # | Source | Role |
|---|---|---|
| 1 | *CW1 to D365 Migration - Go-Live Manual*, version date October 2026, owner Maria Florencia Ruiz (Group Accounting Transformation Lead, WiseTech Global Finance). File `CW1_to_D365_Migration_-_Go-Live_Manual.docx`, supplied by the user on 2026-11-13. | The manual, in its own format (Steps 1 to 8 and a pre go-live checklist), with no version number and six open `[Confirm]` notes. Reference evidence for every v0.1 topic: no item closes on it alone. |

## 2. Guide structure (v0.1)

| # | Topic | Manual source | Pattern |
|---|---|---|---|
| 1 | Map the CW1 Ledger to TM1 | Step 1 | Off-system |
| 2 | Analyze the CW1 Closing Trial Balance | Step 2 | Off-system |
| 3 | Prepare the Breakdown Files | Step 3 | Off-system |
| 4 | Prepare the Opening Balance File: 4.1 Complete the TB OB Tab; 4.2 Add Breakdown Lines; 4.3 Complete the AMCS Upload Tab | Step 4 | Parent with subtopics (Excel rows shaded gray) |
| 5 | Reverse the Balances in CW1: 5.1 Flag the Ledgers; 5.2 Prepare the ADAW Clear-Out Journal; 5.3 Import the ADAW Journal into CW1; 5.4 Confirm the Migration-Month TB; 5.5 Disconnect the CW1 Feed to TM1 | Step 5 | Parent with subtopics (CW1, TM1 and Excel rows shaded gray) |
| 6 | Upload the SPE Balances at Historical Rates: 6.1 Change the Maximum Penny-Rounding Difference; 6.2 Redirect the Penny Difference Posting Account; 6.3 Revert the Original Configuration | Step 6 | Parent with subtopics (D365) |
| 7 | Book the Post-Upload Adjustment Journals | Step 7 | Standalone |
| 8 | Check the D365 Trial Balance After Go-Live: 8.1 to 8.6 | Step 8 (numbered 7.1 to 7.8 in the manual) | Parent with subtopics |
| 9 | Complete the Pre Go-Live Checklist | Pre go-live checklist | Off-system |
| Part 3 | Trial Balance; Chart of Accounts; Ledger Account Structures | Reports named in Steps 4 and 8 | Navigation to be confirmed |

## 3. Decisions log

> The status of every decision ID (rule, record, superseded or retired) and where it went is in the [decision log](../../standards/decisions/README.md) (D-109).

| ID | Date | Decision | Basis | Status |
|---|---|---|---|---|
| D-058 | 2026-11-13 | **The CW1 to D365 Migration - Go-Live Manual is converted to the PG master template as a v0.1 working draft**, at the user's request ("convert this into the D365 PG format"). It sits in a new topic folder, `gl-cw1-migration-learning/`, because the balance migration is general ledger work, proposed for the R2R stream (`CM-03`), not AR Collections or AP. The conversion keeps the manual's content and changes its form: Steps 1 to 8 and the checklist become topics 1 to 9; the column guides, field tables and check tables become one action per row with the rule beside its field; Excel, TM1 and CW1 rows are shaded gray as off-system actions; D365 steps use the standard navigation pattern; the manual's section references become links; its six `[Confirm]` notes become items; staff names and customer codes are masked in two screenshots. **Version 0.1**, not 1.0, because the manual is unversioned and unfinished. The file name uses `TBC` until the register owner allocates a code from the R2R numbering standard (`CM-01`) and `CLAUDE-` until publication (D-056). 37 items (`CM-01` to `CM-37`, 26 blocking) are in the [validation register](o-0001-cw1-to-d365-migration/CW1-to-D365-Migration-v0.1-Validation.md), each also a Word review comment (96 comments). The largest gaps: the manual does not describe the OB upload to D365 (`CM-23`), the subledger uploads (`CM-24`), the SPE journal (`CM-29`) or the D365 steps for the adjustment journals (`CM-32`), and it has one direct conflict, the CC 50005 offset of CW1 department 870 against the Department 001 rule (`CM-18`). | User request; T1; T2; D-056 | Adopted |
| D-059 | 2026-11-13 | **Key concepts use the form their content needs** (repository rule, recorded in the [AR decisions log](../o2c/Decisions.md) and [CLAUDE.md](../../CLAUDE.md)). In this guide: **Opening Balance Workbook** becomes a three-column table (Tab, Name, Purpose); **Opening Balance Checks** a three-column table (Check, Where, Passes when); **Department 001 in CW1** paragraphs and a bulleted list; **SPE Balances and Temporary D365 Settings** paragraphs and a three-column table (Setting, Normal value, For the SPE journal). The reconciled-breakdowns row of **Account Groups** becomes a paragraph after the table. No content or item changes. | User question about two-column key concepts | Adopted |
| D-060 | 2026-11-13 | **Notes to the author are marked with `ACTION: REVIEW REQUIREMENT`** (repository rule, recorded in the [AR decisions log](../o2c/Decisions.md) and [CLAUDE.md](../../CLAUDE.md)). In this guide: yellow-box notes for the missing OB and subledger upload steps (Part 1), the unmarked roles for 6.1 to 6.3 (role matrix) and the report navigation (Part 3); highlighted phrases for the settings owner (Process table, topic 6, 6.1 to 6.3, checklist item 15), the OB upload in 4.3, the adjustment journal steps in topic 7 and each report's navigation. The roles note moves out of the standard Note box; the report navigation sentence moves out of the Part 3 Overview. No item changes. | User request | Adopted |
| D-061 | 2026-11-13 | **Bullet 1.2 for body bullets; topic numbers inside link text** (repository rule, recorded in the [AR decisions log](../o2c/Decisions.md) and [CLAUDE.md](../../CLAUDE.md)). In this guide: the Part Description stages, every Initiation and Responsibility list and the Department 001 bullets now use Bullet 1.2; the role matrix, Topic Overview tables, checklist and every numbered cross-reference read **1. Title** or **4.1 Title** as one link. No content or item changes. | User direction | Adopted |
| D-071 | 2026-11-17 | **This conversion is a test of the PG process on another kind of document, so it takes test number T-0001** (repository rule, recorded in the [AR decisions log](../o2c/Decisions.md) and the [numbering standards](../../standards/numbering/README.md)). The Word file is renamed `CLAUDE-T-0001-CW1 to D365 Migration PG v0.1.docx`, `CM-01` (guide code to be allocated) is closed and its Word comment removed (95 comments). A T-number is never published: if the guide goes live it gets a code in its real series, and `CM-03` (stream) and `CM-04` (whether a PG is the right home) decide that. The PDF beside the Word file is now out of date (D-064). | User direction ("CW1 to D365 Migration - this is a test for other docs") | Adopted; amended by D-076 (Other series, O-0001) |
| D-076 | 2026-11-17 | **The test series becomes the Other series, and this guide becomes O-0001** (repository rule, recorded in the [AR decisions log](../o2c/Decisions.md) and the [numbering standards](../../standards/numbering/README.md)). The manual is not a procedure guide, so it stays outside the stream codes, in a series for other kinds of documents rather than a test series. The Word file is renamed `CLAUDE-O-0001-CW1 to D365 Migration PG v0.1.docx`; no content changes. Where it is published is decided for this document; if it becomes a procedure guide in a stream, it gets a code in that series (`CM-03`, `CM-04`). | User direction ("change TEST to OTHER, update the series rules and code to match") | Adopted |
| D-086 | 2026-11-18 | **Every topic starts on a new page** (repository rule, recorded in the [AR decisions log](../o2c/Decisions.md) and [CLAUDE.md](../../CLAUDE.md)). Topics 2 to 9 now have *Page break before*; Part 2 and Part 3 already started on a new page, and topic 1 stays with the Part 2 heading. The Contents page numbers are refreshed. The PDF beside the Word file is out of date (D-064). | User request | Adopted |
| D-087 | 2026-11-18 | **Every subtopic starts on a new page too** (repository rule, recorded in the [AR decisions log](../o2c/Decisions.md) and [CLAUDE.md](../../CLAUDE.md)). Seventeen subtopics and procedures now have *Page break before*. The Contents page numbers are refreshed. | User request | Adopted |
| D-090 | 2026-11-19 | **Round 1 for the SME, under D-085, and comments under D-067.** Ten questions for Maria Florencia Ruiz, the manual's owner, cover 25 items: scope and ownership, timing, hand-offs, the journals booked outside the OB file, the uploads into D365, the temporary D365 settings, the clear-out journal values, CW1 exceptions, and files and links. Content carried over faithfully from her manual is not asked again. `CM-05`, `CM-08`, `CM-16` and `CM-20` are closed from the manual and the template; seven items go to the clean-session test, two to drafting, and `CM-04` (whether a procedure guide is the right home) to a project decision. The Word comments are cut from 95 to 32: one per open blocking item, plus each note to the author's own comment (D-060); asked items' comments start with the question number. The register's sections 1 to 6, which had been pasted twice, now appear once. | User ("can you add questions to ask the SME to the board for this?") | Adopted |

## 4. Next steps

1. **Stream and owner.** The guide is O-0001 in the Other series (D-071, D-076; `CM-01` closed). Confirm the stream (`CM-03`), the BPO (`CM-02`) and whether a PG is the right home for this cutover task (`CM-04`); if it becomes a procedure guide in a stream, the register owner allocates a code in that series.
2. **SME review.** Send the v0.1 draft to Maria Florencia Ruiz with the blocking items, starting with the gaps and conflicts that change the steps: the OB upload (`CM-23`), the subledger uploads (`CM-24`), the CC rule for P&L lines (`CM-18`), the journal structure for the highlighted items (`CM-14`), the dates (`CM-22`), the ADAW values (`CM-26`, `CM-27`), the SPE journal and the settings owner (`CM-29`, `CM-30`) and the adjustment journals (`CM-32`).
3. **Roles.** Confirm Ledger Owner (`CM-05`), the TM1 administrator for the mapping file (`CM-06`) and who runs the TM1 analysis (`CM-11`), then update the Stream table, Process table, role matrix and topics together.
4. **Tests.** Test the workbook check cells (`CM-19`), the CW1 ADAW path (`CM-28`), the D365 field label and screenshots (`CM-31`, `CM-37`), and the D365 report paths (`CM-33`, `CM-36`) in a clean session.
5. **Links.** Collect user-accessible links for the templates and workbooks (`CM-09`) and the Bug 11817 reference (`CM-10`).
