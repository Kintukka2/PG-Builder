# Validation Register: 240 Direct Debit and Credit Card Payments

| Field | Value |
|---|---|
| Guide (editable source) | [`CLAUDE-240-Direct Debit and Credit Card Payments PG v0.1.docx`](CLAUDE-240-Direct%20Debit%20and%20Credit%20Card%20Payments%20PG%20v0.1.docx) |
| Markdown preview | [`PG-240-Direct-Debit-and-Credit-Card-Payments-DRAFT.md`](PG-240-Direct-Debit-and-Credit-Card-Payments-DRAFT.md) |
| ADO | Task 16894 PG Creation - 240-Direct Debit |
| Status | v0.1 rebuilt on master template release 2.4 (17 December 2026, D-136): off hold, with the direct debit run moved in from 220 topic 6. Round 1 sent to Maria Pabalan on 18 December 2026 (ADO 16894); waiting for her answers. |
| PG owner | Daniel Moreira |
| BPO and approver | Christopher Clarke (BPO); Maria Pabalan approves as his nominee (stakeholder register, D-108) |
| SME | Maria Pabalan |
| Last updated | 2026-12-18 |
| Items | 21 guide-level items (`G240`): 13 open (10 blocking, 3 non-blocking), 8 closed |

This file is the guide's question log (D-016). Each open item that needs an answer is a Word review comment by "Validation register" (VR), starting with its ID, and with its question number once asked.

---

## 1. Sources

All in [`sources/`](sources/). The working findings, source by source, are in [`240-Source-Findings-2026-12-17.md`](sources/240-Source-Findings-2026-12-17.md).

| # | Source | What this guide takes from it |
|---|---|---|
| S1 | Direct Debit PG scope discovery, 9 November 2026: transcript and AI recap | Scope, roles, the eBanking split, failed payments, credit cards in this guide for now |
| S2 | AR Receipting training, 5 and 6 November 2026: transcripts and recaps | TAS stops an invoice being debited twice; little else on direct debit |
| S3 | AR Direct Debits training, 12 November 2026: transcript, recap and recording frames | The schedule, ad hoc requests, topic 2 (the run: proposal, checks, validation, approval, Create and send, Effective date) |
| S4 | AR Receipting - Direct Debits training, 17 November 2026: transcript, recap and screen captures | Topic 4: responses, rejections, the bank statement check, missing inbound files |
| S5 | WiseTech SKSoft Direct Debit Configuration Document v1.0, June 2026 (text; screenshots and bank identifiers left out) | Topic 1 screens and fields, methods of payment and formats, approval, Reverse posted payment |
| S6 | Direct Debit - with SKsoft v0.1 (process flow, PDF) | Topic 1 and topic 3 steps, roles, the error check |
| S7 | Copilot extraction packs (`sources/copilot/`) | AI-generated: a starting point only, every fact used was checked against S3 and S4 (rule 1.2) |

The AI recaps are wrong in places (for example the 5 November recap makes the trainee the trainer); nothing in the guide rests on a recap alone. Screenshots: [`screenshots/`](screenshots/README.md), redacted.

---

## 2. Structure

| Topic | Content in v0.1 | Main source |
|---|---|---|
| Part 1 | Agreement, schedule, ad hoc requests, methods of payment and formats, approval, statuses, kinds of failure | S1, S3, S4, S5 |
| 1. Maintain a Customer's Direct Debit Details | Procedure | S5, S6 (not shown in a recording) |
| 2.1 Create the Direct Debit Journal | Procedure | S3 |
| 2.2 Check and Validate the Journal | Procedure | S3 |
| 2.3 Submit the Journal for Approval | Procedure | S3 |
| 2.4 Send the Direct Debit File to the Bank | Procedure | S3 |
| 2.5 Run an Ad Hoc Direct Debit | Procedure | S3 |
| 3. Approve a Direct Debit Journal | Procedure | S6, S3 |
| 4.1 Check the Bank's Responses | Procedure | S4, S6 |
| 4.2 Handle a Rejected Direct Debit | Procedure, resubmission to confirm | S4 |
| 4.3 Check the Bank Statement for Bounce-backs | Procedure, manual posting to confirm | S4 |
| 4.4 Reverse a Posted Direct Debit Payment | Procedure from the configuration document | S5, S4 |
| 4.5 Report a Missing Inbound File | Procedure | S4 |
| 5. Credit Card Payments | Placeholder | S1, S3 |
| Part 3 | Reports to confirm | none |

---

## 3. Guide-level items (`G240`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Method:** **Rec** = recording. **SME** = subject-matter expert or process owner. **Dec** = project decision.

| ID | Item to confirm | Location | Priority | Method | Status |
|---|---|---|---|---|---|
| G240-01 | Title and scope: credit cards stay in this guide for now (S1). Confirm the title, or whether credit cards move to their own guide in 240-249 once they are in D365. | Part 1 > High-level process | B | Dec | Open (PG Admin) |
| G240-02 | Confirm the BPO. | Version history | B | SME | **Closed** 17 Dec: BPO Christopher Clarke, approver Maria Pabalan as his nominee, from the stakeholder register (rule 7.2) |
| G240-03 | Check topics 1 and 2.1 against the recording. | Topics 1, 2.1 | B | Rec | **Closed** 17 Dec: topic 2 is rebuilt from S3; topic 1 from S5 and S6 (no recording shows it) |
| G240-04 | Confirm the events that start these tasks. | Part 1 > Initiation | B | Rec | **Closed** 17 Dec: S3 (12th and 26th, ad hoc by 12:00), S4 (daily after 8:30) |
| G240-05 | Confirm the role names. | Part 1 > Stream | B | SME | **Closed** 17 Dec: Receipting Officer and Collections Officer (S1, S3, S4, as 220), Approver roles as 220 topic 6 |
| G240-06 | Links: the direct debit schedule for every region (likely the Direct Debit Info tab of the Daily Receipting Spreadsheet) and the latest direct debit user story in ADO. Only the AU and NZ schedule is in the sources. | Part 1 > Key concepts > Direct Debit Schedule | N | SME | Open, Q08 |
| G240-07 | eBanking record: who creates the Customer eBanking details record. S6 has the Collections Officer create it only for customers set up before direct debit was switched on; S5's text and screenshot disagree on automatic creation. | Topic 1 > step 11 | B | SME | Open, Q07 |
| G240-08 | Confirm the mid-month batch steps. | Topic 2.1 | B | Rec | **Closed** 17 Dec: S3, the monthly run on the 12th for the 14th |
| G240-09 | Credit cards: when they go live in D365 and who owns each step. At 12 November they were processed outside D365 (S3); Credit card reconciliation is not active in TAS (S5). | Topic 5 | B | SME | Open, Q09 |
| G240-10 | The DD-CPJL procedure sat in 220 topic 6 (D-091). | Topic 2 | B | Dec | **Closed** 17 Dec: D-136 moves the run into 240. 220 topic 6 becomes a link to 240 at 220's next version, tracked on 220's card |
| G240-11 | Link the references to other guides; rename with the `CLAUDE-` prefix. | Part 1; topics 4.3, 4.4 | B | Dec | **Closed** 17 Dec: 9 references linked by `pg_links.py --fix`; file renamed |
| G240-12 | Name roles, not people. | Throughout | B | Dec | **Closed** 17 Dec: the rebuild names roles only; `pg_check.py` finds no registered name |
| G240-13 | Effective date: at 12 November the Create and send direct debit page did not take the date from the journal, so a file sent without changing it is debited the same day (a 4.79m AUD file went that way). SKSoft was working on it. Is it fixed? | Topic 2 > 2.4 (Important box) | B | SME | Open, Q01 |
| G240-14 | Resubmitting or cancelling a rejected direct debit line: S4 says regenerate, approve and send, but contradicts itself and does not show it. | Topic 4 > 4.2 > step 4 | B | Rec | Open, Q02 |
| G240-15 | Posting by hand a bounce-back that did not reach Process customer settlements (S4): the journal and steps, or whether 220 2.2 covers it. | Topic 4 > 4.3 > step 9 | B | SME | Open, Q04 |
| G240-16 | Reverse posted payment: steps from S5 (one-click reversal into CPJL with DDREV, not posted automatically) and the button seen in S4. Not demonstrated; who posts and who signs off the return file. | Topic 4 > 4.4 > step 6 | B | Rec | Open, Q03 |
| G240-17 | Values: the D365 ID of the New Zealand direct debit bank account (account 46 in S3) and the Smart Freight customer group. | Topic 2 > 2.1 > step 11 | B | SME | Open, Q06 |
| G240-18 | Check customer balance = Yes: the transcript is unclear at that point (S3). | Topic 2 > 2.1 > step 13 | B | SME | Open, Q06 |
| G240-19 | A second direct debit topic in 230 Collections was to move into 240 (S1), not named. | Part 1 > Key concepts > Not in This Guide | N | Dec | Open (PG owner: check 230 at its next version) |
| G240-20 | Reports for Part 3: none is named in the sources. | Part 3 | N | SME | Open, Q10 |
| G240-21 | Ad hoc lines: S3 says enter the customer and invoice instead of a payment proposal, without showing it. | Topic 2 > 2.5 > step 7 | B | Rec | Open, Q05 |

---

## 4. Round 1 (sent 18 December 2026)

Sent to Maria Pabalan by Daniel Moreira on 18 December 2026, as a comment on ADO 16894 with the review copy; the ticket is assigned to her. Question numbers are now fixed (rule 8.6). It replaces the six questions drafted on 9 November, which the November training answered (Q01 to Q05 of that draft) or which are now Q09.

```
Q01 — Effective date (Topic 2 > 2.4)
In the 12 November training, Create and send direct debit did not take the debit date from the journal, so the guide has the user set the Effective date before Begin Processing. Is this fixed? If it is, should the step stay as a check?

Q02 — Rejected direct debit (Topic 4 > 4.2 > step 4)
The guide says a rejected line is reprocessed only with the customer's permission, or cancelled so the customer pays by EFT. Please show how to resubmit a rejected line (regenerate, approve and send) and how to cancel it.

Q03 — Reverse posted payment (Topic 4 > 4.4 > step 6)
The steps come from the SKSoft configuration document: Reverse posted payment on Direct debit file details creates a CPJL journal with DDREV, which AR reviews and posts. Please confirm the steps, when to use them, and who posts the reversal.

Q04 — Bounce-back posted by hand (Topic 4 > 4.3 > step 9)
A bounce-back that does not reach Process customer settlements is posted manually. Which journal and steps are used, or is it the manual payment journal in 220 Customer Payments 2.2?

Q05 — Ad hoc lines (Topic 2 > 2.5 > step 7)
For an ad hoc direct debit the guide enters the customer and invoice instead of running a payment proposal. Please confirm how the line is added and the invoice selected.

Q06 — Payment proposal values (Topic 2 > 2.1 > steps 11 and 13)
Please confirm the D365 ID of the New Zealand direct debit bank account (account 46; Australia is 100045BANK), the Smart Freight customer group, and that Check customer balance is set to Yes so a customer is debited once.

Q07 — eBanking record (Topic 1 > step 11)
Does the Collections Officer always create the customer's Customer eBanking details record, or is it created automatically for customers added after direct debit was switched on?

Q08 — Schedule for other regions (Part 1 > Key concepts > Direct Debit Schedule)
The guide gives the Australia and New Zealand schedule. Please share the schedule for the other regions (Hong Kong, Singapore, the UK, the US, Canada), for example the Direct Debit Info tab of the Daily Receipting Spreadsheet, and the latest direct debit user story in ADO.

Q09 — Credit cards (Topic 5)
When will credit card payments be processed in D365, and who will do each step? Should they stay in this guide or have their own?

Q10 — Reports (Part 3)
Which D365 reports do you use in direct debit work, for Part 3?
```

**Not asked:** G240-01 (PG Admin's decision, with Q09), G240-19 (PG owner, from 230).

---

## 5. Drafting decisions

- The direct debit run is in 240 (D-136); 220 topic 6 will link to it.
- Topic 3 follows the process flow (S6), with the email and chat from S3; approvers are named by role (rule 4.1), and the approver user group is not named (rule 4.2).
- The DD approval chat is in the guide: S3 makes it part of the approval, and S1 agreed it can be referenced.
- Who sends the file: the Receipting Officer, as S3 and S4 (November) show; S5 (June) said Treasury. The newer source covers the same case (rule 1.2).
- Validate with **Validate direct debit**, never Simulate posting (S3).
- Matching direct debits on the bank statement stays in 410 (Bank Reconciler); topic 4.3 is AR's check for negatives.
- Credit cards: one placeholder topic instead of four placeholder subtopics, until they are in D365.
- Screenshots: eight redacted training frames; the rest of the set stays in `screenshots/`.

---

## 6. Versions of the guide

| Version | Date | What changed |
|---|---|---|
| v0.1 | 2026-11-09 | Skeleton from the 9 November scoping meeting (D-053). |
| v0.1 | 2026-12-17 | Rebuilt on master template release 2.4 from the November training and the SKSoft configuration document (D-136), before the draft first goes out (rule 5.5). |

---

## 7. Change log

| Date | Change |
|---|---|
| 2026-11-09 | Register created with the v0.1 skeleton, built from the 9 November scoping meeting (D-053). |
| 2026-11-22 | `G240-10` added: the DD-CPJL procedure is in 220 topic 6 (D-091). `G240-11` added: 10 references to link (D-096). |
| 2026-11-23 | `G240-12` added: names to replace with roles at the next rebuild (D-099). |
| 2026-12-08 | 7 December weekly sync recorded (D-113): no push for completion while testing continued. |
| 2026-12-17 | Off hold (D-136): April Pei confirmed on ADO 16894 that direct debit has been live since the AU go-live. Sources added to `sources/`, 38 redacted screenshots to `screenshots/`. Guide rebuilt from them; the run moved in from 220 topic 6. `G240-02` to `-05`, `-08`, `-10` to `-12` closed; `G240-13` to `-21` added. Round 1 drafted (Q01 to Q10). `pg_check.py` draft: 16 pass. |
| 2026-12-18 | Round 1 sent to Maria Pabalan on ADO 16894 with the review copy (PG owner); card in Waiting for SME feedback. |
