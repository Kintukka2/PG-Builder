# Validation Register: Q3601 Amend Invoice Matching on a PO

| Field | Value |
|---|---|
| QRG (editable source) | [`CLAUDE-Q3601-Amend Invoice Matching on a PO QRG v0.1.docx`](CLAUDE-Q3601-Amend%20Invoice%20Matching%20on%20a%20PO%20QRG%20v0.1.docx) |
| Markdown preview | [`QRG-Q3601-Amend Invoice Matching on a PO-DRAFT.md`](QRG-Q3601-Amend%20Invoice%20Matching%20on%20a%20PO-DRAFT.md) |
| Ticket | ADO [17925](https://dev.azure.com/wtg-finance/Atlas%20D365/_workitems/edit/17925) (QRG Creation - Q3601), linked 2026-12-16. Drafting started before the ticket at the PG Admin's decision (7.1). |
| Status | **Working draft v0.1** (14 December 2026). Approved-source path (PG-Rules 11.6): the SOP is approved by the Procurement BPO and in use in Procurement, so there are no SME rounds; next is the PG owner's `/final-check`. |
| People | PG owner Daniel Moreira; BPO Wayne Louys; approver Wayne Louys; SME Nicholas Barnes |
| Code | Q3601 (Assigned 2026-12-14, 360–369 Purchase Orders; D-129) |
| Template | QRG master template release 1.1, portrait |
| Items | 3 open: 2 blocking (Q3601-01, Q3601-02), each with an ACTION note and a review comment; 1 non-blocking (Q3601-03). |
| Last updated | 2026-12-16 |

This file is the QRG's question log (PG-Rules 6.1). Item IDs are stable and never reused. Each open item that still needs an answer has one Word review comment at the place it matters most, starting with its ID (6.3); non-blocking items have none.

---

## 1. Sources

| Source | What the QRG takes from it |
|---|---|
| [`sources/Amending Invoice Matching on a PO SOP.docx`](sources/Amending%20Invoice%20Matching%20on%20a%20PO%20SOP.docx), *Amending Invoice Matching on a Purchase Order* SOP, V0.1, approved by Wayne Louys (Procurement BPO) and in use in Procurement | Everything about the task: who it applies to (Shared Services team), when to use it, the seven process steps (open the PO, Purchase order tab, Request change, Edit, select the line, Line details › Setup › Tax invoice matching, save, Workflow › Submit), the note that the change takes effect only once approved through workflow, and Records / Outputs (the Final check). Its Purpose is blank and its Exceptions sentence is cut short (Q3601-02). No screenshots (the only image is the logo). |
| 340 Procurement (Purchase Requisitions) v2.4, published, 5.1 *Request PO Amendment*, as carried into [360 Purchase Order Amendments and Maintenance](../360-purchase-order-amendments-and-maintenance/) v0.1, 1.1 and 1.3, steps 1 to 4 and 9 to 12 | The navigation path to the PO (*Check* the **Entity**; **Modules** › **Procurement and sourcing** › **Purchase orders** › **All purchase orders**), and the **Comment** entered before **Submit** in the workflow. |
| [`../q3603-close-out-remaining-value-on-an-rlpo/sources/`](../q3603-close-out-remaining-value-on-an-rlpo/sources/) *Closing out remaining value on an RLPO* SOP, V0.1, approved by the Procurement BPO, steps 2, 3 and 8 | The same path to All purchase orders, **Request change** on the **Purchase order** tab of the action pane, and the comment on **Workflow** › **Submit**: confirms the labels above. |
| [360 Purchase Order Amendments and Maintenance](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/360-Purchase%20Order%20Amendments%20and%20Maintenance%20PG.pdf) | Related guide, linked under Links. **It covers the same task** in 1.3 *Change Tax Invoice Matching on a Purchase Order Line* (from this SOP), so 360 is the task's home guide (2.1); this QRG is its short form (11.1). 360 is a working draft v0.1 (round 1 sent 14 December 2026, not yet signed off); the link is the Training Hub placeholder, which stays the same when it is published (D-133). |

Other guides were searched for the Tax invoice matching values (`grep -ri "invoice matching" streams/`): none gives them. 340's two-way and three-way matching rule (procurement categories) is a different setting and is not used.

## 2. Drafting decisions

Editorial and drafting choices made while writing, so they are not asked (8.2).

| # | Decision | Reason |
|---|---|---|
| 1 | Family **360–369 Purchase Orders**, code Q3601: the outcome is a corrected PO line. | 11.5, D-129. |
| 2 | The SOP's Purpose is blank. The Description is written from *When to Use This SOP*, the process step introduction, Exceptions or Notes (takes effect once approved) and Records / Outputs. | Nothing added (1.1); the blank Purpose is editorial, not a gap the reader acts on. |
| 3 | The SOP's seven steps become sections 01 (open and request a change, steps 1 to 4), 02 (amend the line, steps 5 and 6) and 03 (resubmit, step 7). Step 6 is split into four steps: expand **Line details**, *click* the **Setup** tab, *select* the value, *click* **Save**. Step 7 is split into **Workflow** › **Submit**, the **Comment** and **Submit**, as 340 v2.4 5.1 (via 360 1.1) gives them. | 3.1, 11.4: one action per step. |
| 4 | Navigation: *Check* the **Entity**, then **Modules** › **Procurement and sourcing** › **Purchase orders** › **All purchase orders**, from 340 v2.4 5.1 (360 1.3 steps 1 to 4) and the approved RLPO SOP. The SOP says only *open the purchase order*. | 3.1; evidence in section 1. |
| 5 | **Who** reads *Shared Services team members who maintain purchase orders in D365*, from the SOP's Applies to and Key Roles. *Permission to request changes to a PO* (What You'll Need) is not named as a role. | 4.2. Whether anyone else may request the change is Q3601-03. |
| 6 | Need help has only *Raise a D365 support ticket*: the SOP names no contact for this task, and its readers are the Shared Services team. No Watch out: the SOP flags no trap; *takes effect only once approved* is a NOTE under the last Submit. | 11.3; 1.1. |
| 7 | Records / Outputs becomes the two-row Final check; the change version table is left out. | A QRG keeps what the reader acts on (11.1). |
| 8 | Two pages: sections 01 and 02 on page 1; section 03, Final check and Need help on page 2. | The QRG master's two-section layout (11.3). |

---

## 3. Items (`Q3601`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Route** says how the item is closed.

| ID | Item to confirm | Location | Priority | Route | Status |
|---|---|---|---|---|---|
| Q3601-01 | **Tax invoice matching values.** The SOP (step 6) says to set the drop-down to *the required value* but gives neither the values nor how to choose one. 360 has the same gap (G360-03, Part 1 > Key concepts > Tax Invoice Matching), asked in 360 round 1 as **Q07**; no other guide gives them. | Section 02 > step 4 (ACTION note, review comment) | B | 360 round 1, Q07 (one question covers both, 8.3); the PG owner adds the values and when to use each from the answer. No SME round for this QRG (11.6). | Open |
| Q3601-02 | **Check before requesting a change.** The SOP's Exceptions or Notes ends *"Before requesting a change."*, an incomplete sentence. The currency SOP completes the same sentence with *confirm no invoice has already been posted against the PO; if it has, the invoice may need to be reversed first*, but nothing says this applies to invoice matching, so it is not assumed. | Section 01 > step 2 (NOTE with ACTION note, review comment) | B | PG owner, with the BPO (the SOP's owner): complete the sentence, or confirm it can go. | Open |
| Q3601-03 | **Who can request a change on a PO.** The QRG follows the SOP: the Shared Services team. The published 340 v2.4 5.1 (carried into 360 1.1 step 6) says only the original requester has access to **Request change**. Asked in 360 round 1 as **Q05** (G360-01). The SOP is newer and covers this case (1.2), so the QRG keeps it. | Sidebar > Who; section 01 > step 3 | N | 360 round 1, Q05: once answered, check that **Who** agrees. | Open |

---

## 4. Question rounds

None: approved source (11.6). The SOP is the BPO's own and in use; Q3601-01 and Q3601-03 are answered through 360's round 1, and Q3601-02 by the PG owner with the BPO.

---

## 5. Versions of the QRG

Release 1.x of the QRG template has no version history table, so versions are recorded here and on the card (11.5).

| Version | Date | What changed |
|---|---|---|
| 0.1 | 2026-12-14 | First draft, from the BPO-approved *Amending Invoice Matching on a PO* SOP (V0.1). Two pages, no screenshots. |
