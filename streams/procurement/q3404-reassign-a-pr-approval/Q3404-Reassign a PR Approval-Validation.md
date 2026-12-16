# Validation Register: Q3404 Reassign a PR Approval

| Field | Value |
|---|---|
| QRG (editable source) | [`CLAUDE-Q3404-Reassign a PR Approval QRG v0.1.docx`](CLAUDE-Q3404-Reassign%20a%20PR%20Approval%20QRG%20v0.1.docx) |
| Markdown preview | [`QRG-Q3404-Reassign a PR Approval-DRAFT.md`](QRG-Q3404-Reassign%20a%20PR%20Approval-DRAFT.md) |
| Ticket | ADO [17922](https://dev.azure.com/wtg-finance/Atlas%20D365/_workitems/edit/17922) (QRG Creation - Q3404), linked 2026-12-16. Drafting started before the ticket at the PG Admin's decision (7.1). |
| Status | **Working draft v0.1** (14 December 2026). Approved-source path (PG-Rules 11.6): no SME rounds; next is the PG owner's `/final-check`. |
| People | PG owner Daniel Moreira; BPO Wayne Louys; approver Wayne Louys; SME Nicholas Barnes |
| Code | Q3404 (Assigned 2026-12-14, 340–349 Purchase Requisitions; D-129) |
| Template | QRG master template release 1.1, portrait |
| Items | 2 open, both blocking (Q3404-01, Q3404-02), each with its note to the author and review comment. |
| Last updated | 2026-12-16 |

This file is the QRG's question log (PG-Rules 6.1). Item IDs are stable and never reused. Each open item that still needs an answer has one Word review comment at the place it matters most, starting with its ID (6.3).

---

## 1. Sources

| Source | What the QRG takes from it |
|---|---|
| [`sources/Reassigning PR approvals (Hypercare agent role) - SOP.docx`](sources/Reassigning%20PR%20approvals%20%28Hypercare%20agent%20role%29%20-%20SOP.docx), *Reassigning PR approvals* SOP, V0.1, 24 November 2026; approved by the Procurement BPO (Wayne Louys) and in use in Procurement | Everything: who and when, the eight process steps, the comment example, the exceptions (one work item only, approval levels L1/L2/L3, no reassigning to the preparer, requester or yourself, wrong coding means recall, Reassign missing, deployed to UAT on 23/11/2026), the record to keep, and four of its seven screenshots. |
| [340 Procurement (Purchase Requisitions)](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/340-Procurement%20(Purchase%20Requisitions)%20PG.pdf) | Related guide, linked under Links. Its working draft v3.5 covers the same task as **3.2 (OPTIONAL) Reassign a Pending Approval**, from the same SOP; the published v2.4 does not. The task's home is 340 (2.1); this QRG is the short version for the people who do it (11.1). The two must say the same. |

## 2. Drafting decisions

Editorial and drafting choices made while writing, so they are not asked (8.2).

| # | Decision | Reason |
|---|---|---|
| 1 | Family **340–349 Purchase Requisitions**, code Q3404, title *Reassign a PR Approval*. | 11.5, D-129; code and title given by the PG Admin. |
| 2 | **No security role or privilege named.** The SOP's *z_P2P_SSC Hypercare agent role* and *maintain workflow instances privilege* are left out; Who is the team, **P2P Shared Services and Procurement Operations**, as the SOP's *Applies to* says. *Reassign not shown or greyed out* becomes: *Raise a D365 support ticket* or contact P2P Shared Services; the SOP's *D365 Issue Form* is the support ticket. | 4.2; the PG Admin's decision of 2026-12-14 for this batch. |
| 3 | **No person's name** anywhere: the SOP's example (PR 002931, April Pei to Nicholas Barnes, the user lookup *nich*) is dropped from the text. Screenshots are cropped to the controls the steps use: the panel's *User:* text is cut off (figure 1), the selected approver's name in **Work items** is blanked (figure 2), and the **User** and **Name** values in the pane are blanked (figure 3). The SOP's figures 1 (the PR list), 3 (the General section, with the submitting user) and 5 (the user lookup) are not used: every row shows people's names. | 4.1, 3.7, 11.4. |
| 4 | Navigation: *Check* the **Entity**, then **Modules** › **Procurement and sourcing** › **Purchase requisitions** › **All purchase requisitions**, from the SOP's steps 1 and 2. The SOP's legal entity example **100A** stays. | 3.1. |
| 5 | Section 01 *Find the work item* (SOP steps 1 to 5), 02 *Reassign the work item* (steps 6 and 7), 03 *Confirm and tell the new approver* (step 8, with the record to keep from *Records / Outputs*), 04 *Final check* from the exceptions. One action per step. | 11.3, 11.4. |
| 6 | Watch out: wrong Business Unit or Cost Centre means recall, correct and resubmit, not reassign; never reassign to the preparer, requester or yourself. The approval levels (L1 up to USD 25k, L2 USD 25k to 100k, L3 over USD 100k) are a Note under the **User** step. Need help: *Raise a D365 support ticket* and the P2P Shared Services mailbox (from the SOP), plus *confirm with the requester or cost center owner* (from *What You'll Need*); on page 2 it sits under the **Reassign** step. | 11.3, 11.4. *Cost Centre* is kept as the dimension's label; prose uses US spelling (2.2). |
| 7 | The SOP's reference to *D365 Cost Centers, Financial Approvers and approval hierarchy* is not carried as a link: the levels the reader needs are in the Note, so no step depends on the document. | 3.5; keeps items to what the reader acts on. |
| 8 | Left out: Key Roles, *Records / Outputs* (except the record to keep), the change version table, and *the example screenshots were taken in a test environment*. | A QRG keeps what the reader acts on (11.1). |

---

## 3. Items (`Q3404`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Route** says how the item is closed.

| ID | Item to confirm | Location | Priority | Route | Status |
|---|---|---|---|---|---|
| Q3404-01 | Confirm the reassign capability is live in Production: the SOP says it was deployed to UAT for testing on 23/11/2026. | Section 02 > step 1 (ACTION note and review comment); Sidebar > Need help | B | PG owner. The same question is open for 340 as G340-07 (round 1, Q04, ADO 17890): its answer closes this item too. | Open |
| Q3404-02 | Confirm the result of a reassignment. The SOP's step 8 says *the recording ends before this step, so check the result the first time*: refreshing **Workflow history**, the new approver in **Work items** and the reassignment in **Tracking details** have not been seen on screen. | Section 03 > step 1 (ACTION note and review comment); step 2; Section 04 > Result | B | PG owner, with a screen check the first time a work item is reassigned in Production. Also asked for 340 in G340-07 (Q04). | Open |

---

## 4. Question rounds

None: approved source (PG-Rules 11.6). The SOP is approved by the Procurement BPO and in use in Procurement, so the QRG has no SME rounds.

---

## 5. Versions of the QRG

Release 1.x of the QRG template has no version history table, so versions are recorded here and on the card (11.5).

| Version | Date | What changed |
|---|---|---|
| 0.1 | 2026-12-14 | First draft, from the *Reassigning PR approvals* SOP (V0.1). Two pages. |
