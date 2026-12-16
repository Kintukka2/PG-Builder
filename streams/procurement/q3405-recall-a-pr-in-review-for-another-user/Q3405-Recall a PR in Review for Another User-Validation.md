# Validation Register: Q3405 Recall a PR in Review for Another User

| Field | Value |
|---|---|
| QRG (editable source) | [`CLAUDE-Q3405-Recall a PR in Review for Another User QRG v0.1.docx`](CLAUDE-Q3405-Recall%20a%20PR%20in%20Review%20for%20Another%20User%20QRG%20v0.1.docx) |
| Markdown preview | [`QRG-Q3405-Recall a PR in Review for Another User-DRAFT.md`](QRG-Q3405-Recall%20a%20PR%20in%20Review%20for%20Another%20User-DRAFT.md) |
| Ticket | ADO [17923](https://dev.azure.com/wtg-finance/Atlas%20D365/_workitems/edit/17923) (QRG Creation - Q3405), linked 2026-12-16. Drafting started before the ticket at the PG Admin's decision (7.1). |
| Status | **Working draft v0.1** (14 December 2026). Approved-source path (PG-Rules 11.6): no SME rounds; next is the PG owner's `/final-check`. |
| People | PG owner Daniel Moreira; BPO Wayne Louys; approver Wayne Louys; SME Nicholas Barnes |
| Code | Q3405 (Assigned 2026-12-14, 340–349 Purchase Requisitions; D-129) |
| Template | QRG master template release 1.1, portrait |
| Items | 1 open, blocking (Q3405-01), with its note to the author and review comment. |
| Last updated | 2026-12-16 |

This file is the QRG's question log (PG-Rules 6.1). Item IDs are stable and never reused. Each open item that still needs an answer has one Word review comment at the place it matters most, starting with its ID (6.3).

---

## 1. Sources

| Source | What the QRG takes from it |
|---|---|
| [`sources/Recalling a PR in review for another user (Hypercare agent role) - SOP.docx`](sources/Recalling%20a%20PR%20in%20review%20for%20another%20user%20%28Hypercare%20agent%20role%29%20-%20SOP.docx), *Recalling a PR in review for another user* SOP, V0.1, 24 November 2026; approved by the Procurement BPO (Wayne Louys) and in use in Procurement | Everything: who and when, the six process steps, the comment example, the exceptions (Recall is permanent, a preparer recalls their own PR from Workflow › Recall, Stopped (error) and fixing its cause, recall only on request or agreement, Recall missing, deployed to UAT on 23/11/2026), the record to keep, and four of its six screenshots. |
| [340 Procurement (Purchase Requisitions)](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/340-Procurement%20(Purchase%20Requisitions)%20PG.pdf) | Related guide, linked under Links. Its working draft v3.5 covers the same task as **3.3 (OPTIONAL) Recall a Purchase Requisition for Another User**, from the same SOP, and the preparer's own recall as 2.3.1; the published v2.4 does not cover recall for another user. The task's home is 340 (2.1); this QRG is the short version for the people who do it (11.1). The two must say the same. |

## 2. Drafting decisions

Editorial and drafting choices made while writing, so they are not asked (8.2).

| # | Decision | Reason |
|---|---|---|
| 1 | Family **340–349 Purchase Requisitions**, code Q3405, title *Recall a PR in Review for Another User*. | 11.5, D-129; code and title given by the PG Admin. |
| 2 | **No security role or privilege named.** The SOP's *z_P2P_SSC Hypercare agent role* and *maintain workflow instances privilege* are left out; Who is the team, **P2P Shared Services and Procurement Operations**, as the SOP's *Applies to* says. *Recall not shown or greyed out* becomes: *Raise a D365 support ticket* or contact P2P Shared Services; the SOP's *D365 Issue Form* is the support ticket. | 4.2; the PG Admin's decision of 2026-12-14 for this batch. |
| 3 | **No person's name** anywhere: the SOP's example (PR 002874 created by Zac Douglas) is dropped from the text, and *Cancelled by* your name is written as *Cancelled by* you. Screenshots are cropped to the controls the steps use: the panel's *User:* text is cut off (figure 1); figure 2 joins the action pane (with **Recall**) to the first fields under **General** (with **Status**), leaving out the Copilot summary and the submitting user; in figure 4, the names after *Cancelled by* are blanked, and only the Context, Action and Message columns and the last two workflow activities are kept. The SOP's figure 1 (the PR list, with preparers' names) and figure 5 (the OK and Cancel buttons, to save space) are not used. | 4.1, 3.7, 11.4. |
| 4 | Navigation: *Check* the **Entity**, then **Modules** › **Procurement and sourcing** › **Purchase requisitions** › **All purchase requisitions**, from the SOP's step 1 (the legal entity check follows 340 3.3 step 1 and the navigation pattern). | 3.1. |
| 5 | Section 01 *Open the workflow history and check it* (SOP steps 1 to 3, reading the status), 02 *Recall the PR* (steps 3 and 4), 03 *Confirm and tell the preparer* (steps 5 and 6, with the record to keep from *Records / Outputs*), 04 *Final check* from the exceptions. One action per step. | 11.3, 11.4. |
| 6 | Watch out: Recall is permanent and restarts approval from the first step; recall only on request or agreement. The preparer's own route (**Workflow** › **Recall** on the PR) is in the Description, so the reader knows when this guide does not apply. **Stopped (error)** and fixing its cause is a Note under the status step. | 11.3, 11.4. |
| 7 | *After the recall, the PR should go back to Draft* (SOP, *Exceptions or Notes*) is not stated: the SOP hedges it and no screenshot shows it. The QRG says only that Recall does not delete the PR and that the preparer corrects and resubmits it. 340 asks the Draft point in G340-07 (Q04); once answered, the QRG can say it. | 1.1. |
| 8 | The SOP's reference to *D365 Cost Centers, Financial Approvers and approval hierarchy* is not carried as a link: the Note says what to fix (Business Unit, Cost Centre, or an approval hierarchy update), and no step depends on the document. | 3.5; keeps items to what the reader acts on. |
| 9 | Left out: Key Roles, *Records / Outputs* (except the record to keep), the change version table, and the example's specific failure (*60449 Group Overheads General L1 Approval had no approver*), kept only as *no approver was found for an approval step*. | A QRG keeps what the reader acts on (11.1). |

---

## 3. Items (`Q3405`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Route** says how the item is closed.

| ID | Item to confirm | Location | Priority | Route | Status |
|---|---|---|---|---|---|
| Q3405-01 | Confirm the recall capability is live in Production: the SOP says it was deployed to UAT for testing on 23/11/2026. | Section 02 > step 1 (ACTION note and review comment); Sidebar > Need help | B | PG owner. The same question is open for 340 as G340-07 (round 1, Q04, ADO 17890): its answer closes this item too. | Open |

---

## 4. Question rounds

None: approved source (PG-Rules 11.6). The SOP is approved by the Procurement BPO and in use in Procurement, so the QRG has no SME rounds.

---

## 5. Versions of the QRG

Release 1.x of the QRG template has no version history table, so versions are recorded here and on the card (11.5).

| Version | Date | What changed |
|---|---|---|
| 0.1 | 2026-12-14 | First draft, from the *Recalling a PR in review for another user* SOP (V0.1). Two pages. |
