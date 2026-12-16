# Validation Register: Q3406 Stop D365 Emailing a PO to the Vendor

| Field | Value |
|---|---|
| QRG (editable source) | [`CLAUDE-Q3406-Stop D365 Emailing a PO to the Vendor QRG v0.1.docx`](CLAUDE-Q3406-Stop%20D365%20Emailing%20a%20PO%20to%20the%20Vendor%20QRG%20v0.1.docx) |
| Markdown preview | [`QRG-Q3406-Stop D365 Emailing a PO to the Vendor-DRAFT.md`](QRG-Q3406-Stop%20D365%20Emailing%20a%20PO%20to%20the%20Vendor-DRAFT.md) |
| Ticket | ADO [17924](https://dev.azure.com/wtg-finance/Atlas%20D365/_workitems/edit/17924) (QRG Creation - Q3406), linked 2026-12-16. Drafting started before the ticket at the PG Admin's decision (7.1). |
| Status | **Working draft v0.1** (14 December 2026). Approved-source path (PG-Rules 11.6): no SME rounds; next is the PG owner's `/final-check`. |
| People | PG owner Daniel Moreira; BPO Wayne Louys; approver Wayne Louys; SME Nicholas Barnes |
| Code | Q3406 (Assigned 2026-12-14, 340–349 Purchase Requisitions; D-129) |
| Template | QRG master template release 1.1, portrait |
| Items | 1 open, non-blocking (Q3406-02). Q3406-01 closed 2026-12-16. No review comments, no notes to the author. |
| Last updated | 2026-12-16 |

This file is the QRG's question log (PG-Rules 6.1). Item IDs are stable and never reused. Each open item that still needs an answer has one Word review comment at the place it matters most, starting with its ID (6.3); non-blocking items have none.

---

## 1. Sources

| Source | What the QRG takes from it |
|---|---|
| [`sources/Suppressing automatic PO email to a vendor - SOP.docx`](sources/Suppressing%20automatic%20PO%20email%20to%20a%20vendor%20-%20SOP.docx), *Suppressing the Automatic PO Email to a Vendor* SOP, V0.1, 9 November 2026; approved by the Procurement BPO (Wayne Louys) and in use in Procurement | Everything except the navigation path: who it applies to, when to use it, the seven process steps, the critical control (Site = RLPO on every line), the exceptions and notes, the Procurement Operations contact, the final validation checklist, and its screenshot, cropped. |
| [`../q3401-add-a-document-reference-to-a-purchase-order/sources/navigation-path-screenshot.png`](../q3401-add-a-document-reference-to-a-purchase-order/sources/navigation-path-screenshot.png), Q3401's screen evidence from the PG owner, confirmed 2026-12-14 | The navigation path in section 01, steps 1 and 2: *Check* the **Entity**, then **Modules** › **Procurement and sourcing** › **Purchase requisitions** › **Purchase requisitions prepared by me**, and open the purchase requisition (1.3, 3.1). The SOP says only *Open the relevant draft PR*. |
| [340 Procurement (Purchase Requisitions)](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/340-Procurement%20(Purchase%20Requisitions)%20PG.pdf) | Related guide, linked under Links. Its 2.4 *Create a Reverse-Logic Purchase Requisition for a Blanket Purchase Order*, step 14, sets Site = RLPO on every line, from the same SOP, and Key concepts (*Reverse-Logic Purchase Requisitions*, *P2P Correspondence*) say the PO email is not sent when every line has Site = RLPO. The task's home is 340; this QRG is the short version of that control for any PR (11.1). The two agree. |
| [361 RLPO (Reverse-Logic POs)](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/361-RLPO%20(Reverse-Logic%20POs)%20PG.pdf) | Related guide, linked under Links: reverse-logic POs. Its v1.0 does not describe Site = RLPO; it records the earlier workaround (removing the supplier's business email, pending a change request), which the SOP replaces (340 drafting decision 12). |

## 2. Drafting decisions

Editorial and drafting choices made while writing, so they are not asked (8.2).

| # | Decision | Reason |
|---|---|---|
| 1 | Family **340–349 Purchase Requisitions**, code Q3406: the control is set on the purchase requisition lines. Title *Stop D365 Emailing a PO to the Vendor*. | 11.5, D-129. |
| 2 | The SOP's steps 1–5 are section 01 (with the navigation pattern as steps 1 and 2, and *confirm the PO must not be emailed* as step 3); steps 6–7 are section 02. | 3.1, 11.4: one action per step. |
| 3 | The critical control is the Watch out; the line-level notes (one line does not set the others; added or copied lines) are a NOTE under step 7; *Only use this process where … intended and approved* is in the Description. | 11.3, 11.4. |
| 4 | Need help: the SOP's *contact Procurement Operations* for a PO already created or sent, and *Raise a D365 support ticket*. | 4.2, 11.3. |
| 5 | Screenshot: the SOP's figure 1, cropped to **Line details** (the Inventory dimensions tab and the Site field). The PR grid with the requester's name is cut out. | 3.7, 4.1, 11.4. |
| 6 | Left out: Records / Outputs, Key Roles, What You'll Need and the change version table. The final validation checklist is the Final check table. | A QRG keeps what the reader acts on (11.1). |
| 7 | **Who** reads *Anyone who creates or amends purchase requisitions, and Procurement Operations reviewers*, from the SOP's *Applies to*. | The SOP's own wording. |

---

## 3. Items (`Q3406`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Route** says how the item is closed.

| ID | Item to confirm | Location | Priority | Route | Status |
|---|---|---|---|---|---|
| Q3406-01 | The ADO ticket for this QRG. The PG Admin waived 7.1 for this batch on 2026-12-14. | Card | N | PG owner (7.1) | Closed 2026-12-16: ADO 17924 linked. |
| Q3406-02 | When Site = RLPO may be used besides a reverse-logic PO. The SOP allows *another approved scenario* without naming one or the approver; the same point is asked in 340's round 1 (G340-01, Q01). The QRG keeps the SOP's wording. | Sidebar > When; Description | N | Check against the answer to G340-01; update When if it names the cases | Open |

---

## 4. Question rounds

None: approved source (PG-Rules 11.6). The SOP is approved by the Procurement BPO and in use in Procurement, so the QRG skips the SME rounds.

---

## 5. Versions of the QRG

Release 1.x of the QRG template has no version history table, so versions are recorded here and on the card (11.5).

| Version | Date | Author/s | What changed |
|---|---|---|---|
| 0.1 | 2026-12-14 | Daniel Moreira | First draft, from the approved SOP (V0.1), with the navigation path from Q3401's screen evidence. Two pages. |
