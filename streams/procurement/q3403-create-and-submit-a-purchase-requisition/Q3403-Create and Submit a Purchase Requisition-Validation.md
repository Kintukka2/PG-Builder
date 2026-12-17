# Validation Register: Q3403 Create and Submit a Purchase Requisition

| Field | Value |
|---|---|
| QRG (editable source) | [`CLAUDE-Q3403-Create and Submit a Purchase Requisition QRG v0.1.docx`](CLAUDE-Q3403-Create%20and%20Submit%20a%20Purchase%20Requisition%20QRG%20v0.1.docx) |
| Markdown preview | [`QRG-Q3403-Create and Submit a Purchase Requisition-DRAFT.md`](QRG-Q3403-Create%20and%20Submit%20a%20Purchase%20Requisition-DRAFT.md) |
| Ticket | ADO [17921](https://dev.azure.com/wtg-finance/Atlas%20D365/_workitems/edit/17921) (QRG Creation - Q3403), linked 2026-12-16. Drafting started before the ticket at the PG Admin's decision (7.1). |
| Status | **Working draft v0.1** (14 December 2026). Approved-source path (PG-Rules 11.6): no SME rounds; next is the PG owner's `/final-check`. |
| People | PG owner Daniel Moreira; BPO Wayne Louys; approver Wayne Louys; SME Nicholas Barnes |
| Code | Q3403 (Assigned 2026-12-14, 340–349 Purchase Requisitions; D-129) |
| Template | QRG master template release 1.1, portrait |
| Items | 4 open: 3 blocking publication, each with an ACTION note and a review comment (Q3403-01 to Q3403-03); 1 non-blocking (Q3403-05). Q3403-04 closed 2026-12-16. |
| Last updated | 2026-12-16 |

This file is the QRG's question log (PG-Rules 6.1). Item IDs are stable and never reused. Each open item that still needs an answer has one Word review comment at the place it matters most, starting with its ID (6.3); non-blocking items have none.

---

## 1. Sources

| Source | What the QRG takes from it |
|---|---|
| [`sources/Creating and submitting a Purchase Requisition - SOP.docx`](sources/Creating%20and%20submitting%20a%20Purchase%20Requisition%20-%20SOP.docx), *Creating and Submitting a Purchase Requisition* SOP, V0.1, 19 November 2026 (change table: authorised by Nicholas Barnes); approved by the Procurement BPO (Wayne Louys) and in use in Procurement | Everything: who it applies to, when to use it, the navigation path, the thirteen process steps, the header and line fields, the financial dimensions and why the Business Unit and Cost Centre matter (with the L1/L2/L3 approval thresholds), the submit warning, the exceptions, the P2P Shared Services contact, the final validation checklist, and two of its screenshots, cropped. |
| [340 Procurement (Purchase Requisitions)](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/340-Procurement%20(Purchase%20Requisitions)%20PG.pdf) | Related guide, linked under Links. Its topic 2 (2.1 Create Purchase Requisition, 2.2 Attach Documentation, 2.3 Submit) covers the same task in full, from the same SOP. The task's home is 340 (2.1); this QRG is the short version of it (11.1). Checked against the 340 v3.5 preview: the steps agree, except the requisition name (Q3403-05). |

## 2. Drafting decisions

Editorial and drafting choices made while writing, so they are not asked (8.2).

| # | Decision | Reason |
|---|---|---|
| 1 | Family **340–349 Purchase Requisitions**, code Q3403; title *Create and Submit a Purchase Requisition*. | 11.5, D-129: the outcome is a PR in the approval workflow. |
| 2 | The SOP's 13 steps become three sections: 01 Create the requisition (SOP steps 1–4), 02 Add each line (steps 5–11), 03 Attach, save and submit (steps 12–13). One action per step; the SOP's sub-points become field tables. | 3.1, 3.6, 11.4. |
| 3 | **Who** reads *Anyone who prepares purchase requisitions in D365, and Procurement Operations reviewers*. The SOP's *Employees and D365 Super Users* and *Preparer (D365 Super User)* are not used. | *D365 Super User* may be a security role, which a guide never names (4.2), as in Q3401. |
| 4 | The SOP's *Requester John Smith* example becomes *Requester: (the requester's name)*. The screenshots are cropped so no preparer's or requester's name, and no personal view name, shows. | 4.1, 11.4. |
| 5 | *Why the Business Unit and Cost Centre matter* is one NOTE under section 02 step 7 (confirm with the requester; the L1/L2/L3 thresholds; the hierarchy document), and the Watch out (wrong entity, wrong Cost Centre). The SOP's budget-reporting paragraph is summed up in the CostCenter row. | PG owner's brief: a short NOTE or Watch out, not a lecture. Thresholds from the SOP, as 340 Key concepts also gives them. |
| 6 | SOP step 11 points to the *Adding Additional Information to a Purchase Order SOP*, which is now **Q3401 Add a Document Reference to a Purchase Order**. The QRG names it by code and title (3.5); the link is item Q3403-03. | 3.5: Q3401 is not on the Training Hub yet. |
| 7 | The SOP's *Exceptions or Notes* become section 04, an If… \| Then… table (vendor not found, GST group wrong, PR rejected or returned, wrong coding or approver). *A PR left in Draft…* goes into the Final check; *selecting the vendor resets the currency* is section 02 step 5. | 3.6, 11.4. |
| 8 | Screenshots used: the Create purchase requisition panel (SOP figure 3) and the Procurement category drop-down (figure 6), cropped. Left out: the legal entity selector (figure 1) and navigation menu (figure 2), which the steps already name; the header (figures 4, 5) and line (figures 7a, 7b) screenshots, which show a preparer's and requester's name; and the Financial dimensions tab (figure 8), which the field table covers. | 3.7, 4.1, 11.4; keeps the QRG to three pages. |
| 9 | Left out: Records / Outputs, Key Roles, What You'll Need (the access line names a permission) and the change version table. | A QRG keeps what the reader acts on (11.1); 4.2. |
| 10 | Need help: P2P Shared Services (the SOP's contact for the cost centre) and *Raise a D365 support ticket*. | 4.2, 11.3. |
| 11 | US spelling in reader text (*cost center* in running text where the SOP field is **CostCenter**); the D365 labels and the SOP's term *Cost Centre* are kept as the screen and the business use them. | 2.2. |
| 12 | Three pages: the SOP covers the whole create-to-submit task. | 11.2: as short as the task allows. |

---

## 3. Items (`Q3403`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Route** says how the item is closed.

| ID | Item to confirm | Location | Priority | Route | Status |
|---|---|---|---|---|---|
| Q3403-01 | Link to the **D365 Procurement categories taxonomy** (SOP step 6). Its location is not known (3.5). 340's `sources/` holds a *D365 Procurement Categories.pdf*, but not a link the reader can use. | Section 02 > step 2 (NOTE) | B | PG owner: the link, or remove the reference | Open |
| Q3403-02 | Link to the **D365 Cost Centers, Financial Approvers and approval hierarchy** (SOP step 9). Its location is not known (3.5). 340's `sources/` holds *D365 PO Financial Approval Thresholds_Approvers_Cost Centers.pdf*, but not a link the reader can use. | Section 02 > step 7 (NOTE) | B | PG owner: the link, or remove the reference | Open |
| Q3403-03 | Link to **Q3401 Add a Document Reference to a Purchase Order** (SOP step 11, *Adding Additional Information to a Purchase Order SOP*). Q3401 is not on the Training Hub yet (3.5). | Section 02 > step 9 | B | PG owner, once Q3401 is published | Open |
| Q3403-04 | The ADO ticket for this QRG. The PG Admin waived 7.1 for this batch on 2026-12-14. | Card | N | PG owner (7.1) | Closed 2026-12-16: ADO 17921 linked. |
| Q3403-05 | Requisition **Name** format. The SOP (step 3) uses the supplier and the document reference (*Dell Quote 3865628474*); 340 2.1 step 5 uses vendor name, purpose code and reference, asked in 340's round 1 (G340-02, Q02). The QRG follows the approved SOP. | Section 01 > step 4 | N | Check against the answer to G340-02; align the two if it changes | Open |

---

## 4. Question rounds

None: approved source (PG-Rules 11.6). The SOP is approved by the Procurement BPO and in use in Procurement, so the QRG skips the SME rounds.

---

## 5. Versions of the QRG

Release 1.x of the QRG template has no version history table, so versions are recorded here and on the card (11.5).

| Version | Date | Author/s | What changed |
|---|---|---|---|
| 0.1 | 2026-12-14 | Daniel Moreira | First draft, from the approved SOP (V0.1). Three pages. |
