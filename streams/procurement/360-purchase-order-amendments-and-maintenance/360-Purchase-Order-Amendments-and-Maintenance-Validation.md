# Validation Register: 360 Purchase Order Amendments and Maintenance

| Field | Value |
|---|---|
| Guide (editable source) | [`CLAUDE-360-Purchase Order Amendments and Maintenance PG v0.1.docx`](CLAUDE-360-Purchase%20Order%20Amendments%20and%20Maintenance%20PG%20v0.1.docx) |
| Markdown preview | [`PG-360-Purchase-Order-Amendments-and-Maintenance-DRAFT.md`](PG-360-Purchase-Order-Amendments-and-Maintenance-DRAFT.md) |
| Ticket | ADO [17891](https://dev.azure.com/wtg-finance/Atlas%20D365/_workitems/edit/17891) *PG Creation - 360 - Purchase Order Amendments and Maintenance*. Related: ADO 13575 *PR/PA - PO Amendment Workflow*, blocked by user story 13560 (L1 approval for OH cost centres). |
| Status | **Working draft v0.1** (14 December 2026). Round 1 (7 questions) **sent** to the SME in ADO 17891 on 14 December 2026; waiting for answers. |
| People | PG owner Daniel Moreira; BPO Wayne Louys; approver Wayne Louys; SME Nicholas Barnes |
| Code | 360 (confirmed by the PG Admin on 14 December 2026; 360–369 Purchase Orders; D-112) |
| Template | Master template release 2.4, PG Rules 1.13 |
| Items | 8 open (G360-01 to G360-08): 7 blocking, 1 non-blocking (G360-08, screenshots). 7 review comments. |
| Last updated | 2026-12-14 |

This file is the guide's question log (PG-Rules 6.1). Item IDs are stable and never reused, also after a merge. Each open item that still needs an answer has one Word review comment at the place it matters most, starting with its ID, or with its question number once asked (6.3, 8.6).

---

## 1. Sources

| Source | What the guide takes from it |
|---|---|
| [340 Procurement (Purchase Requisitions) v3.5](../340-procurement-purchase-requisitions/) 5.1 and 5.2 | Request and Review & Action PO Amendment: the amendment types (with the vendor-account and new-lines rows), the version suffix and the *Purchase order confirmations* path, the procedure, the GST/VAT and FX note. |
| [350 Procurement (Purchase Agreements) v1.0](../350-procurement-purchase-agreements/) 5.1 and 5.2 | The same task for a PO released from a Purchase Agreement. Differs on the version suffix (G360-04) and has no new-lines rule (G360-07). |
| [*D365 PO Financial Approval Thresholds_Approvers_Cost Centers*](https://wisetechglobal.sharepoint.com/sites/o-employeeresourcecentre/Employee%20Resources/D365%20PO%20Financial%20Approval%20Thresholds_Approvers_Cost%20Centers.pdf), page 1 (in [340 `sources/`](../340-procurement-purchase-requisitions/sources/)) | PO amendment approval: non-financial auto-approved; financial up to USD 100,000 L2; more than USD 100,000 L2 + L3. Linked from Part 1 > Key concepts > PO Amendment Approval. |
| SOP [*Amending the Currency on a PO*](sources/Amending%20the%20Currency%20on%20a%20PO%20SOP.docx), V0.1 | 1.2: Request change, Edit, Header > Setup > Currency, the recalculation message, re-entering the prices, the totals check, submit; the invoice-posted prerequisite. |
| SOP [*Amending Invoice Matching on a PO*](sources/Amending%20Invoice%20Matching%20on%20a%20PO%20SOP.docx), V0.1 | 1.3: Request change, Edit, the line, Line details > Setup > Tax invoice matching, save, submit. No purpose or values (G360-03). |
| SOP [*Closing out remaining value on an RLPO*](sources/Closing%20out%20remaining%20value%20on%20an%20RLPO%20-%20SOP.docx), V0.1, 1 December 2026 | Topic 3 and Part 1 > Key concepts > Deliver Remainder: roles, prerequisites, the filter, Request change, Deliver remainder > Cancel quantity, the partial close, the mistaken cancel, Finalise and Remove, resubmission and records. |
| 340 Part 3 | The Open Purchase Orders and Purchase Order Lines by Delivery Date reports. |

## 2. Drafting decisions

Editorial and drafting choices made while writing, so they are not asked (8.2).

| # | Decision | Reason |
|---|---|---|
| 1 | 360 is the home of changing an existing PO. *(Updated by decision 9.)* 350 5.1–5.2 stay as published until 350 is next updated, then become links to 360. | PG Admin, 13 December 2026 (PG-Rules 2.1: one task, one guide). 360 is not on the Training Hub yet, so 340 and 350 cannot link to it now (3.5). |
| 2 | Topic 1 holds the general amendment (1.1) and the two amendments with extra steps (1.2 currency, 1.3 tax invoice matching); topic 2 the approver's review; topic 3 the close-out. | The currency and tax invoice matching changes are PO amendments: same Request change, Edit and submit route. |
| 3 | The 340 and 350 procedures are merged: 340's amendment types (with the vendor-account and new-lines rows) and versions path are kept; *Locate* is merged into *Open*; *Understand the PO Amendment Workflow* becomes a Cases table in the last Submit step; the Section / Fields table becomes bullets. | 3.1, 3.6. The differences are G360-04 and G360-07. |
| 4 | PO amendment approval follows the approval thresholds list: "up to USD 100,000" and "more than USD 100,000". | Approved source (December 2026); 340 and 350 said "< / ≤" and ">". |
| 5 | Topic 3 is titled for a reverse-logic PO, as the SOP is, until G360-05 says it covers any PO. The SOP's example PO and vendor are left out. | 1.1. |
| 6 | Topic 3's support route for a blocked line: P2P Shared Services, or *Raise a D365 support ticket* (not the SOP's D365 Issue Form or the P2P Shared Services mailbox address). | 4.2. |
| 7 | No screenshots in v0.1: the SOPs' figures were not embedded in the files. The screenshots to capture are listed in section 5. | 3.7. |
| 8 | *(Superseded by decision 9.)* G360-01 to G360-03 are the same gaps as 340's G340-05, G340-06 and G340-11, so they are asked once, in 340 round 1 (ADO 17890), and point there. 340's Q05 also asks whether an invoice posted against the PO must be reversed before the currency changes. | 8.3: one question covers every guide with the gap. |

| 9 | **340 5.1 and 5.2 are removed from 340 v3.5** and link to 360 (14 December 2026). G360-01 to G360-03 are asked here as Q05 to Q07, not in 340's round; 340's G340-05, -06 and -11 are closed as moved. | PG Admin, 14 December 2026: 340 and 360 go to the SME and BPO together and are signed off together, so the task would otherwise be in both (2.1). The 360 placeholder on the Training Hub gives the fixed link (3.5). |
---

## 3. Items (`G360`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Route** says how the item is closed: a question to the SME (with its round and number), a source, a screen check, or a decision.

| ID | Item to confirm | Location | Priority | Route | Status |
|---|---|---|---|---|---|
| G360-01 | Who can request a change on a PO: only the original requester, or the Shared Services or Super User team. | Topic 1 > Responsibility; 1.1 step 6 | B | SME, round 1, **Q05** | Open |
| G360-02 | Whether the currency can be changed on the PO, against the GST/VAT and FX note; and when a posted invoice must be reversed first. | Topic 1 > 1.2 > step 7; Part 1 > Key concepts > Amendment Types (note); 1.2 PROCESS START | B | SME, round 1, **Q06** | Open |
| G360-03 | Tax invoice matching: its values and when each is used. | Part 1 > Key concepts > Tax Invoice Matching (ACTION note); 1.3 step 8 | B | SME, round 1, **Q07** | Open |
| G360-04 | The version suffix of the first amendment: -01 (350) or -02 (340). | Part 1 > Key concepts > PO Versions | B | SME, round 1, **Q01** | Open |
| G360-05 | Whether the close-out steps apply to any PO, or only to reverse-logic POs. | Topic 3 > Description | B | SME, round 1, **Q02** | Open |
| G360-06 | Whether a close-out resubmission goes to approval as a financial amendment, or is approved automatically. | Topic 3 > step 6; steps 13 to 16 | B | SME, round 1, **Q03** | Open |
| G360-07 | Whether lines can be added to a PO released from a Purchase Agreement. | Topic 1 > 1.1 > step 7 | B | SME, round 1, **Q04** | Open |
| G360-08 | Screenshots to capture (section 5). | 1.1, 1.2, 1.3, 3 | N | Screen share with the SME, or the SOP originals | Open |

---

## 4. Question rounds

Each round is kept on the [PG Builder Board](https://claude.ai/artifact/5GPzzPrEYyUSAn12EBgWLf), opened from the card's questions link (8.1). This section lists each round's questions and the route of every open item not asked (8.6).

### Round 1 (drafted 14 December 2026; sent 14 December 2026) — to Nicholas Barnes, ADO 17891

| Q | Item | Question |
|---|---|---|
| Q01 | G360-04 | **Version suffix** (Part 1 > Key concepts > PO Versions). When a PO is amended, D365 adds a version suffix. 340 Procurement (Purchase Requisitions) says the first amendment is **-02**; 350 Procurement (Purchase Agreements) says **-01**. Which suffix does the first amendment get? |
| Q02 | G360-05 | **Closing out remaining value on any PO** (Topic 3 > Description). Your SOP *Closing out remaining value on an RLPO* covers reverse-logic POs. Do the same steps (Request change, then Update line > Deliver remainder > Cancel quantity, then resubmit) close out remaining value on a standard PO, so topic 3 can cover any PO? |
| Q03 | G360-06 | **Approval after a close-out** (Topic 3 > step 6). Your SOP (step 8) resubmits the PO to workflow after the close-out and says closing out does not change the PO total. Does the resubmission go to approval as a financial amendment (L2, or L2 + L3 above USD 100,000), or is it approved automatically? |
| Q04 | G360-07 | **New lines on a PO released from a Purchase Agreement** (Topic 1 > 1.1 > step 7). 340 says lines cannot be added to a PO, because each PO line must be linked to a PR, and a new line means a new PR and PO. 350 says nothing about this for a PO released from a Purchase Agreement. Can lines be added to a PO released from a PA, or does it also need a new PO? |
| Q05 | G360-01 | **Who can request a change on a PO** (Topic 1 > Responsibility; 1.1 > step 6). The guide, from the published 340 and 350, says only the original PR requester can use **Request change**. Your SOPs *Amending the Currency on a PO* and *Amending Invoice Matching on a PO* (Applies to; step 3) have the Shared Services team request the change, and the *D365 Super User Teams and workflow hierarchies* list has each Super User team's requestors create, amend, receipt and cancel. Can anyone in the Shared Services or Super User team request a change on a PO, or only its original requester? |
| Q06 | G360-02 | **Currency on a PO** (Topic 1 > 1.2 > step 7; Part 1 > Key concepts > Amendment Types, note). The note, from the published 340 and 350, says GST/VAT and FX rate changes can only be made when the vendor invoice is created. Your SOP *Amending the Currency on a PO* (steps 5 to 7) changes the PO currency through **Request change** and re-enters the prices after D365 converts them. Can the currency be changed on the PO, with only the FX rate left to the invoice, or does the note still apply? And if an invoice has already been posted against the PO, must it be reversed before the currency is changed (your SOP, *Exceptions or Notes*: "may need to be reversed first"; 1.2 PROCESS START)? |
| Q07 | G360-03 | **Tax invoice matching on a PO line** (Part 1 > Key concepts > Tax Invoice Matching; Topic 1 > 1.3 > step 8). Your SOP *Amending Invoice Matching on a PO* (step 6) changes **Line details > Setup > Tax invoice matching**, but has no Purpose and gives no values. Which values can **Tax invoice matching** take, when is each used, and when does a PO line need to change? |

**Moved from 340 round 1 before sending** (decision 9): G360-01, G360-02 and G360-03 are Q05 to Q07 here; they were 340 Q04, Q05 and Q08. **Not asked:** G360-08 (screenshots, PG owner).

---

## 5. Screenshots to capture

| Place | Screenshot |
|---|---|
| 1.1 step 6 | *Purchase order* tab with **Request change** |
| 1.2 steps 7 and 8 | **Setup** FastTab with **Currency**; the price recalculation message |
| 1.3 step 8 | **Line details** > **Setup** with **Tax invoice matching** |
| Topic 3 steps 7 to 12 | The **Deliver remainder** column; **Update line** > **Deliver remainder**; the **Update remaining quantity** pane with **Cancel quantity** |

The SOPs refer to their own figures, but the files hold no screenshots. They may come from the SOP originals or a screen share; none may show a person's name (4.1).

---

## 6. Versions of the guide

| Version | Date | What changed |
|---|---|---|
| 0.1 | 2026-12-14 | First draft, from 340 and 350 (5.1, 5.2), the approval thresholds list and three Procurement Operations SOPs. Round 1 drafted. Before sending: the three questions shared with 340 moved into round 1 as Q05 to Q07 (decision 9); the 340 link points to the Training Hub. |
