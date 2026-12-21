# Validation Register: 398 RCTI and RCI

| Field | Value |
|---|---|
| Guide (editable source) | [`CLAUDE-398-RCTI and RCI PG v1.1.docx`](CLAUDE-398-RCTI%20and%20RCI%20PG%20v1.1.docx) |
| Markdown preview | [`PG-398-RCTI and RCI-DRAFT.md`](PG-398-RCTI%20and%20RCI-DRAFT.md) |
| Ticket | ADO 15690 (Done, the v1.0 build); none yet for v1.1 |
| Status | **Working draft v1.1** (21 December 2026): the published v1.0 (`398-RCTI and RCI PG.pdf`, published as 298) moved onto master template 2.4. Not sent for review. v1.0 stays published until v1.1 is signed off (PG-Rules 2.1). |
| People | PG owner Daniel Moreira; BPO Christopher Clarke (O2C), Ghada Boulos (P2P); approver Robie Cochon (board card); SME Robie Cochon |
| Code | 398 (former 298) |
| Items | 2 open (`G398-01`, `G398-02`), both non-blocking, each with a review comment. |
| Last updated | 2026-12-21 |

This file is the guide's question log (PG-Rules 6.1). Item IDs are stable and never reused, also after a merge. Each open item that still needs an answer has one Word review comment at the place it matters most, starting with its ID, or with its question number once asked (6.3, 8.6).

---

## 1. Sources

| Source | What the guide takes from it |
|---|---|
| `298-RCTI_and_RCI_PG_v1.0.docx`, the published v1.0 (July 2026, Robie Cochon; Daniel Moreira), supplied by the PG Admin on 21 December 2026 | All process content. |
| Master template release 2.4 and PG Rules v1.14 | Layout, styles and the rules applied in section 2. |
| Board card `g-398` (Robie Cochon's note of 28 September 2026) | Two VIJR templates in the library (G398-01). |

## 2. Drafting decisions

Editorial and drafting choices made while writing, so they are not asked (8.2).

| # | Decision | Reason |
|---|---|---|
| D1 | Rebuilt on master template release 2.4 with the 398/399 builder ([`build/`](build/)): cover, Contents, version history, About this guide, Additional Resources and footers are the template's; Part 1 to Part 3 carry v1.0's content in the template's styles. | PG Admin request (21 December 2026), PG-Rules 2.2 |
| D2 | Code **398** in place of 298 (the register's successor code since 21 October 2026, and the Training Hub file name). Files named to PG-Rules 5.3 with the `CLAUDE-` prefix. | Numbering register, PG-Rules 5.2, 5.3 |
| D3 | Version **1.1**: a new working version of the published v1.0. Version history row *1.1 \| December 2026 \| Robie Cochon; Daniel Moreira \| Christopher Clarke (O2C); Ghada Boulos (P2P) \| Master template 2.4 (draft)*. The PG Admin may set another number when it goes out. | PG-Rules 5.5 |
| D4 | Navigation in the template's pattern: *Check* the **Entity**, *Click* **Modules**, then one *Navigate* step with the path in Bullet-nav, in place of one *Click* row per menu level. | PG-Rules 3.1, template 2.4 |
| D5 | Subtopics follow the template: their v1.0 Description becomes the Topic Overview row (with an **Output:** line); their Responsibility goes into PROCESS START; guidance from their Initiation becomes a paragraph before the procedure or a pre-requisite. Topic 1 gets a Description, Responsibility and Initiation from Part 1 and the subtopics. | PG-Rules 3.9, template 2.3 |
| D6 | Responsibility and Initiation as Bullet 1.2; each procedure has the *Complete these steps to …* lead-in; Part 3 keeps v1.0's sentence under an Overview heading. | Template 2.4 |
| D7 | The support route reads *Raise a D365 support ticket* to the BAU Support team, in the body and Additional Resources (v1.0: *User Support*, *D365 issue form*). | PG-Rules 4.2, D-130 |
| D8 | 1.1 *Prepare and Hand Off the VIJR Workbook* is a procedure: the Off-system box (PG Off-System Box), PROCESS START, five numbered steps from v1.0's Summary rows (open the template, populate, review, save, email), and STEP COMPLETE with *Continue to* 1.2. The template is linked in the step that opens it; the separate callout box is gone. | PG-Rules 3.8, D-126 |
| D9 | The four *Locate* steps (1.2, 1.3, 1.4, 1.5) are folded into the description of the step that opens the journal. | PG-Rules 3.1 |
| D10 | 1.3: v1.0's two *Click Approval* branches become one step with a Cases table (passes the checks / needs amendment / should not proceed), each with up to four actions. | PG-Rules 3.6 |
| D11 | 1.5 starts with *Check* the **Entity**, as 1.3, 1.4 and topic 2 do (the navigation pattern); 1.2 keeps v1.0's note that the upload works from any entity on that step. The email to the AR approver (1.2, last step) is a light-gray off-system row. | PG-Rules 3.1, 3.8 |
| D12 | Key concepts, Vendor master prerequisites: the BPOs' names are replaced by their roles. *Vendor Onboarding* and *Customer/Supplier Netting* are linked as **300 Vendor Onboarding and Maintenance** and **399 Customer and Supplier Netting**, as are the netting references in Part 1, 1.4 and the DSA row. | PG-Rules 4.1, 3.5 |
| D13 | The GST-treatment warning in 1.5 and the accounting-period rule in topic 2 are PG Important Boxes; the review checklist in 1.1 is bullets. | PG-Rules 3.2, 3.6 |
| D14 | Screenshots: v1.0 has none (deferred at publication, board card). None added. | PG-Rules 3.7 |

---

## 3. Items (`G398`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Route** says how the item is closed: a question to the SME (with its round and number), a source, a screen check, or a decision.

| ID | Item to confirm | Location | Priority | Route | Status |
|---|---|---|---|---|---|
| G398-01 | Two VIJR templates are in the D365 Templates library (Robie Cochon, 28 September 2026). The guide links `D365 AMCS VIJR Journal RCTI RCI v2.xlsx`: confirm it is current and whether the other is retired. | Topic 1 > 1.1 > step 1 (also Part 1 > Key concepts > VIJR workbook) | N | PG owner / SME | Open |
| G398-02 | Who reverses a posted VIJR journal: v1.0 says any user with access to the journal (Responsibility, Process table) and the Accounts Payable team (PROCESS START). Kept as v1.0 has it. | Topic 2 > Responsibility | N | SME | Open |

---

## 4. Question rounds

None. Both items can go to the SME in a round if the PG owner wants them answered before v1.1 goes out.

---

## 5. Versions of the guide

| Version | Date | What changed |
|---|---|---|
| 1.0 | July 2026 | First version, published on the Training Hub as 298 (renamed 398 on 21 October 2026). |
| 1.1 | 2026-12-21 | Moved onto master template 2.4 (section 2); code 398. |
