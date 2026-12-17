# Validation Register: Q3602 Amend the Currency on a PO

| Field | Value |
|---|---|
| QRG (editable source) | [`CLAUDE-Q3602-Amend the Currency on a PO QRG v0.1.docx`](CLAUDE-Q3602-Amend%20the%20Currency%20on%20a%20PO%20QRG%20v0.1.docx) |
| Markdown preview | [`QRG-Q3602-Amend the Currency on a PO-DRAFT.md`](QRG-Q3602-Amend%20the%20Currency%20on%20a%20PO-DRAFT.md) |
| Ticket | ADO [17926](https://dev.azure.com/wtg-finance/Atlas%20D365/_workitems/edit/17926) (QRG Creation - Q3602), linked 2026-12-16. Drafting started before the ticket at the PG Admin's decision (7.1). |
| Status | **Working draft v0.1** (14 December 2026). Approved-source path (PG-Rules 11.6): the SOP is approved by the Procurement BPO and in use in Procurement, so there are no SME rounds; next is the PG owner's `/final-check`. |
| People | PG owner Daniel Moreira; BPO Wayne Louys; approver Wayne Louys; SME Nicholas Barnes |
| Code | Q3602 (Assigned 2026-12-14, 360–369 Purchase Orders; D-129) |
| Template | QRG master template release 1.1, portrait |
| Items | 2 open, both non-blocking (Q3602-01, Q3602-02). No review comments, no notes to the author. |
| Last updated | 2026-12-16 |

This file is the QRG's question log (PG-Rules 6.1). Item IDs are stable and never reused. Each open item that still needs an answer has one Word review comment at the place it matters most, starting with its ID (6.3); non-blocking items have none.

---

## 1. Sources

| Source | What the QRG takes from it |
|---|---|
| [`sources/Amending the Currency on a PO SOP.docx`](sources/Amending%20the%20Currency%20on%20a%20PO%20SOP.docx), *Amending the Currency on a Purchase Order* SOP, V0.1, approved by Wayne Louys (Procurement BPO) and in use in Procurement | Everything about the task: purpose, who it applies to (Shared Services team), when to use it (the USD/AUD example), what you need (the supplier quote or invoice), the eight process steps (open the PO, Purchase order tab, Request change, Edit, Header view › Setup FastTab › Currency, OK on the recalculation message, re-enter each line's Unit price and charges, check the totals, save, Workflow › Submit), and Exceptions or Notes: the conversion is automatic, so every line is corrected; the change takes effect only once approved; no invoice posted against the PO before the change. Records / Outputs becomes the Final check. No screenshots (the only image is the logo). |
| 340 Procurement (Purchase Requisitions) v2.4, published, 5.1 *Request PO Amendment*, as carried into [360 Purchase Order Amendments and Maintenance](../360-purchase-order-amendments-and-maintenance/) v0.1, 1.1 and 1.2, steps 1 to 4 and 9 to 13 | The navigation path to the PO (*Check* the **Entity**; **Modules** › **Procurement and sourcing** › **Purchase orders** › **All purchase orders**), and the **Comment** entered before **Submit** in the workflow. |
| [`../q3603-close-out-remaining-value-on-an-rlpo/sources/`](../q3603-close-out-remaining-value-on-an-rlpo/sources/) *Closing out remaining value on an RLPO* SOP, V0.1, approved by the Procurement BPO, steps 2, 3 and 8 | The same path to All purchase orders, **Request change** on the **Purchase order** tab of the action pane, and the comment on **Workflow** › **Submit**: confirms the labels above. |
| [360 Purchase Order Amendments and Maintenance](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/360-Purchase%20Order%20Amendments%20and%20Maintenance%20PG.pdf) | Related guide, linked under Links. **It covers the same task** in 1.2 *Change the Currency on a Purchase Order* (from this SOP), so 360 is the task's home guide (2.1); this QRG is its short form (11.1). 360 is a working draft v0.1 (round 1 sent 14 December 2026, not yet signed off); the link is the Training Hub placeholder, which stays the same when it is published (D-133). |

## 2. Drafting decisions

Editorial and drafting choices made while writing, so they are not asked (8.2).

| # | Decision | Reason |
|---|---|---|
| 1 | Family **360–369 Purchase Orders**, code Q3602: the outcome is a PO in the correct currency. | 11.5, D-129. |
| 2 | The SOP's eight steps become sections 01 (open and request a change, steps 1 to 4), 02 (change the currency, steps 5 and 6), 03 (correct the prices, step 7 and the save in step 8) and 04 (resubmit, step 8). Step 5 is split into Header view, Setup FastTab and Currency; step 7 into return to the lines, Unit price, charges and the totals check; step 8 into **Save**, **Workflow** › **Submit**, the **Comment** and **Submit**, as 340 v2.4 5.1 (via 360 1.1) gives them. | 3.1, 11.4: one action per step. |
| 3 | The check that no invoice has been posted against the PO is section 01, step 3, before **Request change**, as the SOP's Exceptions or Notes says (*Before requesting a change*), with its *may need to be reversed first* in a NOTE. | The SOP's own wording; nothing added (1.1). Q3602-01 tracks 360's question on it. |
| 4 | Watch out (sidebar) and a WATCH OUT box under the **OK** step: D365 converts every existing price at the exchange rate, so every line's Unit price and charges are re-entered from the supplier document. A NOTE under the Unit price step: correct every line, not just the one in focus. | The SOP's Important note (step 6) and Exceptions or Notes: the task's real trap (11.3, 11.4). |
| 5 | Navigation: *Check* the **Entity**, then **Modules** › **Procurement and sourcing** › **Purchase orders** › **All purchase orders**, from 340 v2.4 5.1 (360 1.2 steps 1 to 4) and the approved RLPO SOP. The SOP says only *open the purchase order*. | 3.1; evidence in section 1. |
| 6 | **Who** reads *Shared Services team members who maintain purchase orders in D365*, from the SOP's Applies to and Key Roles. *Permission to request changes to a PO* (What You'll Need) is not named as a role. | 4.2. Whether anyone else may request the change is Q3602-02. |
| 7 | Need help has only *Raise a D365 support ticket*: the SOP names no contact for this task, and its readers are the Shared Services team. | 11.3; 1.1. |
| 8 | The supplier quote or invoice (What You'll Need) is in the Description. Records / Outputs becomes the Final check; the change version table is left out. | A QRG keeps what the reader acts on (11.1). |
| 9 | Section 02 step 1 reads *Open the PO header (Header view)* and step 2 *Open the Setup FastTab*, the SOP's words; *Return to the PO lines* has no bold label, because the SOP gives none. | 1.1, 1.3. |

---

## 3. Items (`Q3602`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Route** says how the item is closed.

| ID | Item to confirm | Location | Priority | Route | Status |
|---|---|---|---|---|---|
| Q3602-01 | **Currency change and posted invoices.** The published 340 v2.4 and 350 say GST/VAT and FX rate changes can only be made when the vendor invoice is created; the SOP changes the PO currency through **Request change**. The SOP also says a posted invoice *may need to be reversed first*, without saying when. Both are asked in 360 round 1 as **Q06** (G360-02). The SOP is newer, approved by the BPO and covers this case (1.2), so the QRG follows it. | Section 01 > step 3 (NOTE); section 02 | N | 360 round 1, Q06: once answered, check the QRG agrees, and make the NOTE say when the invoice is reversed and by whom. | Open |
| Q3602-02 | **Who can request a change on a PO.** The QRG follows the SOP: the Shared Services team. The published 340 v2.4 5.1 (carried into 360 1.1 step 6) says only the original requester has access to **Request change**. Asked in 360 round 1 as **Q05** (G360-01). | Sidebar > Who; section 01 > step 4 | N | 360 round 1, Q05: once answered, check that **Who** agrees. | Open |

---

## 4. Question rounds

None: approved source (11.6). The SOP is the BPO's own and in use; both items are answered through 360's round 1.

---

## 5. Versions of the QRG

Release 1.x of the QRG template has no version history table, so versions are recorded here and on the card (11.5).

| Version | Date | What changed |
|---|---|---|
| 0.1 | 2026-12-14 | First draft, from the BPO-approved *Amending the Currency on a PO* SOP (V0.1). Two pages, no screenshots. |
