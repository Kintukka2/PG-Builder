# Validation Register: Q3603 Close Out Remaining Value on an RLPO

| Field | Value |
|---|---|
| QRG (editable source) | [`CLAUDE-Q3603-Close Out Remaining Value on an RLPO QRG v0.1.docx`](CLAUDE-Q3603-Close%20Out%20Remaining%20Value%20on%20an%20RLPO%20QRG%20v0.1.docx) |
| Markdown preview | [`QRG-Q3603-Close Out Remaining Value on an RLPO-DRAFT.md`](QRG-Q3603-Close%20Out%20Remaining%20Value%20on%20an%20RLPO-DRAFT.md) |
| Ticket | ADO [17927](https://dev.azure.com/wtg-finance/Atlas%20D365/_workitems/edit/17927) (QRG Creation - Q3603), linked 2026-12-16. Drafting started before the ticket at the PG Admin's decision (7.1). |
| Status | **Working draft v0.1** (14 December 2026). Approved-source path (PG-Rules 11.6): the SOP is approved by the Procurement BPO and in use in Procurement, so there are no SME rounds; next is the PG owner's `/final-check`. |
| People | PG owner Daniel Moreira; BPO Wayne Louys; approver Wayne Louys; SME Nicholas Barnes |
| Code | Q3603 (Assigned 2026-12-14, 360–369 Purchase Orders; D-129) |
| Template | QRG master template release 1.1, portrait |
| Items | 1 open, non-blocking (Q3603-02). Q3603-01 closed 2026-12-16. No review comments, no notes to the author. |
| Last updated | 2026-12-16 |

This file is the QRG's question log (PG-Rules 6.1). Item IDs are stable and never reused. Each open item that still needs an answer has one Word review comment at the place it matters most, starting with its ID (6.3); non-blocking items have none.

---

## 1. Sources

| Source | What the QRG takes from it |
|---|---|
| [`sources/Closing out remaining value on an RLPO - SOP.docx`](sources/Closing%20out%20remaining%20value%20on%20an%20RLPO%20-%20SOP.docx), *Closing out remaining value on an RLPO* SOP, V0.1, 1 December 2026; approved by Wayne Louys (Procurement BPO) and in use in Procurement | Everything: who it applies to, when to use it, what you need (written confirmation, no pending invoices), the eight process steps, the exceptions and notes (only close out value that will not be invoiced, partial close-out, Finalise, undoing a mistaken cancel, Remove, blocked changes and the P2P Shared Services contact), the worked example and five of its seven screenshots. |
| [360 Purchase Order Amendments and Maintenance](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/360-Purchase%20Order%20Amendments%20and%20Maintenance%20PG.pdf) (v0.1 draft in [`../360-purchase-order-amendments-and-maintenance/`](../360-purchase-order-amendments-and-maintenance/)) | Related guide, linked under Links. Its topic 3, *Close Out Remaining Value on a Reverse-Logic Purchase Order*, is drawn from the same SOP and is this task's home guide (2.1); labels checked against it (Q3603-02). |
| [361 RLPO (Reverse-Logic POs)](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/361-RLPO%20(Reverse-Logic%20POs)%20PG.pdf) (v1.0) | Related guide, linked under Links: how an RLPO is raised and receipted. It does not cover closing out remaining value, so there is no overlap. |

## 2. Drafting decisions

Editorial and drafting choices made while writing, so they are not asked (8.2).

| # | Decision | Reason |
|---|---|---|
| 1 | Family **360–369 Purchase Orders**, code Q3603: the outcome is a PO that no longer shows commitment that will not be spent. | 11.5, D-129. |
| 2 | **Who** names Procurement Operations (Key roles: checks the request and cancels the remaining quantity) and P2P Shared Services (Applies to). The SOP's *D365 super users* is left out. | 4.2: a guide names teams, not security roles or user groups. |
| 3 | The SOP's *What You'll Need* confirmation becomes step 1 of section 01; steps 1 to 3 become section 01, steps 4 to 7 section 02, step 8 section 03. Finding the PO uses the navigation pattern (*Check* the **Entity**, *Click* **Modules** › …). | 3.1, 11.3, 11.4: one action per step, numbered sections. |
| 4 | Cancel quantity, partial close-out (type the quantity and **OK**) and the wrong line (**Cancel**) are one If… \| Then… table in section 02 step 4; undoing a mistaken cancel is an If… \| Then… table under the check in step 6. | 3.6: Cases. |
| 5 | Sidebar Watch out: only close out value that will not be invoiced, and never use **Finalise** unless P2P Shared Services asks. **Finalise** also has a Watch out box under the Update line step on page 2, so the reader does not have to go back to page 1 (11.3). **Remove** is a Note under step 6. | 11.3, 11.4. **Finalise** is the screen label (UK spelling), so it stays as the screen shows it (2.2). |
| 6 | Need help: the SOP's blocked-change note, with the P2P Shared Services mailbox and *Raise a D365 support ticket* in place of the *D365 Issue Form*. | 4.2, 11.3. |
| 7 | The SOP's worked example stays as an Example box (PO 115A-PO-000388, entity 115A, December 2026 and January 2027 rent lines); the vendor name is left out of the text and the screenshots are cropped to the controls. | 11.4; nothing in it names a person (4.1). |
| 8 | Screenshots: figures 1, 4, 5, 6 and 7 of the SOP, cropped. Figure 1 is cut below the saved view's title, which carries a person's name; figure 7 keeps only the Line number, Product name, Quantity and Deliver remainder columns. Figures 2 and 3 (the filtered list and the whole PO) are left out: they show the view name and add nothing the steps need. | 3.7, 4.1, 11.4. |
| 9 | Left out: Records / Outputs (its content is in the Description and the Final check, with *keep the confirmation* as a Final check row), the SOP's change version table and the note that the screenshots were taken in 115A Production. | A QRG keeps what the reader acts on (11.1). |
| 10 | Request change: the SOP does not say who may use it. 360 topic 1.1 notes that only the original requester has **Request change** on the PO page for an amendment; topic 3 (this task) does not, and the BPO-approved SOP has Procurement Operations do it. The QRG follows the SOP. | 1.2: the SOP is the approved source for this task. |

---

## 3. Items (`Q3603`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Route** says how the item is closed.

| ID | Item to confirm | Location | Priority | Route | Status |
|---|---|---|---|---|---|
| Q3603-01 | The ADO ticket for this QRG. The PG Admin waived 7.1 for this batch on 2026-12-14. | Card | N | PG owner (7.1) | Closed 2026-12-16: ADO 17927 linked. |
| Q3603-02 | The same task is topic 3 of **360 Purchase Order Amendments and Maintenance** (v0.1 draft, from the same SOP), its home guide (2.1). 360 has two open SME questions on it: G360-05 (Q02, whether the steps apply to any PO or only an RLPO) and G360-06 (Q03, whether the resubmission goes to approval or is approved automatically). When they are answered, check the QRG still says the same: its title and Description (RLPO), and section 03. | Title; section 03 | N | PG owner, when 360 round 1 is applied | Open |

---

## 4. Question rounds

None: approved source (11.6). The SOP is approved by the Procurement BPO and in use in Procurement, so the QRG follows the approved-source path.

---

## 5. Versions of the QRG

Release 1.x of the QRG template has no version history table, so versions are recorded here and on the card (11.5).

| Version | Date | What changed |
|---|---|---|
| 0.1 | 2026-12-14 | First draft, from the BPO-approved *Closing out remaining value on an RLPO* SOP (V0.1). Three pages. |
