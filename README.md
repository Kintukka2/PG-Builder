# PG-Builder

Development workspace for **Microsoft Dynamics 365 (D365) Procedure Guides (PGs)** and supporting learning content.

Each D365 task and its controls is **one topic** inside a process-level PG (D-045). Guides follow the PG numbering standards in [`standards/numbering/`](standards/numbering/) (O2C codes 200 to 299, one ten-number block per process family), and sit inside a learning architecture of modules, knowledge articles, reference guides and business rules.

> **Status lives on the [PG Builder Board](https://claude.ai/artifact/5GPzzPrEYyUSAn12EBgWLf)** (D-068): every guide in every stream, by whose turn it is, with its question rounds (D-069), weekly sync notes and the numbering register. Claude updates a guide's card in the same turn as any change to it. This README indexes the files; keep its tables and conventions current when a guide changes gate, a decision is made or a new topic starts.

---

## Current focus

| Topic | Folder | Status |
|---|---|---|
| **Accounts Receivable (AR) Collections** | [`ar-collections-learning/`](ar-collections-learning/) | Active. Every topic draft is merged into a working draft: **260 O2C Getting Started** (D-048, D-054), **220 Customer Payments v3.0**, which absorbed 221 Customer Payment Corrections (D-055), and **230 Collections v3.0** (D-052), with a 230 v2.4 draft for the split of 6.5 to 6.8 (D-051). **240 Direct Debit and Credit Card Payments** is a v0.1 skeleton, to be filled from the 11 November recording (D-053). |
| **General Ledger (GL) CW1 to D365 Migration** | [`gl-cw1-migration-learning/`](gl-cw1-migration-learning/) | Active. The **CW1 to D365 Migration - Go-Live Manual** (October 2026) is converted to the master template as a **v0.1 working draft** (D-058), with 36 items open (25 blocking). A document that is not a PG, so it has number **O-0001** in the Other series instead of a stream code (D-071, D-076). |
| **D365 F&O Getting Started** | [`d365-getting-started-learning/`](d365-getting-started-learning/) | Discovery done (26 November 2026, [map](d365-getting-started-learning/05-project-notes/Discovery-Map.md)). Two guides planned (D-101): **D365 F&O Getting Started** for all D365 users and **D365 Finance Basics** for finance users, with codes from the 100 series once 460 to 462 are approved (D-102). 260 stays as it is (D-103); Copilot and AI are parked for a possible third guide (D-104). ADO 15454 and 15455; BPO and approver Ken Lee (D-106). **D365 F&O Getting Started v0.1** drafted 27 November ([Word](d365-getting-started-learning/01-procedure-guides/CLAUDE-TBC-D365%20F%26O%20Getting%20Started%20PG%20v0.1.docx) · [Preview](d365-getting-started-learning/01-procedure-guides/PG-D365-FO-Getting-Started-DRAFT.md) · [Validation](d365-getting-started-learning/03-validation/D365-FO-Getting-Started-Validation.md)): 13 topics, 25 open blocking items; round 1 (8 questions on company rules and settings) drafted on the board; the clean-session test confirms the rest; Finance Basics not started. |
| **Bank Reconciliation (R2R)** | [`bank-reconciliation-learning/`](bank-reconciliation-learning/) | Source stored. [`410-Bank_Reconciliation_PG_v1.1.docx`](bank-reconciliation-learning/01-procedure-guides/410-Bank_Reconciliation_PG_v1.1.docx) is the v1.1 draft with Ken Lee's review comments (37, with 9 replies from Robie Cochon), stored unchanged on 25 November 2026. Daniel Moreira acts on some comments first and sends his version; Claude then reviews and updates it. |
| *Further D365 topics* | *To be added as sibling folders* | Planned |

## PG template (governs every PG)

All PGs are produced in the current master Word template and follow its companion authoring guide. Both are stored unchanged in [`templates/`](templates/):

| File | Role |
|---|---|
| [`PG_Word_Template-MASTER TEMPLATE.docx`](templates/) | Master layout. Never edit it. Use **Save As** to start each PG. |
| [`PG_Template_Authoring_Guide_v1.docx`](templates/) | Content and formatting rules, and the final checklist. |

Guide codes and file names follow the **PG numbering standards v2.2** in [`standards/numbering/`](standards/numbering/), with [`PG_Numbering_Master_Register.json`](standards/numbering/PG_Numbering_Master_Register.json) as the single allocation register (register owner Daniel Moreira; D-070). Documents that are not procedure guides get an O-number in the Other series, starting at O-0001 (D-071, D-076). Files that Claude creates or rebuilds start with `CLAUDE-` until they are published, when the prefix is removed (D-056; see [CLAUDE.md](CLAUDE.md)).

## Repository structure

```
templates/                   PG master template and authoring guide (unchanged)
board/                       The PG Builder Board page and its data model (D-068)
standards/numbering/         PG numbering standards and the master register (D-070)
standards/stakeholders/      PG stakeholder register: BPOs, reviewers and SMEs by stream (D-108)
standards/decisions/         The decision log: every decision ID, its status and where it went (D-109)
```

Each topic has its own folder with the same internal structure:

```
<topic>-learning/
  01-procedure-guides/       Topic drafts and guides: Word files (editable source) and Markdown previews
  02-screenshot-registers/   Figure-to-step mapping, timestamps, captions, callouts
  03-validation/             Validation-gap registers, test plans and logs, terminology
  04-quality-assurance/      QA checklists applied before review and publication
  05-project-notes/          Project context, source summary, decisions log
  06-reference-guides/       Reference content shared by several PGs (for example journal controls)
```

## AR Collections: guides

The plan for these four guides went to the O2C stakeholders on 2026-11-03 (D-050): Daniel Moreira confirms each guide's scope and content with Maria Pabalan, reviews run through the ADO tickets below, and each guide needs BPO sign-off. Code 260 is recorded in the numbering register (v2.0; D-070), and 221 is withdrawn (D-055, D-070). 260 is shared with the SME for review only (SME review pack v2) and does not circulate further until the BPO confirms its scope (D-048).

| Code | Guide | ADO | Gate | Topics | Files |
|---|---|---|---|---|---|
| 260 | O2C Getting Started | Task 16994 | **v0.2 working draft, with Maria Pabalan for final approval** (D-048, D-054). The master is Daniel Moreira’s v0.2 of 12 November, with the repository’s formatting rules, O2C End-user throughout and one review comment per open blocking item added (D-067, D-078): 7 guide-level items open (all blocking), 39 review comments; BPO Christopher Clarke recorded; round 1 on hold until Maria’s final review comes back | 1 Switch Legal Entity with the Selector; 2 Switch Legal Entity Using the Ledger Code; 3 Add/Remove Pages to Favorites; 4 Create a Personalized View; 5 Update a Saved View; 6 Export All Rows from a Grid | [Word PG](ar-collections-learning/01-procedure-guides/CLAUDE-260-O2C%20Getting%20Started%20PG%20v0.2.docx) · [PDF (out of date, D-066)](ar-collections-learning/01-procedure-guides/260-O2C%20Getting%20Started%20PG%20v0.2.pdf) · [Preview](ar-collections-learning/01-procedure-guides/PG-260-O2C-Getting-Started-DRAFT.md) · [Validation](ar-collections-learning/03-validation/260-O2C-Getting-Started-Validation.md) |
| 220 | Customer Payments | Task 16993 (the 221 task, now used for 220) | **v3.2 working draft** (D-055, D-092; v3.0 went to Maria Pabalan with round 1, v3.1 with round 2): v2.1 rebuilt in the master template and consolidated with 221 Customer Payment Corrections; formatting brought in line with D-059 to D-061 (D-062); Receipting Officer roles and the direct debit customer payment journal in topic 6 (D-091); 9 guide-level items open (6 blocking) and 28 review comments, one per open blocking item (D-067); round 1 (seven questions, D-085) answered by Maria Pabalan on 19 November and applied (D-091); round 2 (three questions) answered on 24 November and applied as v3.2: the bank fee is written off with 3.6, a write-off posted in error is reversed with the 3.2 steps, and 2.4 says when to paste payment lines (steps to come from Maria's recording); round 3 (one question, who writes off a bank fee) drafted on the board. Topics 2.3 and 3.1 to 3.6 are higher-risk: not used on live customer accounts until their blocking items close. v2.1 stays live until 3.0 passes its gates | 1 Handle Remittance Exceptions in ExFlow; 2 Settle Customer Payments (2.1 to 2.4, with a which-method table; 2.4 being worked on); 3 Correct Customer Payments (3.1 to 3.6); 4 Maintain Settlement Configuration (4.1 to 4.5); 5 Process Intercompany Customer Payments (being worked on); 6 Process Direct Debit Customer Payments (the DD-CPJL) | [Word PG](ar-collections-learning/01-procedure-guides/CLAUDE-220-Customer%20Payments%20PG%20v3.2.docx) · [PDF (out of date, D-064)](ar-collections-learning/01-procedure-guides/CLAUDE-220-Customer%20Payments%20PG%20v3.0.pdf) · [Preview](ar-collections-learning/01-procedure-guides/PG-220-Customer-Payments-v3.0-DRAFT.md) · [Validation](ar-collections-learning/03-validation/220-Customer-Payments-v3.0-Validation.md) |
| ~~221~~ | Customer Payment Corrections | Task 16993 | **Withdrawn** (D-055): merged into 220 v3.0, because Collections Officers do the tasks of both guides | Now 220 topics 2.3, 3.1 and 3.3 to 3.6 | v0.1 record: [Word PG](ar-collections-learning/01-procedure-guides/221-Customer%20Payment%20Corrections%20PG%20v0.1.docx) · [Preview](ar-collections-learning/01-procedure-guides/PG-221-Customer-Payment-Corrections-DRAFT.md) · [Validation](ar-collections-learning/03-validation/221-Customer-Payment-Corrections-Validation.md) |
| 230 | Collections | Task 16886 | **v2.4 draft** (D-051): the split of 6.5 to 6.8 only, now pointing to 220 v3.0, for sign-off with 220 v3.0 (D-055); 4 items open (all blocking). **v3.2 working draft** (D-052, D-092; v3.0 went to Maria Pabalan with round 1, v3.1 with round 2): rebuilt in the master template with the nine topic drafts, formatting brought in line with D-059 to D-061 (D-063); 2.7 points to 200 Customer Onboarding and Maintenance and 2.8 to 240 (D-053); Maria's round 1 answers of 19 November applied (D-093); 3 guide-level items open (2 blocking) and 62 review comments, one per open blocking item (D-067); round 2 (Q04, failed statement delivery) answered on 26 November and applied as v3.2: high-level guidance, the officer troubleshoots and fixes it (D-107); no question open. The notes to the author are removed, and **v3.2 went to Christopher Clarke and Ken Lee for sign-off on 27 November**. v2.3 stays live until each passes its gates | v3.1: 1 Start the Collections Day; 2 Monitor Customers (2.1 to 2.8); 3 Manage Customer Pools and Collection Agents; 4 Contact the Customer; 5 Record a Customer Collection Activity; 6 Manage Customer Statements; 7 Resolve the Account (7.1 to 7.4); 8 Update and Close a Customer Activity | v2.4: [Word PG](ar-collections-learning/01-procedure-guides/230-Collections%20PG%20v2.4.docx) · [PDF](ar-collections-learning/01-procedure-guides/230-Collections%20PG%20v2.4.pdf) · [Validation](ar-collections-learning/03-validation/230-Collections-v2.4-Validation.md)<br>v3.0: [Word PG](ar-collections-learning/01-procedure-guides/CLAUDE-230-Collections%20PG%20v3.2.docx) · [PDF (out of date, D-064)](ar-collections-learning/01-procedure-guides/CLAUDE-230-Collections%20PG%20v3.0.pdf) · [Preview](ar-collections-learning/01-procedure-guides/PG-230-Collections-v3.0-DRAFT.md) · [Validation](ar-collections-learning/03-validation/230-Collections-v3.0-Validation.md) |
| 240 | Direct Debit and Credit Card Payments | Task 16894 | **v0.1 skeleton** (D-053): structure agreed on 9 November; topics 1 and 2.1 carry legacy steps until Maria Pabalan's 11 November recording; other topics are placeholders. 10 guide-level items open; topic 2.1 is to become a link to 220 topic 6 (D-091). Ready for review from 16 November | 1 Maintain a Customer's Direct Debit Details; 2 Process a Direct Debit Run (2.1, 2.2); 3 Approve a Direct Debit Run; 4 Handle Direct Debit Exceptions (4.1 to 4.3); 5 Credit Card Payments (5.1 to 5.4) | [Word PG](ar-collections-learning/01-procedure-guides/240-Direct%20Debit%20and%20Credit%20Card%20Payments%20PG%20v0.1.docx) · [PDF](ar-collections-learning/01-procedure-guides/240-Direct%20Debit%20and%20Credit%20Card%20Payments%20PG%20v0.1.pdf) · [Preview](ar-collections-learning/01-procedure-guides/PG-240-Direct-Debit-and-Credit-Card-Payments-DRAFT.md) · [Validation](ar-collections-learning/03-validation/240-Direct-Debit-and-Credit-Card-Payments-Validation.md) |

## AR Collections: topic draft tracker

Backlog rank and release come from the AR development roadmap. Drafting order follows the recommended first and second drafting batches. Both batches are drafted. Each draft is a **topic draft** (D-045): the Destination column gives the guide and topic it merges into, from the [O2C PG suite plan](ar-collections-learning/05-project-notes/O2C-PG-Suite-Plan.md). Every draft is now merged into 260, 221 or 230 and **frozen** (D-048, D-052): edit the guide's Word file, and keep recording answers in the draft's register against the same IDs.

| Rank | Topic draft | Destination | Release | Draft batch | Gate | Files |
|---|---|---|---|---|---|---|
| 4 | Configure AR Collections Favorites | 260 topic 3; 230 Part 1 (both merged) | 1 | 1st (#1) | **Merged into 260 v0.1 and 230 v3.0; frozen** (v0.2): 30 open validation gaps, 16 blocking | [Word PG](ar-collections-learning/01-procedure-guides/TBC-AR%20Collections%20Favorites%20PG%20v0.2.docx) · [Preview](ar-collections-learning/01-procedure-guides/PG-AR-Configure-Collections-Favourites-DRAFT.md) · [Screenshots](ar-collections-learning/02-screenshot-registers/PG-AR-Configure-Collections-Favourites-Screenshots.md) · [Validation](ar-collections-learning/03-validation/PG-AR-Configure-Collections-Favourites-Validation.md) |
| 5 | Create and save a personalised D365 view (*AR Collections Personalized Views*) | 260 topics 4 and 5; 230 Part 1 (both merged) | 1 | 1st (#2) | **Merged into 260 v0.1 and 230 v3.0; frozen**: 29 open validation gaps, 23 blocking | [Word PG](ar-collections-learning/01-procedure-guides/TBC-AR%20Collections%20Personalized%20Views%20PG%20v0.1.docx) · [Preview](ar-collections-learning/01-procedure-guides/PG-AR-Personalized-Views-DRAFT.md) · [Screenshots](ar-collections-learning/02-screenshot-registers/PG-AR-Personalized-Views-Screenshots.md) · [Validation](ar-collections-learning/03-validation/PG-AR-Personalized-Views-Validation.md) |
| 7 | Review customer aged balances (*AR Collections Aged Balances*) | 230 topics 2.2 and 2.3 (merged) | 1 | 1st (#3) | **Merged into 230 v3.0; frozen**: 22 open validation gaps, 15 blocking | [Word PG](ar-collections-learning/01-procedure-guides/TBC-AR%20Collections%20Aged%20Balances%20PG%20v0.1.docx) · [Preview](ar-collections-learning/01-procedure-guides/PG-AR-Aged-Balances-DRAFT.md) · [Screenshots](ar-collections-learning/02-screenshot-registers/PG-AR-Aged-Balances-Screenshots.md) · [Validation](ar-collections-learning/03-validation/PG-AR-Aged-Balances-Validation.md) |
| 11 | View and download a customer invoice (*AR Collections Customer Invoices*) | 230 topic 7.1 (merged) | 2 | 1st (#4) | **Merged into 230 v3.0; frozen**: 22 open validation gaps, 14 blocking | [Word PG](ar-collections-learning/01-procedure-guides/TBC-AR%20Collections%20Customer%20Invoices%20PG%20v0.1.docx) · [Preview](ar-collections-learning/01-procedure-guides/PG-AR-Customer-Invoices-DRAFT.md) · [Screenshots](ar-collections-learning/02-screenshot-registers/PG-AR-Customer-Invoices-Screenshots.md) · [Validation](ar-collections-learning/03-validation/PG-AR-Customer-Invoices-Validation.md) |
| 17 | Export all rows from a D365 grid (*AR Collections Export to Excel*) | 260 topic 6 (merged) | 2 | 1st (#5) | **Merged into 260 v0.1; frozen**: 20 open validation gaps, 12 blocking | [Word PG](ar-collections-learning/01-procedure-guides/TBC-AR%20Collections%20Export%20to%20Excel%20PG%20v0.1.docx) · [Preview](ar-collections-learning/01-procedure-guides/PG-AR-Export-to-Excel-DRAFT.md) · [Screenshots](ar-collections-learning/02-screenshot-registers/PG-AR-Export-to-Excel-Screenshots.md) · [Validation](ar-collections-learning/03-validation/PG-AR-Export-to-Excel-Validation.md) |
| 9 | Review customer notes and activities (*AR Collections Notes and Activities*) | 230 topics 2.5 and 2.6 (merged) | 1 | 1st (#6) | **Merged into 230 v3.0; frozen**: 22 open validation gaps, 15 blocking | [Word PG](ar-collections-learning/01-procedure-guides/TBC-AR%20Collections%20Notes%20and%20Activities%20PG%20v0.1.docx) · [Preview](ar-collections-learning/01-procedure-guides/PG-AR-Notes-and-Activities-DRAFT.md) · [Screenshots](ar-collections-learning/02-screenshot-registers/PG-AR-Notes-and-Activities-Screenshots.md) · [Validation](ar-collections-learning/03-validation/PG-AR-Notes-and-Activities-Validation.md) |
| 2 | Switch between legal entities (*AR Collections Legal Entities*) | 260 topics 1 and 2 (merged) | 1 | 2nd (#1) | **Merged into 260 v0.1; frozen**: 22 open validation gaps, 13 blocking | [Word PG](ar-collections-learning/01-procedure-guides/TBC-AR%20Collections%20Legal%20Entities%20PG%20v0.1.docx) · [Preview](ar-collections-learning/01-procedure-guides/PG-AR-Legal-Entities-DRAFT.md) · [Screenshots](ar-collections-learning/02-screenshot-registers/PG-AR-Legal-Entities-Screenshots.md) · [Validation](ar-collections-learning/03-validation/PG-AR-Legal-Entities-Validation.md) |
| 3 | Navigate the Customer Credit and Collections workspace (*AR Collections Workspace*) | 230 topics 1.1 and 1.2 (merged) | 1 | 2nd (#2) | **Merged into 230 v3.0; frozen**: 22 open validation gaps, 14 blocking | [Word PG](ar-collections-learning/01-procedure-guides/TBC-AR%20Collections%20Workspace%20PG%20v0.1.docx) · [Preview](ar-collections-learning/01-procedure-guides/PG-AR-Workspace-DRAFT.md) · [Screenshots](ar-collections-learning/02-screenshot-registers/PG-AR-Workspace-Screenshots.md) · [Validation](ar-collections-learning/03-validation/PG-AR-Workspace-Validation.md) |
| 6 | Review overdue customers (*AR Collections Overdue Customers*) | 230 topics 2.1 and 4.1 (merged) | 1 | 2nd (#3) | **Merged into 230 v3.0; frozen**: 22 open validation gaps, 16 blocking | [Word PG](ar-collections-learning/01-procedure-guides/TBC-AR%20Collections%20Overdue%20Customers%20PG%20v0.1.docx) · [Preview](ar-collections-learning/01-procedure-guides/PG-AR-Overdue-Customers-DRAFT.md) · [Screenshots](ar-collections-learning/02-screenshot-registers/PG-AR-Overdue-Customers-Screenshots.md) · [Validation](ar-collections-learning/03-validation/PG-AR-Overdue-Customers-Validation.md) |
| 8 | Investigate a customer account (*AR Collections Customer Account*) | 230 topic 2.4 (merged) | 1 | 2nd (#4) | **Merged into 230 v3.0; frozen**: 24 open validation gaps, 17 blocking | [Word PG](ar-collections-learning/01-procedure-guides/TBC-AR%20Collections%20Customer%20Account%20PG%20v0.1.docx) · [Preview](ar-collections-learning/01-procedure-guides/PG-AR-Customer-Account-DRAFT.md) · [Screenshots](ar-collections-learning/02-screenshot-registers/PG-AR-Customer-Account-Screenshots.md) · [Validation](ar-collections-learning/03-validation/PG-AR-Customer-Account-Validation.md) |
| 10 | Record a collection activity (*AR Collections Collection Activities*) | 230 topic 5 (merged) | 1 | 2nd (#5) | **Merged into 230 v3.0; frozen**: 24 open validation gaps, 17 blocking | [Word PG](ar-collections-learning/01-procedure-guides/TBC-AR%20Collections%20Collection%20Activities%20PG%20v0.1.docx) · [Preview](ar-collections-learning/01-procedure-guides/PG-AR-Collection-Activities-DRAFT.md) · [Screenshots](ar-collections-learning/02-screenshot-registers/PG-AR-Collection-Activities-Screenshots.md) · [Validation](ar-collections-learning/03-validation/PG-AR-Collection-Activities-Validation.md) |
| 12 | Generate and send a customer statement (*AR Collections Statement Distribution*) | 230 topic 6.2 (merged) | 2 | 2nd (#7) | **Merged into 230 v3.0; frozen**: 25 open validation gaps, 19 blocking. Customer-facing: not tested on real customers until its control items close | [Word PG](ar-collections-learning/01-procedure-guides/TBC-AR%20Collections%20Statement%20Distribution%20PG%20v0.1.docx) · [Preview](ar-collections-learning/01-procedure-guides/PG-AR-Statement-Distribution-DRAFT.md) · [Screenshots](ar-collections-learning/02-screenshot-registers/PG-AR-Statement-Distribution-Screenshots.md) · [Validation](ar-collections-learning/03-validation/PG-AR-Statement-Distribution-Validation.md) |
| 13 | Preview and download a customer statement (*AR Collections Statement Preview*) | 230 topic 6.1 (merged) | 2 | 2nd (#6) | **Merged into 230 v3.0; frozen**: 24 open validation gaps, 16 blocking | [Word PG](ar-collections-learning/01-procedure-guides/TBC-AR%20Collections%20Statement%20Preview%20PG%20v0.1.docx) · [Preview](ar-collections-learning/01-procedure-guides/PG-AR-Statement-Preview-DRAFT.md) · [Screenshots](ar-collections-learning/02-screenshot-registers/PG-AR-Statement-Preview-Screenshots.md) · [Validation](ar-collections-learning/03-validation/PG-AR-Statement-Preview-Validation.md) |

### Part 2 drafts (Customer payment journal and transfers)

From the *AR Training D365* Part 2 update pack. These are **v0.1 SME review drafts** in the master template (decision D-041), built from AI-generated notes that are not yet checked against the Part 2 recording. They are higher-risk and are not finalised until their gaps are validated. One shared [validation register](ar-collections-learning/03-validation/Part2-CPJL-and-Transfers-Validation.md) covers all four (46 open items, 38 blocking). All four are merged into 221 v0.1 (D-048); the register stays the record for their items.

| Rank | Topic draft | Destination | Release | Gate | Files |
|---|---|---|---|---|---|
| 27 | Transfer funds between customer accounts (*AR Collections Customer Account Transfers*) | 220 topic 3.3 (merged; was 221 topic 3) | 3 (moved from 4, proposed D-036) | **Merged into 221 v0.1, now 220 v3.0 (D-055); frozen** | [Word PG](ar-collections-learning/01-procedure-guides/TBC-AR%20Collections%20Customer%20Account%20Transfers%20PG%20v0.1.docx) · [Preview](ar-collections-learning/01-procedure-guides/PG-AR-Transfer-Funds-Between-Customer-Accounts-DRAFT.md) · [Screenshots](ar-collections-learning/02-screenshot-registers/PG-AR-Transfer-Funds-Between-Customer-Accounts-Screenshots.md) |
| 33 | Transfer a parent account payment across child accounts, with partial allocation (*AR Collections Parent Payment Distribution*) | 220 topic 3.4 (merged; was 221 topic 4) | 3 | **Merged into 221 v0.1, now 220 v3.0 (D-055); frozen** | [Word PG](ar-collections-learning/01-procedure-guides/TBC-AR%20Collections%20Parent%20Payment%20Distribution%20PG%20v0.1.docx) · [Preview](ar-collections-learning/01-procedure-guides/PG-AR-Transfer-Parent-Payment-Across-Child-Accounts-DRAFT.md) · [Screenshots](ar-collections-learning/02-screenshot-registers/PG-AR-Transfer-Parent-Payment-Across-Child-Accounts-Screenshots.md) |
| 34 | Restore a written-off or overpayment amount (*AR Collections Overpayment and Write-Off Restoration*) | 220 topic 3.5 (merged; was 221 topic 5) | 3 | **Merged into 221 v0.1, now 220 v3.0 (D-055); frozen** | [Word PG](ar-collections-learning/01-procedure-guides/TBC-AR%20Collections%20Overpayment%20and%20Write-Off%20Restoration%20PG%20v0.1.docx) · [Preview](ar-collections-learning/01-procedure-guides/PG-AR-Restore-Written-Off-Overpayment-DRAFT.md) · [Screenshots](ar-collections-learning/02-screenshot-registers/PG-AR-Restore-Written-Off-Overpayment-Screenshots.md) |
| 35 | Customer Payment Journal (CPJL) controls reference, including Simulate Posting (*AR Collections Customer Payment Journal Controls*) | 220 Part 1 Key concepts (merged; was 221) | 3 | **Merged into 221 v0.1, now 220 v3.0 (D-055); frozen** | [Word reference](ar-collections-learning/06-reference-guides/TBC-AR%20Collections%20Customer%20Payment%20Journal%20Controls%20Reference%20v0.1.docx) · [Preview](ar-collections-learning/06-reference-guides/REF-AR-Customer-Payment-Journal-Controls-DRAFT.md) |
| 36 | Customer Pools | 230 topic 3 (legacy topic) | 4 | **Validation backlog only**: no PG (D-035) | [Register](ar-collections-learning/03-validation/Customer-Pools-Validation.md) |

Shared AR resources:

- [O2C PG suite plan](ar-collections-learning/05-project-notes/O2C-PG-Suite-Plan.md): one task per topic; the destination guide and topic for every draft and backlog rank; proposed codes 221 (withdrawn, D-055) and 260 (D-045, D-046); proposed 240 scope (D-049)
- [Project context and decisions](ar-collections-learning/05-project-notes/Project-Context-and-Decisions.md)
- [PG content QA checklist](ar-collections-learning/04-quality-assurance/PG-Content-QA-Checklist.md)
- [Clean-session D365 test plan](ar-collections-learning/03-validation/Clean-Session-Test-Plan.md) and its [results log](ar-collections-learning/03-validation/Clean-Session-Test-Log.xlsx): one session that tests 148 validation items across all 13 guides
- [SME question pack](ar-collections-learning/03-validation/SME-Question-Pack.md) and its [response sheet](ar-collections-learning/03-validation/SME-Question-Pack-Responses.xlsx): 31 questions that answer the 191 open items needing an SME, a recording or a project decision. 11 questions (46 items) carry a legacy PG proposal to confirm
- [SME question pack, Part 2 supplement](ar-collections-learning/03-validation/SME-Question-Pack-Part2-Supplement.md) and its [response sheet](ar-collections-learning/03-validation/SME-Question-Pack-Part2-Responses.xlsx): 27 questions that answer the 50 open Part 2 and Customer Pools items (42 blocking). 11 questions (16 items) carry a legacy PG proposal to confirm
- [Legacy O2C PG cross-comparison](ar-collections-learning/03-validation/Legacy-O2C-PG-Cross-Comparison.md): what the five legacy O2C procedure guides cover compared with the drafts, and which open items they help answer (184 of 364, 92 strong). Reference evidence only (D-044).

## GL CW1 to D365 Migration: guide

The *CW1 to D365 Migration - Go-Live Manual* (version date October 2026, owner Maria Florencia Ruiz) is converted to the master template at the user's request (D-058). The manual has no version number and still holds six `[Confirm]` notes, so its content is reference evidence until the SME and a clean-session test confirm it. It is not a procedure guide, so it has number **O-0001** in the Other series instead of a stream code (D-071, D-076; `CM-01` closed). If it becomes a procedure guide in a stream, it gets a code in that series (the draft proposes Record-to-Report, `CM-03`).

| Code | Guide | Gate | Topics | Files |
|---|---|---|---|---|
| O-0001 | CW1 to D365 Migration (Other series, D-071, D-076) | **v0.1 working draft** (D-058): the manual rebuilt in the master template; 32 guide-level items open (24 blocking) and 32 Word review comments, one per open blocking item (D-067); round 1 (ten questions, D-085, D-090) ready on the board; `CM-01` closed by the O-number (D-071, D-076). The manual does not yet cover the OB upload, the subledger uploads, the SPE journal or the D365 steps for the adjustment journals | 1 Map the CW1 Ledger to TM1; 2 Analyze the CW1 Closing Trial Balance; 3 Prepare the Breakdown Files; 4 Prepare the Opening Balance File (4.1 to 4.3); 5 Reverse the Balances in CW1 (5.1 to 5.5); 6 Upload the SPE Balances at Historical Rates (6.1 to 6.3); 7 Book the Post-Upload Adjustment Journals; 8 Check the D365 Trial Balance After Go-Live (8.1 to 8.6); 9 Complete the Pre Go-Live Checklist; Part 3: 3 reports | [Word PG](gl-cw1-migration-learning/01-procedure-guides/CLAUDE-O-0001-CW1%20to%20D365%20Migration%20PG%20v0.1.docx) · [PDF (out of date, D-071)](gl-cw1-migration-learning/01-procedure-guides/CLAUDE-TBC-CW1%20to%20D365%20Migration%20PG%20v0.1.pdf) · [Preview](gl-cw1-migration-learning/01-procedure-guides/PG-CW1-to-D365-Migration-v0.1-DRAFT.md) · [Validation](gl-cw1-migration-learning/03-validation/CW1-to-D365-Migration-v0.1-Validation.md) · [Decisions](gl-cw1-migration-learning/05-project-notes/Project-Context-and-Decisions.md) |

## Development gates

Every topic moves through these gates. A guide version is published only when every topic in it has passed them:

`Identified → Source reviewed → Gap validated → Drafted → System tested → SME validated → Process-owner approved → Published`

Higher-risk topics (settlement, write-offs, customer maintenance, exclusions, payment terms, account transfers) are **not finalised** until their listed gaps are validated.

## Working conventions

**Format**

- Every guide is a Save As copy of the master template, completed according to the authoring guide.
- Each task is one topic. Topic drafts merge into their destination guide, and a task never appears in two guides; other guides link to it (D-045).
- The Word file is the editable source.
- Claude delivers the Word file only; the user makes the PDFs (D-064). Claude merges only pull requests that change the author's own guide files; changes to the rules, standards, templates, tools or the board wait for the owner (D-109). See [CLAUDE.md](CLAUDE.md).
- Key concepts use the form their content needs: a table with any number of columns, paragraphs, or a bulleted or numbered list (D-059; see [CLAUDE.md](CLAUDE.md)).
- Notes to the author in a draft (gaps, "to be confirmed") use the template's `ACTION: REVIEW REQUIREMENT` style and are removed before publication (D-060; see [CLAUDE.md](CLAUDE.md)).
- A Markdown preview sits beside it for review on GitHub. Update the preview after the Word file changes.

**Evidence**

- The supplied source documents are the source of truth for process content.
- No D365 step, label, business rule, approval, owner, role or system behavior is invented.
- Every unconfirmed item gets a stable ID (`VG-01` …) in its topic draft's validation register, which serves as the question log. IDs stay stable after a merge: the destination guide's log keeps the draft name with each ID (for example *Aged Balances VG-03*). Items that belong to a whole guide get the guide's prefix (`G260-01`, `G221-01`).
- Each one that affects the text is also a Word review comment on that text.

**Procedure writing (from the template)**

- Action | Description rows, one action per row.
- *Italic* verb; **bold** UI labels and business objects.
- Bulleted lists in body text use the **Bullet 1.2** style, and links to a topic include its number in the link text (**1. Title**, **4.1 Title**) (D-061; see [CLAUDE.md](CLAUDE.md)).
- PROCESS START, STEP COMPLETE and PROCESS COMPLETE boundary rows.
- The standard navigation pattern (*Check* the **Entity** → *Click* **Modules**).

**Files**

- Guides are named `NNN-Guide Title PG vX.docx` (working Word file) and `NNN-Guide Title PG.pdf` (published), with `NNN` from the [numbering register](standards/numbering/PG_Numbering_Master_Register.json) (D-070). Documents in the Other series use `O-NNNN` in place of `NNN` (D-071, D-076). Topic drafts keep their `TBC-` working names until they merge.
- Companion Markdown files keep their `PG-<Area>-<Task-Name>` names; a guide's preview is `PG-NNN-<Guide-Title>-DRAFT.md`.

**Screenshots**

- Optional, and used only where they add context.
- Never left as placeholders in the Word PG.
- Mapped in the screenshot register, captured in a clean D365 session, with customer data masked.

**Language**

- PG text uses English (United States), as the template requires.
- UI labels match the D365 screen exactly.
- Internal working notes may use UK/AU spelling.

## Source material

Source documents for each topic are held outside this repository and are not modified. They are listed in each topic's `05-project-notes/Project-Context-and-Decisions.md`.
