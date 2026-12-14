# Validation Register: Q3401 Add a Document Reference to a Purchase Order

| Field | Value |
|---|---|
| QRG (editable source) | [`CLAUDE-Q3401-Add a Document Reference to a Purchase Order QRG v0.1.docx`](CLAUDE-Q3401-Add%20a%20Document%20Reference%20to%20a%20Purchase%20Order%20QRG%20v0.1.docx) |
| Markdown preview | [`QRG-Q3401-Add a Document Reference to a Purchase Order-DRAFT.md`](QRG-Q3401-Add%20a%20Document%20Reference%20to%20a%20Purchase%20Order-DRAFT.md) |
| Ticket | ADO [17888](https://dev.azure.com/wtg-finance/Atlas%20D365/_workitems/edit/17888) |
| Status | **Working draft v0.1** (13 December 2026). Approved-source path (PG-Rules 11.6): no SME rounds; next is the PG owner's `/final-check`. |
| People | PG owner Daniel Moreira; BPO Wayne Louys; approver Wayne Louys; SME Nicholas Barnes |
| Code | Q3401 (Assigned 2026-12-14, 340–349 Purchase Requisitions; D-129) |
| Template | QRG master template release 1.1, portrait |
| Items | None open. Q3401-01 closed 2026-12-14. |
| Last updated | 2026-12-14 |

This file is the QRG's question log (PG-Rules 6.1). Item IDs are stable and never reused. Each open item that still needs an answer has one Word review comment at the place it matters most, starting with its ID (6.3).

---

## 1. Sources

| Source | What the QRG takes from it |
|---|---|
| [`sources/Adding_additional_information_to_a_PO_-_SOP.docx`](sources/Adding_additional_information_to_a_PO_-_SOP.docx), V0.1, written and approved by Wayne Louys (Procurement BPO) and in use in Procurement | Purpose, who it applies to, the seven process steps, the recommended format, the 250-character limit, the critical control (identical values on every line), the downstream result on the PO header and PO PDF, the exceptions and notes, and the final validation checklist. Its three screenshots, cropped. |
| [340 Procurement (Purchase Requisitions)](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/340-Procurement%20(Purchase%20Requisitions)%20PG.pdf) | Related guide, linked under Links. It does not cover Attention information, so the QRG duplicates no task (2.1). |
| [`sources/navigation-path-screenshot.png`](sources/navigation-path-screenshot.png), from the PG owner, 2026-12-14 | Screen evidence (1.3) for the navigation path in section 01, steps 1 and 2: Modules › Procurement and sourcing › Purchase requisitions › Purchase requisitions prepared by me. Closes Q3401-01. |

## 2. Drafting decisions

Editorial and drafting choices made while writing, so they are not asked (8.2).

| # | Decision | Reason |
|---|---|---|
| 1 | Title *Add a Document Reference to a Purchase Order*; the four document types are bold in the Description. | PG owner's choice (13 December 2026), from the UX copy review: a shorter title that fits two lines. |
| 2 | **Who** reads *Anyone who creates or changes requisition lines, and Procurement Operations reviewers*. The SOP's Key Roles name *D365 Super User*, which the QRG does not use. | The SOP's *Applies to* section says the same; *D365 Super User* may be a security role, which a guide never names (4.2). |
| 3 | The SOP's *contact Procurement Operations* for an issued PO stays, under Need help, with *Raise a D365 support ticket* for system problems. | 4.2 and 11.3: every QRG's Need help has the support ticket; the task contact comes from the SOP. |
| 4 | Screenshots cropped to the Address tab and Attention information (requisition line), the Address section (PO header), and the attention text (PO PDF). | The full screenshots show a requester's name and the supplier's tax ID and email addresses (4.1, 11.4). |
| 5 | Steps 2 to 7 follow the SOP's steps 2 to 7. Step 5 says *for each remaining line*; step 7 *Submit the requisition, or continue processing it as usual*. | The SOP's own wording, tightened in the UX copy review; nothing added. |
| 6 | Records/Outputs and the change version table are left out; the validation checklist is the Final check table; the notes are NOTE boxes under steps 4 and 5. | A QRG keeps what the reader acts on (11.1, 11.4). |
| 7 | US spelling (*capitalization*). | 2.2. |

---

## 3. Items (`Q3401`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Route** says how the item is closed: a question to the SME (with its round and number), a source, a screen check, or a decision.

| ID | Item to confirm | Location | Priority | Route | Status |
|---|---|---|---|---|---|
| Q3401-01 | Navigation path to the purchase requisition. The SOP says only *Open the relevant PR*. | Section 01 > steps 1 and 2 | B | PG owner, with a screenshot of the navigation menu (2026-12-14): *Check* the **Entity**, then **Modules** › **Procurement and sourcing** › **Purchase requisitions** › **Purchase requisitions prepared by me** (3.1). ACTION note and review comment removed; Where updated. | Closed 2026-12-14 |

---

## 4. Question rounds

None: the source is approved, so the QRG follows the approved-source path (PG-Rules 11.6).

---

## 5. Versions of the QRG

Release 1.x of the QRG template has no version history table, so versions are recorded here and on the card (11.5).

| Version | Date | Author/s | What changed |
|---|---|---|---|
| 0.1 | 2026-12-13 | Daniel Moreira | First draft, from the approved SOP. |
| 0.1 | 2026-12-14 | Daniel Moreira | Navigation path added to section 01 (Q3401-01 closed). Version kept: no review round has gone out (5.5). |
