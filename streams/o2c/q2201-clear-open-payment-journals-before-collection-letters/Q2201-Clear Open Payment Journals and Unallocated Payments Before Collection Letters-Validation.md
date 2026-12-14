# Validation Register: Q2201 Clear Open Payment Journals and Unallocated Payments Before Collection Letters

| Field | Value |
|---|---|
| QRG (editable source) | [`CLAUDE-Q2201-Clear Open Payment Journals and Unallocated Payments Before Collection Letters QRG v0.1.docx`](CLAUDE-Q2201-Clear%20Open%20Payment%20Journals%20and%20Unallocated%20Payments%20Before%20Collection%20Letters%20QRG%20v0.1.docx) |
| Markdown preview | [`QRG-Q2201-Clear Open Payment Journals and Unallocated Payments Before Collection Letters-DRAFT.md`](QRG-Q2201-Clear%20Open%20Payment%20Journals%20and%20Unallocated%20Payments%20Before%20Collection%20Letters-DRAFT.md) |
| Ticket | ADO [17895](https://dev.azure.com/wtg-finance/Atlas%20D365/_workitems/edit/17895) |
| Status | **Working draft v0.1** (14 December 2026). Approved-source path (PG-Rules 11.6): 220 and 230 are signed off (PG Admin, 14 December 2026), so there are no SME rounds; next is the PG owner's `/final-check`. |
| People | PG owner Daniel Moreira; BPO Christopher Clarke; approver Maria Pabalan (nominee); SME Maria Pabalan |
| Code | Q2201 (Provisional, 220–229 Customer Payments; D-129) |
| Template | QRG master template release 1.1, portrait |
| Items | 1 open (Q2201-01), blocking publication. |
| Last updated | 2026-12-14 |

This file is the QRG's question log (PG-Rules 6.1). Item IDs are stable and never reused. Each open item that still needs an answer has one Word review comment at the place it matters most, starting with its ID (6.3).

---

## 1. Sources

| Source | What the QRG takes from it |
|---|---|
| [`sources/O2C SME note on payment journals and receipting (Teams, 14 Dec 2026).png`](sources/O2C%20SME%20note%20on%20payment%20journals%20and%20receipting%20%28Teams%2C%2014%20Dec%202026%29.png), Maria Pabalan (O2C SME and approver) | Why the task matters: if allocations and open payment journals are not kept up to date, customers can get collection letters incorrectly. Used in the Description and Watch out. |
| [230 Collections](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/230-Collections%20PG.pdf) (signed off) | 1.1 and 1.2: the workspace and its **Payment journals not posted** (Summary) and **Open payment journals** (Collections) sections. Key concepts: the letter schedule (3, 11 and 18 days after the due date). 4.1: check the overdue balance before contact, and refer a misapplied payment to the Receipting team. |
| [220 Customer Payments](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/220-Customer%20Payments%20PG.pdf) (signed off) | 2.2.2 steps 8 and 12–14: settlement balance 0.00, Save, Validate › Simulate posting, Post. 2.3: settle open customer transactions (steps 2–11). Key concepts: Collections investigation of On Account payments; deleting an unposted journal (steps to be confirmed). |

## 2. Drafting decisions

Editorial and drafting choices made while writing, so they are not asked (8.2).

| # | Decision | Reason |
|---|---|---|
| 1 | Section 03 condenses 220 2.3 into seven steps; step 2 joins the navigation (Modules › Accounts receivable › Customers › All customers) and opening the account. | A QRG keeps the steps the reader acts on (11.1); each step still has one action or one path. |
| 2 | **Who** names both roles: Receipting Officers post and allocate (220), Collections Officers check before contact (230 4.1). | The task sits between the two teams, as the SME note says. |
| 3 | **When** gives the letter schedule from 230. | The deadline that matters for this task. |
| 4 | Section 02 step 2 is an If… | Then… table: settle and post (220 2.2.2), or delete (steps to be confirmed). | 220 gives the two outcomes; the delete steps are an item. |

---

## 3. Items (`Q2201`)

**Priority:** **B** = blocks publication. **N** = non-blocking.

| ID | Item to confirm | Location | Priority | Route | Status |
|---|---|---|---|---|---|
| Q2201-01 | Steps to delete an unposted payment journal that is no longer needed. 220 (Key concepts, Posting and permissions) marks them *to be confirmed*. | Section 02 > step 2 | B | PG owner: the steps from 220 once confirmed, or a screen check. No SME round (11.6). | Open |

---

## 4. Question rounds

None: the sources are approved, so the QRG follows the approved-source path (PG-Rules 11.6).

---

## 5. Versions of the QRG

Release 1.x of the QRG template has no version history table, so versions are recorded here and on the card (11.5).

| Version | Date | Author/s | What changed |
|---|---|---|---|
| 0.1 | 2026-12-14 | Daniel Moreira | First draft, from the signed-off 220 and 230 guides. |
