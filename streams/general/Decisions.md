# Project Context and Decisions: D365 F&O Getting Started

| Field | Value |
|---|---|
| Topic | Shared D365 skills and finance basics for every D365 user, in every stream (O2C, P2P, R2R, Tax) |
| Guides | **D365 F&O Getting Started** (all D365 users) and **D365 Finance Basics** (finance users), both planned, no code yet (D-101, D-102). A third guide on Copilot and AI features is parked (D-104). |
| Discovery | [Discovery map](d365-fo-getting-started/Discovery-Map.md), 26 November 2026, with the research in [`discovery/`](d365-fo-getting-started/sources/) |
| Tickets | ADO [15454](https://dev.azure.com/wtg-finance/Atlas%20D365/_workitems/edit/15454) *PG Creation - D365 F&O Getting Started*; ADO [15455](https://dev.azure.com/wtg-finance/Atlas%20D365/_workitems/edit/15455) *PG Creation - D365 Finance Basics* (an older ticket from 6 July 2026, renamed; related to 15456 *WTA Creation - Finance Foundations*) |
| Roles | BPO and PG approver: Ken Lee, for both. Source: Microsoft documentation and Daniel Moreira (Getting Started); Ken Lee (Finance Basics) (D-106) |
| Board | [PG Builder Board](https://claude.ai/artifact/5GPzzPrEYyUSAn12EBgWLf): `g-d365-getting-started`, `g-d365-finance-basics`, `g-d365-ai-features` (D-105) |
| Drafts | D365 F&O Getting Started **v0.1** (27 November 2026): [Word](d365-fo-getting-started/CLAUDE-TBC-D365%20F&O%20Getting%20Started%20PG%20v0.1.docx) · [Preview](d365-fo-getting-started/PG-D365-FO-Getting-Started-DRAFT.md) · [Register](d365-fo-getting-started/D365-FO-Getting-Started-Validation.md) |
| Last updated | 2026-11-27 |

Decision IDs continue the repository sequence, so they never clash with the other logs ([AR decisions](../o2c/Decisions.md), [GL decisions](../other/Decisions.md)).

## 1. The two guides

From the [discovery map](d365-fo-getting-started/Discovery-Map.md), section 3, split under D-101:

| | D365 F&O Getting Started | D365 Finance Basics |
|---|---|---|
| Audience | All D365 users | Finance users, after Getting Started |
| Part 1 key concepts | How the guides fit; the parts of the screen; legal entities; what you can see (D-083); system messages; filter operators and query syntax; views and personalization; workflow statuses and notifications; keyboard shortcuts | Financial dimensions and the account field; journals and vouchers; periods and dates; corrections are reversals; currencies, GST, parties, number sequences, intercompany; why won't it post? |
| Part 2 topics | 1 Set Up Your D365 Session; 2 Open a Page; 3 Switch Legal Entity; 4 Work with Records; 5 Find Records with Filters; 6 Create a Personalized View; 7 Manage Saved Views and Personalizations; 8 Export Data and Work in Excel; 9 Run a Report; 10 Attach a Document; 11 Submit and Approve Workflow Items; 12 Set Up an Alert; 13 Get Help and Report a Problem | 1 Enter an Account and Financial Dimensions; 2 Work with a Journal (header and lines, validate, post, open lines in Excel); 3 Find a Posted Transaction (Voucher transactions, Transaction origin, customer and vendor transactions); 4 Reverse a Posted Entry |
| Part 3 reports | The report dialog and destinations as a reference; where background output lands | Voucher transactions, Trial balance, customer and vendor transactions, Financial reports (the 90-day expiry) |

The topic lists are proposals for drafting; the subtopics are in the discovery map, section 3. Topic 15.2 *Ask Copilot* is removed from Getting Started (D-104).

## 2. Decisions log

> The status of every decision ID (rule, record, superseded or retired) and where it went is in the [decision log](../../standards/decisions/README.md) (D-109).

| ID | Date | Decision | Rationale | Status |
|---|---|---|---|---|
| D-101 | 2026-11-26 | **The discovery becomes two guides.** *D365 F&O Getting Started* teaches the shared system skills (pages, workspaces, filtering, views, records, Excel, reports, attachments, workflow, alerts, help) to **all D365 users**. *D365 Finance Basics* teaches the finance concepts and tasks (dimensions and the account field, journals, vouchers, periods and dates, finding and reversing posted transactions) to **finance users**, with Getting Started as its prerequisite. The split follows section 1. If it does not work, the two can be consolidated later. | User (decisions 3 and 5 on the discovery map: "lets try go for 2"; "the audience will be all D365 users … then we could have a topic thats more finance focused"). Claude recommended placing the finance-focused content in the second guide rather than as a topic inside Getting Started, so the basic guide stays short for every user and the finance guide can go deeper. | Adopted |
| D-102 | 2026-11-26 | **High-level and general guides take the 100 series.** Both guides get codes in the 100 series once 460 Tangible Fixed Assets, 461 Intangible Fixed Assets and 462 Asset Leasing are approved and the legacy fixed assets documents now in 100 are retired (register: 100 is the former *Fixed Assets combined predecessor*, successor 460 / 461). Until then the guides have no code, and the register is unchanged: the family is defined and the codes allocated by the register owner when 100 is released, under the controlled-reuse rule. Working files use `TBC` in place of the code (for example `CLAUDE-TBC-D365 F&O Getting Started PG v0.1.docx`), renamed when the code is allocated. | User (decision 1) | Adopted; codes pending |
| D-103 | 2026-11-26 | **260 O2C Getting Started stays as it is.** O2C users use 260 until the new guides have been reviewed and approved; the decision on 260 is then revisited. This defers the archiving in D-098. | User (decision 2) | Adopted |
| D-104 | 2026-11-26 | **Copilot and AI features are out of both guides.** The research stays in [`discovery/D-workflow-help-copilot.md`](d365-fo-getting-started/sources/D-workflow-help-copilot.md) (Copilot sidecar, summaries on by default, Immersive Home, finance agents, licensing). If the content becomes needed, it can be a third guide; its card is parked in Blocked. | User (decision 4) | Adopted |
| D-105 | 2026-11-26 | **The cards come before the tickets.** The board gets three cards now: the two guides in Initial Ticket Created and the parked AI guide in Blocked. The user creates an ADO ticket to match each card, and Claude adds the ticket numbers when they come. This replaces D-098's "no card until it is ticketed" for these guides. | User (decision 6) | Adopted |
| D-106 | 2026-11-26 | **Ken Lee is the BPO and PG approver for high-level D365 guides.** That covers both guides here. The SMEs are a mix of people: for D365 F&O Getting Started the content comes mainly from Microsoft's documentation, with Daniel Moreira confirming it; for D365 Finance Basics Ken Lee is the SME for now, as he is likely to provide most of the finance content. The tickets are ADO 15454 (Getting Started) and 15455 (Finance Basics). | User ("Ken Lee can be the BPO and approver for any high-level D365 PG") | Adopted |
| D-135 | 2026-12-17 | **The 100 family opens for QRGs.** Quick reference guides for every D365 user that fall in no core stream take Q-codes in 100–109 (Q10NN); the first is **Q1001 Get D365 Help from AVA**, from the PG Admin's *QRC – Introduction to AVA (Atlas Virtual Assistant)* v2.0. PG codes in the family stay planned until it opens for guides (D-102). For AVA content the PG Admin is the SME and the approver, so an AVA QRG drawn from their approved QRC takes the approved-source path (PG-Rules 11.6). | User ("open 100 family, take Q1001, I approved it - i am the approver and sme for AVA related content") | Adopted |

## 3. Open items

| # | Item | Owner |
|---|---|---|
| 1 | ADO ticket for the parked AI guide, if it goes ahead (D-104) | User |
| 2 | Codes in the 100 series, when 460 to 462 are approved (D-102) | Register owner |
| 3 | The open items of Getting Started v0.1 ([register](d365-fo-getting-started/D365-FO-Getting-Started-Validation.md), section 3): the clean-session test and the configuration questions for IT | Claude (test plan), user (IT) |
