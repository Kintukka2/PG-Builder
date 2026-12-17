# Validation Register: 410 Bank Reconciliation

| Field | Value |
|---|---|
| Guide (editable source) | [`CLAUDE-410-Bank Reconciliation PG v1.4.docx`](CLAUDE-410-Bank%20Reconciliation%20PG%20v1.4.docx) |
| Markdown preview | [`PG-410-Bank Reconciliation-DRAFT.md`](PG-410-Bank%20Reconciliation-DRAFT.md) |
| Ticket | ADO 10383 (Done, 17 December 2026) |
| Status | **v1.4, published** on the Training Hub as `410-Bank Reconciliation PG.pdf` (17 December 2026, PG Admin; ADO 10383 closed). It replaces the published v1.0. v1.4 is v1.3 as approved by Ken Lee for the R2R BPOs, on master template 2.4 (decision 14). No item open. |
| People | PG owner Daniel Moreira; BPO Sarah Ge; Joe Turner; approver Ken Lee, the BPOs' nominee (stakeholder register; Maria Ruiz, on the card before, is on maternity leave); SME Robie Cochon |
| Code | 410 |
| Items | 1 item (`G410`), closed. No item is open and the guide has no review comments. |
| Last updated | 2026-12-17 |

This file is the guide's question log (PG-Rules 6.1). Item IDs are stable and never reused, also after a merge. Each open item that still needs an answer has one Word review comment at the place it matters most, starting with its ID, or with its question number once asked (6.3, 8.6).

---

## 1. Sources

| Source | What the guide takes from it |
|---|---|
| Ken Lee's review of v1.1, as Word comments ([`sources/410-Bank_Reconciliation_PG_v1.1.docx`](sources/410-Bank_Reconciliation_PG_v1.1.docx), 5 and 6 November 2026) | The review: 37 comments, each closed as listed in section 2. |
| Robie Cochon's replies to Ken in the same comments (9 November 2026) | Credit notes, the Payroll team as owner, batch journals with several vouchers, the HSBC-only BAI2 template, the standard route in 4.3, the batch number in the description. |
| Daniel Moreira's v1.2 (PG owner updates, with his replies of 25 November 2026) | The base for v1.3: about 24 of Ken's comments were already done in it, and the 5.1 **Records to include** filter steps checked in UAT. |
| Daniel Moreira's 20 July 2026 match indicator table (image in his reply to Ken) | The Yellow and Blue rows of the Match indicators table. |
| Robie Cochon's answers to Daniel's three questions on ticket 10383 (30 November 2026) | 1.3 step 3 stays (the Bank Reconciler matches direct debits from the AR file, because AR's access is not set up for it); 5.1 needs only the bank account and File number; 5.2 filters by **Company** for one entity or blank for all, with no date filter. |
| PG owner decision (10 December 2026) | 5.1: **Account** is the bank account field, as highlighted in Robie's original draft; the whole guide moves to master template 2.1. 5.2's balance fields go to Robie as round 1. |
| [D-125](../../../standards/decisions/README.md) (10 December 2026, waiting for the PG Admin's merge) | Topic 5 keeps its report procedures: running and reading a report is a Part 2 task when the process step is carried out by running it; Part 3 still lists each report. |

## 2. Drafting decisions

Editorial and drafting choices made while writing, so they are not asked (8.2).

### Ken Lee's review comments

| Comment (v1.2 id) | Place | How it closed |
|---|---|---|
| 47 | Part 1, Part Description | Already reworded in v1.2 ("reconciliation methods"). Comment removed. |
| 53, 54 | Key concepts, Cross-functional touchpoints (customer payments) | Robie: no separate journal name for AR credit notes; AR uses Correction > Credit invoicing (210). No change. |
| 57, 58 | Cross-functional touchpoints (payroll) | Robie: the Payroll team stays the owner, with a lead per region. No change. |
| 65, 66, 67 | Part 2, topic 1, Match indicators | Yellow (*Journal created, not posted*) and Blue (*Proposed settlement, confirmation required*) taken from Daniel's 20 July table, so the two rows no longer read the same. Kept as two rows, because they are two states. |
| 75, 77, 83 | 1.2 | "Journal proposal" already in v1.2. Comments removed. |
| 79, 80 | 1.2, *Review* every **Voucher** | Robie's answer written in: a proposed journal holds one voucher or a batch for different bank accounts in the same legal entity; do not post until every voucher is checked. |
| 89 to 92 | 1.2.1, *Complete* and *Post* the **Journal** | Ken asked whether the step means not posting through Transaction reconciliation. The topic now says it plainly: when TAS proposed no journal, a manual journal is prepared and posted as 402 Daily General Journal describes, then matched in 1.3; where it does not post to a subledger it can be started from Transaction reconciliation, and posting still does not match it. Daniel's replies quoting the October messages removed with the comment. |
| 96, 97 | 1.3, *Review* the **Supporting Breakdown** | Robie's comment said the AR spreadsheet reference was not needed; her 30 November answer, after checking, says the Bank Reconciler still matches direct debits using the AR file. The newer answer stands: the step is kept. |
| 101, 103, 125, 127, 129 | 1.4, 3.2 | Wording already done in v1.2. Comments removed. |
| 110, 111 | 2.1 activity summary | Robie: the template covers HSBC only; other banks' data is mapped manually. The text already says so (wording tidied). The work on a standard template is not guide content. |
| 140, 141 | 4.3 navigation | Ken and Robie: document the standard route in full; other routes only when it is clear when to choose them. No change. |
| 156, 157 | 5.1, File number | Robie: the batch payment number is in the description. Written into the Fields table. |
| 160, 161 | 5.1, filter area | Daniel added the **Records to include** > **Filter** step in v1.2 (checked in UAT). Comment removed. |
| 164 | 5.1, *Investigate* any **Difference** | The reference is now a link to 402 Daily General Journal on the Training Hub. |
| 168, 170 | 5.2, bank-currency and accounting-currency balances | Not answered by any source: item G410-01, drafted as round 1 Q01. Closed 10 December by the PG owner: step 8 replaces the accounting-currency step, which is removed with the [Q01] comment (decision 12). |
| 174 | 5.3, first step | TAS global wording, as in 1.1 (see below). |
| 178 | 5.4 screenshot | Ken asks for similar screenshots for the TAS steps: in the [screenshot register](screenshots/410-Bank%20Reconciliation-Screenshots.md), to capture on a screen share (3.7). |

### Other drafting decisions

| # | Decision | Reason |
|---|---|---|
| 1 | 5.1 Fields table: **File number** (the batch payment number, shown in the description), **Account** (the bank account the batch was paid from); **Payment specification** and **Payment bank account**: *Leave blank*. | PG owner decision, 10 December: Account is the field highlighted in Robie's original draft and the one Daniel's v1.2 used after the UAT check. Robie's 30 November screenshot showed the bank account in Payment bank account; the PG owner chose Account. |
| 2 | 5.2 Fields table: **Company** for one entity or blank for all; **Bank account** and **Bank statement** *Leave blank*; the reporting date taken out of the pre-requisites and outcomes. | Robie's 30 November answer: filter by Company or leave it blank, and no date filter is needed because the bank statement shows the date. Leaving Bank account blank follows the topic's purpose, a weekly review across bank accounts and entities. A wrong copied sentence about the SKS_EFT_Audit form (from 5.1) is removed from 5.2. |
| 3 | *Access* **D365** with the TAS global wording in every TAS route: 1.1, 4.1, 4.2, 4.4.1, 5.1, 5.2 and 5.3. | Ken (1.1 step 1, and comment 174): TAS is global and can be opened from any signed-in entity. v1.2 had it in 1.1, 4.1 and 4.4.1; v1.3 applies it to the other TAS pages too. The navigation pattern otherwise stays (3.1). |
| 4 | Topic 5 stays as procedures; Part 3 lists each report, and gains the **Date Range Summary** (5.5), which it lacked. | D-125. |
| 5 | Support route: a missing statement, missing setup, a balance that does not agree and other validation errors go to the **BAU Support team** through the **D365 issue form**; Before you begin adds that the manager requests the D365 profile. | 4.2. |
| 6 | Links to other guides: 402 Daily General Journal (Key concepts, 1.2.1 twice, 5.1) and 433 Foreign Currency Revaluation (Key concepts), by code and title, to the Training Hub files. The callout named the old 401. | 3.5. |
| 7 | Two *Locate* steps folded into the next action: the Journal batch number in 1.2, Unreconciled transactions in 5.5. | 3.1. |
| 8 | 1.2.1 ends with STEP COMPLETE and Outcomes (it is part of topic 1's sequence; it read PROCESS COMPLETE and Pre-requisites). | Template. |
| 9 | The roles matrix and Topic Overview links to 1.3 opened 1.2.1, and the 4.4.1 link opened 4.4; both now open their headings. The roles matrix and Part 3 name 5.3 as its heading does (*Run the TAS Bank Account Reconciliation Summary*). | 3.4. |
| 10 | Template 2.1 rebuild: the template's styles and lists (Bullet 1.2, Bullet-nav without ">", PG Body Text, PROCESS START/END Body), automatic topic numbers, the three nested tables in PG Nested Table (Field \| What to do), About this guide from the template, the 15 Favorites notes removed (4.3), Cross-functional touchpoints as a Heading 5, typo *Note Description* in 1.1. | 2.2, 3.3, 3.6, 4.3. |
| 11 | 2.1 *Prepare the BAI2 File* written as numbered steps, like an off-system 1.1 in the template (PG owner, 10 December): the Activity summary becomes eight steps (download, open the reconstructor, Bank Accounts, Transaction Data Drop, Run BaiGen, output details, generated files, ZIP), the reconstructor link moves from the TEMPLATE box into step 2, PROCESS START gains *Responsibility: Bank Reconciler* (roles matrix), and STEP COMPLETE gains the hand-off and *Continue to 2.2*. The PG owner added the Off-System box. 3.1 *Obtain the Bank Statement* the same way (PG owner): an Off-System box and three steps (download the listing, obtain the closing balance, keep the listing), *Responsibility: Bank Reconciler*, and the hand-off and *Continue to 3.2* in STEP COMPLETE. Wording from the Activity summaries; nothing new. Both boxes then take the template 2.2 wording and the PG Off-System Box style, naming the systems the steps already give: the bank portal and the BAI2 Reconstructor workbook in 2.1, the bank portal in 3.1 (D-126). | 1.1, 3.1, 3.4, 3.8. |
| 12 | 5.2 steps 6 to 8 name the columns of the Bank/GL statement reconciliation page: **Ending balance**, **Calculated ending balance** and **Bank balance** agree in the account's **Currency** (6); **Statement trans not matched** and **Bank transactions not cleared on statement date** are zero (7); a new step 8, *Check* the **Difference**: **Calculated GL balance** agrees with **Bank balance** and **Difference** is zero. The PG owner recaptured the filter screenshot with **View** set to All. Then the PG owner decided that step 8 replaces the accounting-currency comparison with the Trial balance (*Compare* the **Accounting-Currency Balances**), and removed that step and its [Q01] comment: *Investigate* any **Difference** is now step 9. | PG owner's screen check on UAT, 10 December (1.3): View All, AUD and EUR accounts of 104A. Columns are in each account's currency: the EUR rows' statement balance equals Bank balance and Calculated GL balance. PG owner's decision, 10 December: "step 8 replaces this step". |
| 13 | Final check (10 December, PG owner agreed): every PROCESS START now names *Responsibility: Bank Reconciler* (the roles matrix gives R for every task; 14 procedures had only Pre-requisites); 1.2 step 1's four actions become a Cases table (*If…* the column is not shown \| *Then…* the four actions; shown \| continue to step 2); the links in 1.2.1 and 4.3 read **1.3 Match Posted Transactions** and **2.3 Match and Complete the Monthly Worksheet** instead of *topic 1.3* and *topic 2.3*; 1.2.1 step 5 links 1.3; only the verb is italic in 1.3 step 8. Contents page numbers refreshed: 1.1 and 1.2 each take one more page, so 1.2 onwards moves on one or two pages (51 pages). | 3.1, 3.4, 3.6; template PROCESS START. |
| 14 | PG owner's sent copy (ADO 10383, 10 December) becomes the working file: topic 1's Description tightened and the method sentence removed (Part 1 already says it), Responsibility, Initiation and Topic Overview moved above Match indicators; the 1.2 prerequisite links **1.1 Review the Bank Statement** and drops *The user has the required journal access*; the 1.2 note is one paragraph. Then converted to master template 2.4 (17 December, PG Admin): the 19 Topic Overview rows say what the user does, with the page and controls, then an **Output:** line, from each subtopic's own steps and outcome row (D-127); the support route is *Raise a D365 support ticket* with the BAU Support team, linked to the form at its current address, in Part 1, topic 1, 1.1 step 7 and 2.2 step 16, and Additional Resources reads as the template does (D-130); the empty paragraph before *Match indicators* restored (D-132). Contents from the PG owner's Word save, with topics 4 and 5 one page later each (52 pages). The file is named v1.4, with a version history row *Approved; template 2.4 (final)* (PG Admin). | 2.2, 3.9, 4.2, 5.5; D-127, D-130, D-132. |

---

## 3. Items (`G410`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Route** says how the item is closed: a question to the SME (with its round and number), a source, a screen check, or a decision.

| ID | Item to confirm | Location | Priority | Route | Status |
|---|---|---|---|---|---|
| G410-01 | 5.2: how the user reads the Bank/GL statement reconciliation page's columns (steps 6 to 8, from the PG owner's UAT screen check: each bank account in its own **Currency**), and, for a foreign-currency account, where the balance in accounting currency is read for the Trial balance comparison, or whether step 8 replaces that step (Ken Lee, comments 168 and 170) | Topic 5 > 5.2 > steps 6 to 8 (the former step 9, *Compare* the **Accounting-Currency Balances**, is removed) | B | SME: round 1, Q01 (Robie Cochon), not sent | Closed 2026-12-10 by the PG owner's decision: step 8 (*Check* the **Difference**: **Calculated GL balance** agrees with **Bank balance**, and **Difference** is zero) replaces the accounting-currency step, which is removed with its comment. Steps 6 to 8 come from the PG owner's UAT screen check (decision 12). |

---

## 4. Question rounds

Each round is kept on the [PG Builder Board](https://claude.ai/artifact/5GPzzPrEYyUSAn12EBgWLf), opened from the card's questions link (8.1). This section lists each round's questions and the route of every open item not asked (8.6).

### Round 1 (closed without being sent, 10 December 2026): Robie Cochon, ADO 10383

| # | Question | Items |
|---|---|---|
| Q01 | 5.2 balance columns and accounting currency (Topic 5 > 5.2 > step 9; steps 6 to 8) | G410-01 |

Q01 was answered by the PG owner before the round went out (G410-01), so the round was closed and not sent. No item is open. The TAS screenshots Ken asked for are in the screenshot register, not a question.

---

## 5. Versions of the guide

| Version | Date | What changed |
|---|---|---|
| 1.0 | September 2026 | First version (published on the Training Hub). |
| 1.1 | November 2026 | Review draft: Ken Lee's review comments and Robie Cochon's replies (stored in `sources/`). |
| 1.2 | November 2026 | PG owner updates (Daniel Moreira, 25 November): about 24 of Ken's comments done, replies to the rest. |
| 1.3 | 2026-12-10 | Ken's remaining comments and Robie's 30 November answers applied (section 2); rebuilt on master template 2.1; Contents refreshed. Register, preview and screenshot register started. Round 1 (Q01) drafted. PG owner edits (Off-System box in 2.1), and 2.1 and 3.1 written as numbered steps (decision 11); 5.2 steps 6 to 9 from the PG owner's screen check, Q01 narrowed (decision 12). Off-system boxes in 2.1 and 3.1 in the template 2.2 wording and style (D-126). PG owner's decision: step 8 replaces the 5.2 accounting-currency step, which is removed with the [Q01] comment; G410-01 closed, round 1 closed without being sent; no review comments left. Final-check fixes (decision 13); Contents refreshed. Approved by Ken Lee (ADO 10383, 16 December). |
| 1.4 | 2026-12-17 | v1.3 as approved by Ken Lee (ADO 10383, 16 December) for the R2R BPOs. The PG owner's sent copy, converted to master template 2.4 (decision 14): Topic Overview Output lines (D-127), *Raise a D365 support ticket* (D-130), heading spacing (D-132); Contents refreshed (52 pages). Version history row *Approved; template 2.4 (final)*. Ready to publish. Published on the Training Hub, 17 December. |

---

## Publication readiness (2026-12-17)

v1.3 was sent for sign-off in ADO 10383 on 10 December 2026 and approved by Ken Lee on 16 December (*this version is good to be published*), as the nominee of the R2R BPOs, Sarah Ge and Joe Turner (stakeholder register). Maria Ruiz, named as approver on the card before, is on maternity leave (PG Admin, 17 December). On the PG Admin's decision (17 December), the approved copy is converted to master template 2.4 before publication: Topic Overview Output lines, the *Raise a D365 support ticket* route and the heading spacing (decision 14). The conversion adds no step, value or role: each Topic Overview row sums up its subtopic's own steps and outcome row. No item is open and the guide has no review comments. The final check passes: pg_check at final level, 16 pass, 0 warn, 0 fail. Contents refreshed (52 pages). The converted copy is named v1.4 (PG Admin). The PG Admin moved the card to Ready to publish (17 December). **Published** the same day on the Training Hub as `410-Bank Reconciliation PG.pdf`, replacing v1.0, and ADO 10383 closed (PG Admin, 17 December).

**Follow-up for the next version** (not blocking publication): none.

