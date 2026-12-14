# Validation Register: 340 Procurement (Purchase Requisitions)

| Field | Value |
|---|---|
| Guide (editable source) | [`CLAUDE-340-Procurement (Purchase Requisitions) PG v3.5.docx`](CLAUDE-340-Procurement%20%28Purchase%20Requisitions%29%20PG%20v3.5.docx) |
| Markdown preview | [`PG-340-Procurement-Purchase-Requisitions-DRAFT.md`](PG-340-Procurement-Purchase-Requisitions-DRAFT.md) |
| Ticket | ADO [17890](https://dev.azure.com/wtg-finance/Atlas%20D365/_workitems/edit/17890) *PG Update - 340 - Procurement (Purchase Requisitions)*. 361 RLPO (Reverse-Logic POs) is folded in and retired on the same ticket. |
| Status | **Working draft v3.5** (14 December 2026), with the PG Admin's edits. Round 1 (6 questions) **sent** to the SME in ADO 17890 on 14 December 2026; waiting for answers. Topic 5's subtopics 5.1 and 5.2 (PO amendments) moved to 360 on 14 December 2026. The published v2.4 stays live until v3.5 is signed off. |
| People | PG owner Daniel Moreira; BPO Wayne Louys; approver Wayne Louys; SME Nicholas Barnes |
| Code | 340 (assigned) |
| Template | Master template release 2.4, PG Rules 1.13 |
| Items | 12 (G340-01 to G340-12): 7 open, 5 closed (G340-03, G340-10; G340-05, -06 and -11 moved to 360 as G360-01 to -03). Open: 5 blocking for 340 (G340-01, -02, -04, -07, -08), 1 asked for 310 (G340-12), 1 non-blocking (G340-09). 5 review comments. |
| Last updated | 2026-12-14 |

This file is the guide's question log (PG-Rules 6.1). Item IDs are stable and never reused, also after a merge. Each open item that still needs an answer has one Word review comment at the place it matters most, starting with its ID, or with its question number once asked (6.3, 8.6).

---

## 1. Sources

| Source | What the guide takes from it |
|---|---|
| Published **340 Procurement (Purchase Requisitions)** v2.4 (August 2026), stored as [`CLAUDE-340-… v3.5.docx`](CLAUDE-340-Procurement%20%28Purchase%20Requisitions%29%20PG%20v3.5.docx) in commit `7fa59df` | Everything it had: Part 1, topics 1 to 7, Part 3 and the keywords, carried over and rebuilt on the template. Its screenshots, with their callouts. |
| Published **361 RLPO (Reverse-Logic POs)** v1.0 (June 2026), [stored](../361-rlpo-reverse-logic-pos/) | The reverse-logic key concepts (Reverse-logic PR, the procurement category split rule, buffer lines), 2.1 to 2.3 for a Blanket PR (as 2.4 and the reverse-logic notes in 2.2 and 2.3), and topic 6 and 6.1 (as 6.2). Its topics 1, 3, 4 and 5 only pointed to 340. |
| SOP [*Creating and submitting a Purchase Requisition*](sources/Creating%20and%20submitting%20a%20Purchase%20Requisition%20-%20SOP.docx), V0.1, 19 November 2026 | 2.1: the legal entity check, the dates defaulting to today, the Reason ("choose the closest"), Details (who it is for and who requested it), the line defaults, the procurement category filling Item description and GST group, the currency reset on selecting the vendor, the vendor-not-found rule, the financial dimensions (Activity 999999, Business Unit example, Cost Centre deciding the approver, MainAccount from the category), *Repeat for each line*, and the note that a submitted PR cannot be edited unless recalled or returned. |
| SOP [*Adding additional information to a PO*](sources/Adding%20additional%20information%20to%20a%20PO%20-%20SOP.docx), V0.1, 12 October 2026 (approved by the BPO, per the [Q3401 register](../q3401-add-a-document-reference-to-a-purchase-order/Q3401-Add%20a%20Document%20Reference%20to%20a%20Purchase%20Order-Validation.md)) | 2.1 step 16, Attention information, and its screenshot (cropped in Q3401). |
| SOP [*Reassigning PR approvals*](sources/Reassigning%20PR%20approvals%20%28Hypercare%20agent%20role%29%20-%20SOP.docx), V0.1, 24 November 2026 | 3.2. |
| SOP [*Recalling a PR in review for another user*](sources/Recalling%20a%20PR%20in%20review%20for%20another%20user%20%28Hypercare%20agent%20role%29%20-%20SOP.docx), V0.1, 24 November 2026 | 3.3, and the recall-and-correct route in 2.3.1. |
| SOP [*Suppressing automatic PO email to a vendor*](../361-rlpo-reverse-logic-pos/sources/Suppressing%20automatic%20PO%20email%20to%20a%20vendor%20-%20SOP.docx), V0.1, 9 November 2026 | 2.4 step 14 (Site = RLPO) and its screenshot, cropped; the PO email rule in Part 1, 2.3 and 4. |
| SOPs [*Amending the Currency on a PO*](../360-purchase-order-amendments-and-maintenance/sources/Amending%20the%20Currency%20on%20a%20PO%20SOP.docx) and [*Amending Invoice Matching on a PO*](../360-purchase-order-amendments-and-maintenance/sources/Amending%20Invoice%20Matching%20on%20a%20PO%20SOP.docx), V0.1, undated | Not in 340: their home is [360 Purchase Order Amendments and Maintenance](../360-purchase-order-amendments-and-maintenance/) (decision 11), where they now are. They raise G340-05, G340-06 and G340-11. |
| SOP [*Closing out remaining value on an RLPO*](../360-purchase-order-amendments-and-maintenance/sources/Closing%20out%20remaining%20value%20on%20an%20RLPO%20-%20SOP.docx), V0.1, 1 December 2026 | Not in 340: in [360](../360-purchase-order-amendments-and-maintenance/) topic 3. |
| SOP *Configuring PO exempted vendors to Cost invoice in the OCR tool*, in [310 `sources/`](../../p2p/310-vendor-invoices/sources/) | Not in 340. Raises G340-12 for 310 Vendor Invoices. |
| [*D365 PO Financial Approval Thresholds_Approvers_Cost Centers*](https://wisetechglobal.sharepoint.com/sites/o-employeeresourcecentre/Employee%20Resources/D365%20PO%20Financial%20Approval%20Thresholds_Approvers_Cost%20Centers.pdf), Employee Resource Center (updated 2 December 2026; supplied by the PG Admin 14 December 2026 as approved) | Page 1, *D365 Financial Approval Levels*: L1 for all PR amounts, L1 + L2 for more than USD 25,000 and up to 100,000, L1 + L2 + L3 for more than USD 100,000; PO amendments as the guide has them. Closes G340-03. Its cost center list is linked from 2.1 step 14 and Part 1 > Key concepts > P2P Approval Workflow Rules (closes G340-10). PAs need L1 + L2 + L3 at all amounts (for 350). |
| [*D365 Procurement Categories*](https://wisetechglobal.sharepoint.com/sites/o-employeeresourcecentre/Employee%20Resources/D365%20Procurement%20Categories.pdf), Employee Resource Center | The category list with *Require Goods Receipt*; linked from 2.1 step 13 (closes G340-10). |
| [*D365 Super User Teams and workflow hierarchies*](https://wisetechglobal.sharepoint.com/sites/o-employeeresourcecentre/Employee%20Resources/D365%20Super%20User%20Teams%20and%20workflow%20hierarchies.pdf), Employee Resource Center | The Finance, Information Services and Property Management Super User teams, who create, amend, receipt and cancel PRs, PAs and POs. Context for G340-05; it names people, so the guide does not reproduce it. |
| [*No PO No Pay Policy*](https://wisetechglobal.sharepoint.com/sites/o-employeeresourcecentre/Employee%20Resources/No%20PO%20No%20Pay%20Policy.pdf) v2.0, 14 October 2026, approved by the CFO | The PO is autogenerated and issued to the supplier once the PR is approved (section 3); AP routes an invoice as a non-PO payment when the supplier is on the approved Exemption Register (section 3, step 1). Narrows G340-12. |

## 2. Drafting decisions

Editorial and drafting choices made while writing, so they are not asked (8.2).

| # | Decision | Reason |
|---|---|---|
| 1 | **361 is folded into 340**: its key concepts into Part 1, its Blanket PR procedure as **2.4**, its reverse-logic notes into 2.2 and 2.3, its receipting as **6.2**. 361 is retired when v3.5 is published. | PG Admin, 13 December 2026, after the SOP review; the SME agreed in Teams. Raising a reverse-logic PR is a variant of raising a PR, on the same page and by the same role (PG-Rules 2.1). |
| 2 | The version history restarts at **3.5**, one row. | PG Admin, 13 December 2026: the 2.4 to 3.5 gap came from internal and external updates; versions are kept aligned from now on. |
| 3 | Rebuilt on **master template 2.4** with [`build/build.py`](build/build.py): template styles, automatic topic numbers, Bullet-nav paths, every Part, topic and subtopic on a new page, PROCESS START, STEP COMPLETE and PROCESS COMPLETE rows. | 2.2, 2.3, 3.1, 3.3. |
| 4 | Nested tables reduced to the three kinds (3.6): the If / And / Then table in topic 3 becomes a Cases table; the Section / Fields table in 5.1 becomes bullets; the Type / Use table in 2.2 becomes Options; the Scenario table in 7 becomes Cases, with up to four actions each. | 3.6. |
| 5 | *Locate* steps are merged into the step that opens the record (5, 7); *Understand the approval workflows* and *Wait for the approver* in 2.3 become a note and a Cases step; the *Note: Changes to the Buying Legal Entity* row in 2.1 becomes an Important box in step 13; the *Important* row in 2.2 an Important box in step 1. | 3.1: one action per row, no Locate steps. |
| 6 | **Topic 1** is written as an off-system procedure (Off-system box, three numbered steps), replacing the Summary table. | 3.8. |
| 7 | **Topic 3** becomes a topic with subtopics: 3.1 (the published procedure), 3.2 and 3.3 (new). Topic 5 and topic 6 gain a Topic Overview for 5.1, 5.2, 6.1 and 6.2. | 3.9; one place for the approval workflow tasks. |
| 8 | The SOP's detail for creating a PR is added to 2.1 where it covers the same case and does not contradict the published guide: Activity **999999** when the spend is not related to a project, the Business Unit example, the Cost Centre deciding the approver, MainAccount filled by the category, Reason "choose the closest", the currency reset, the vendor-not-found rule. | 1.2: the SOP (November 2026) is newer and covers the same case. The earlier proposed question on Activity 999999 is closed by the SOP. |
| 9 | The request channel is **MS Forms or Outlook**; *eRequest* is not used. | The published 340 (August 2026) is newer than 361 (June 2026), which added Teams. |
| 10 | **Attention information** goes in 2.1 step 16, so 340 is its home guide; Q3401 stays a quick reference that links to 340. | 2.1, 11.1. |
| 11 | *(Superseded by decision 21.)* **PO amendment content stays as published** (5.1, 5.2) in v3.5. The currency, invoice-matching and close-out SOPs go to a proposed **PO amendments and maintenance guide** in the 360 family, which would also take 340 5.1 and 350 5.1 (the same task in two guides) and the blocked card *PR/PA - PO Amendment Workflow* (ADO 13575). | PG Admin's plan, 13 December 2026: RLPO first, then the PO guide. |
| 12 | Site = RLPO replaces the 361 workaround of removing the supplier's business email (CR 13510). | 1.2: the SOP (November 2026) is newer and covers the same case. Its scope is asked (G340-01). |
| 13 | 3.2 and 3.3 name **P2P Shared Services**, as the SOPs do, and no access role; *Reassign* or *Recall* missing goes to a D365 support ticket. People's names and PR numbers in the SOP examples are left out. | 4.1, 4.2. Whether P2P Shared Services is the guide's Procurement Shared Services is asked (G340-07). |
| 14 | P2P Shared Services stays as the contact for coding questions in 2.1 step 14 (a business contact, not a support route). | SOP *Creating and submitting a Purchase Requisition*, step 9. |
| 15 | Screenshots: the requester's name in the 2.2 step 1 screenshot is masked; the Site = RLPO screenshot is cropped from the SOP to the Inventory dimensions tab; the Attention information screenshot is the Q3401 crop. | 3.7, 4.1. |
| 16 | The PR Keywords column, empty in v2.4, lists terms the guide uses, including the reverse-logic ones. | Search terms for AVA. |
| 17 | The workflow delegation SOP stays with D365 F&O Getting Started 11.3. | 2.1. |
| 18 | **The PG Admin's edits** (14 December 2026), made in Word on the review copy, are the v3.5 text: the Part 1 note and the Roles overview shortened, the roles-matrix note and the 2.3.1 Topic Overview row removed, shorter task labels in the roles matrix, the Important boxes without bold, the topic 4 note reworded, the Keywords table removed. The [Q] tags were turned back into review comments. v3.5 is no longer rebuilt with `build/`. | The PG Admin's edits. The roles-matrix labels no longer repeat their headings word for word (3.4). |
| 19 | Links added to the *D365 Cost Centers, Financial Approvers and approval hierarchy* (2.1 step 14; Part 1 > Key concepts > P2P Approval Workflow Rules) and the *D365 Procurement Categories* list (2.1 step 13). The *D365 Financial Dimension Decision Support Tool* is not referenced in v3.5. | 3.5. Closes G340-10. |
| 20 | Round 1 drops the approval-levels question (closed by the approval thresholds list) and renumbers; the PO-exempt question is narrowed by the No PO No Pay Policy. | 8.2: a current source answers it. Not yet sent, so numbers may change (8.6). |

| 21 | **PO amendments move to 360** (14 December 2026): 5.1 *Request Purchase Order Amendment* and 5.2 *Review & Action Purchase Order Amendment* are removed, with topic 5's Topic Overview, their roles-matrix rows and Contents entries, the PO amendment rows of the approval table and its two PO amendment bullets. Topic 4, the topic 5 PROCESS COMPLETE row and P2P Approval Workflow Rules link to [360 Purchase Order Amendments and Maintenance](../360-purchase-order-amendments-and-maintenance/) on the Training Hub. Topic 5 keeps its own procedure. | PG Admin, 14 December 2026: 340 v3.5 and 360 v0.1 go to the SME and BPO together and are signed off together, so the task would otherwise be in both drafts (2.1). The PG Admin put a 360 placeholder on the Training Hub, so the link is fixed (3.5). The published v2.4 keeps 5.1 and 5.2 until both are signed off. |

---

## 3. Items (`G340`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Route** says how the item is closed: a question to the SME (with its round and number), a source, a screen check, or a decision.

| ID | Item to confirm | Location | Priority | Route | Status |
|---|---|---|---|---|---|
| G340-01 | When Site = RLPO is used, and the PO email wording that follows from it. | Topic 2 > 2.4 > step 14; also 2.3 step 6, topic 4, Part 1 > Key concepts > P2P Correspondence and Reverse-Logic Purchase Requisitions | B | SME, round 1, **Q01** | Open |
| G340-02 | The requisition name format, and what the RLPO purpose code stands for. | Topic 2 > 2.1 > step 5; 2.4 step 5 | B | SME, round 1, **Q02** | Open |
| G340-03 | Whether approval is cumulative (L1 for every PR), and whether limits are "above" or "from". | Part 1 > Key concepts > P2P Approval Workflow Rules; 2.3 step 5 | B | Closed (14 December 2026) by the *D365 Financial Approval Levels* page of the approval thresholds list: approval is cumulative, and the limits are "more than" USD 25,000 and USD 100,000, as the guide says. | Closed |
| G340-04 | When D365 auto-rejects a PR, and the status a rejected PR shows. | Part 1 > Key concepts > Approval Workflow Notification Rules; Purchase Requisition Status; 2.3 step 6 | B | SME, round 1, **Q03** | Open |
| G340-05 | Who can request a change on a PO. | Was Topic 5 > 5.1 > step 6 | B | Moved to 360 (decision 21): asked as **G360-01**, 360 round 1, Q05 | Closed |
| G340-06 | Whether the PO currency can be changed, against the note that FX changes happen only at invoice. | Was Topic 5 > 5.1 > description | B | Moved to 360 (decision 21): asked as **G360-02**, 360 round 1, Q06 | Closed |
| G340-07 | Reassign and recall for another user: live in Production; P2P Shared Services = Procurement Shared Services (SS); a recalled PR returns to Draft. | Topic 3 > 3.2 > step 9; 3.2 step 13; 3.3 | B | SME, round 1, **Q04** | Open |
| G340-08 | Buffer as a separate line, or inside the commitment line. | Part 1 > Key concepts > Buffer Lines; 2.4 step 13 | B | SME, round 1, **Q05** | Open |
| G340-09 | Part 3 > Purchase Order Lines by Item Report: the published path reads *Enquiries and reports*; the other reports read *Inquiries and reports*. | Part 3 > Purchase Order Lines by Item Report | N | Screen check by the PG owner | Open |
| G340-10 | Links to the *D365 Cost Centers, Financial Approvers and approval hierarchy*, the *D365 Procurement categories taxonomy* and the *D365 Financial Dimension Decision Support Tool*. | Topic 2 > 2.1 > step 14 | B | PG owner (3.5) | Closed (14 December 2026): the two lists are linked; the decision tool is not referenced (decision 19). |
| G340-11 | Tax invoice matching on a PO line: its values, when each is used, and why a line is changed. For the proposed PO amendments guide. | Not in v3.5 (SOP *Amending Invoice Matching on a PO*, step 6) | B (for that guide) | Moved to 360 (decision 21): asked as **G360-03**, 360 round 1, Q07 | Closed |
| G340-12 | PO-exempt vendors set to Cost invoice in OCR: the process, its approval, and the link to the exemption list. For 310 Vendor Invoices, whose policy is confirmed with the P2P BPO. | Not in 340 (310 Vendor Invoices > Part 1 > Key concepts) | B (for 310) | SME, round 1, **Q06**; P2P BPO with the 310 update | Open |

---

## 4. Question rounds

Each round is kept on the [PG Builder Board](https://claude.ai/artifact/5GPzzPrEYyUSAn12EBgWLf), opened from the card's questions link (8.1). This section lists each round's questions and the route of every open item not asked (8.6).

### Round 1 (drafted 14 December 2026; sent 14 December 2026) — to Nicholas Barnes, ADO 17890

The SME asked for every question to name the exact place in the guide and in his SOP. Places are in **v3.5**. The approval-levels question was closed by the approval thresholds list before sending, and the questions renumbered. On 14 December 2026, before sending, the PO change questions (who can request a change, currency, tax invoice matching) moved to the 360 round with 5.1 and 5.2 (decision 21), and the round was renumbered again: old Q06, Q07 and Q09 are now Q04, Q05 and Q06.

| Q | Item | Question |
|---|---|---|
| Q01 | G340-01 | **Site = RLPO and the automatic PO email** (Topic 2 > 2.4 > step 14). From your SOP *Suppressing the automatic PO email to a vendor* (steps 4 to 6), every line of a reverse-logic PR gets Site = RLPO, and the guide now says the approved PO is emailed to the vendor unless every line has Site = RLPO (Topic 2 > 2.3 > step 6; Topic 4 > Description; Part 1 > Key concepts > P2P Correspondence). Your SOP also allows it for "another approved scenario". Is Site = RLPO used only for reverse-logic PRs? If other cases use it, which ones, and who approves them? |
| Q02 | G340-02 | **Requisition name** (Topic 2 > 2.1 > step 5). The guide builds the name from the vendor name, a purpose code and the reference, with the codes INV, SUB, Q, RLPO, SOW and CNTR, where RLPO reads *Release Purchase Order*. Your SOP *Creating and submitting a Purchase Requisition* (step 3) uses the supplier and the document reference, for example "Dell Quote 3865628474", with no codes. Which format is current, and does RLPO stand for Release Purchase Order or Reverse-Logic Purchase Order? |
| Q03 | G340-04 | **Rejection and auto-rejection** (Part 1 > Key concepts > Approval Workflow Notification Rules). The table gives two auto-rejection rules: 5 business days after the 48-hour reminder, and 5 business days after submission. Topic 2 > 2.3 > step 6 says a rejected PR returns to Draft, while Part 1 > Key concepts > Purchase Requisition Status lists a Rejected status. When does D365 reject a PR automatically, and which status does a rejected PR show? |
| Q04 | G340-07 | **Reassigning and recalling another user's PR** (Topic 3 > 3.2 and 3.3). From your SOPs *Reassigning PR approvals* and *Recalling a PR in review for another user*, the guide adds 3.2 and 3.3 for P2P Shared Services, without naming the access role. The SOPs say the access was deployed to UAT on 23/11/2026, and the reassignment recording ends before the result (Reassigning SOP, step 8). Is the access live in Production, and does 3.2 step 13 show the result correctly? Is P2P Shared Services the same team as the guide's Procurement Shared Services (SS)? After a recall, does the PR return to Draft (Recalling SOP, *Exceptions or Notes*)? |
| Q05 | G340-08 | **Buffer line or buffer in the commitment line** (Part 1 > Key concepts > Buffer Lines; Topic 2 > 2.4 > step 13). The published 361 describes a separate buffer line, and also says the buffer "has so far been added into the overall RLPO value in the same line item". Which should the Super User or Shared Services representative do: add a buffer line, or include the buffer in the commitment Quantity? |
| Q06 | G340-12 | **PO-exempt vendors in the OCR tool** (for 310 Vendor Invoices). The *No PO No Pay Policy* (v2.0, section 3, step 1) has Accounts Payable route an invoice as a non-PO payment when the supplier is on the approved Exemption Register, and your SOP *Configuring PO exempted vendors to Cost invoice in the OCR tool* (steps 1 to 7) sets those vendors to Cost invoice in the OCR tool. 310 Vendor Invoices still says "Cost Invoice – Not in scope for the current OCR process. Ignore this type" (Part 1 > Key concepts). Is the D365_PR-PA-PO_TransExempt list on the Procurement SharePoint the policy's Exemption Register, and what is its link, so 310 can point to it? |

**Moved to the 360 round:** G340-05, G340-06, G340-11 (as G360-01 to -03; 360 Q05 to Q07, ADO 17891). **Not asked:** G340-09 (screen check, PG owner). Closed before sending: G340-03 (approval thresholds list), G340-10 (links added).

---

## 5. Versions of the guide

| Version | Date | What changed |
|---|---|---|
| 3.5 | 2026-12-14 | Before sending: 5.1 and 5.2 (PO amendments) removed and linked to 360 (decision 21); round 1 down to 6 questions. The PG Admin's edits in Word (decision 18), with the review comments restored and links to the approval thresholds and procurement categories lists; round 1 Ready (9 questions). Earlier the same day: the published v2.4 rebuilt on master template 2.4, with 361 RLPO folded in (Part 1 key concepts, 2.4, 6.2) and the Procurement Operations SOPs added: 2.1 detail and Attention information, 3.2 and 3.3. The version history restarts at 3.5 (PG Admin). Round 1 drafted. |
