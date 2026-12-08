# Validation Register: 240 Direct Debit and Credit Card Payments

| Field | Value |
|---|---|
| Guide (editable source) | [`240-Direct Debit and Credit Card Payments PG v0.1.docx`](240-Direct%20Debit%20and%20Credit%20Card%20Payments%20PG%20v0.1.docx) · [PDF](240-Direct%20Debit%20and%20Credit%20Card%20Payments%20PG%20v0.1.pdf) |
| Markdown preview | [`PG-240-Direct-Debit-and-Credit-Card-Payments-DRAFT.md`](PG-240-Direct-Debit-and-Credit-Card-Payments-DRAFT.md) |
| ADO | Task 16894 PG Creation - Direct Debit |
| Status | Working draft skeleton v0.1 (D-053). Draft ready for review from 16 November 2026, after Maria Pabalan's training recording of 11 November. **7 December 2026 (D-112):** direct debit is still in testing with unresolved issues, so 240 is not pushed to completion; Daniel Moreira keeps preparing the draft for Maria Pabalan, confirms the testing status with April, and reassesses once it is clear. Capacity moves to PTRS and 410 for now. |
| Last updated | 2026-12-08 |
| Items | 12 guide-level items (`G240`), all open: 11 blocking, 1 non-blocking |

This file is the guide's **question log** (D-016). Each item is a Word review comment by "Validation register" (VR). The open scoping questions and the answers from the 9 November meeting are in the doc *240 Direct Debit Scoping Questions* (https://claude.ai/artifact/SegmHCWvsPWuHYeJiLEQdo).

---

## 1. Sources

| Source | What this guide takes from it |
|---|---|
| Scoping meeting, 9 November 2026 (Teams transcript and AI notes; held outside the repository) | Scope, structure, roles, approval, failed payments, eBanking ownership, placement, credit cards, dates (D-053). |
| Maria Pabalan's training recording, 11 November 2026 (pending) | The steps for every topic; replaces the legacy steps in topics 1 and 2.1. |
| [230 Collections v2.4](../230-collections/230-Collections%20PG%20v2.4.docx), topic 2.4 (legacy, v2.1 April 2026) | Topic 1 steps, until the recording confirms them (D-044). |
| 220 Customer Payments v2.1, section 5 (legacy; held outside the repository) | Topic 2.1 steps and screenshots, until the recording confirms them (D-044). |

---

## 2. Structure (agreed 9 November)

Context first (Part 1), then short how-to topics, then exceptions; credit cards follow with their own topics and exceptions, and can move to their own guide later. Topics not ready yet stay in as placeholders marked **Being worked on**, so the structure stays stable while content is added.

| Topic | Content in v0.1 | Comes from |
|---|---|---|
| 1. Maintain a Customer's Direct Debit Details | Legacy steps, flagged | Recording, 11 November |
| 2.1 Run the Mid-Month Direct Debit Batch | Legacy steps, flagged | Recording, 11 November |
| 2.2 Run an Ad Hoc Direct Debit | Placeholder | Recording, 11 November |
| 3. Approve a Direct Debit Run | Description; placeholder procedure | Recording, 11 November |
| 4.1 Follow Up a Failed Direct Debit | Description; placeholder procedure | Recording, 11 November |
| 4.2 Fix Direct Debit Errors | Placeholder | Recording, 11 November |
| 4.3 Process a Direct Debit Reversal | Placeholder | A later session with Maria Pabalan |
| 5.1 to 5.4 Credit card topics | Placeholders | When credit card payments go live |

---

## 3. Guide-level items (`G240`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Method:** **Rec** = recording. **Test** = D365 test. **SME** = subject-matter expert or process owner. **Dec** = project decision.

| ID | Item to confirm | Location | Priority | Method | Status |
|---|---|---|---|---|---|
| G240-01 | Code 240 exists in the O2C numbering standard; the title Direct Debit and Credit Card Payments is proposed. Confirm the title, and whether credit cards stay in this guide or move to their own guide in the 240-249 family later (meeting 9 November). | Cover | B | Dec | Open |
| G240-02 | Confirm the BPO. The meeting transcript says "AP will be Chris Clarke"; the AI notes read it as Chris Clarke's role alongside the approvers. | Version history | B | SME | Open |
| G240-03 | Check topics 1 and 2.1 against the 11 November recording. Their steps come from legacy 230 Collections 2.4 (v2.1, April 2026) and 220 Customer Payments 5 (v2.1), which are reference evidence only (D-044). | Part 1 High-level process | B | Rec | Open |
| G240-04 | Confirm the events that start these tasks from the 11 November recording. | Part 1 High-level process | B | Rec | Open |
| G240-05 | Confirm the role names. The meeting called them the receiving team, collection officers and the approvers Chris and Arash; 220 Customer Payments calls the receiving role Receipting Officer. | Part 1 Stream | B | SME | Open |
| G240-06 | Add the links: Maria Pabalan's scheduling file, the latest direct debit user story in ADO (its acceptance criteria), and the 11 November training recording. Long documents go in Additional Resources or the training hub, not in this guide. | Part 1 Key concepts | N | SME | Open |
| G240-07 | Check these steps against the 11 November recording, including who creates a new eBanking record: the meeting said the receiving team adds new customers to eBanking, while the legacy steps let the Collections Officer create one. | Topic 1 | B | Rec, Test | Open |
| G240-08 | Check these steps against the 11 November recording, and confirm they describe the mid-month batch (legacy 220 5 is a general direct debit run). | Topic 2.1 | B | Rec, Test | Open |
| G240-09 | Confirm when credit card payments go live and who owns each step, and whether they stay in this guide (meeting 9 November: direct debit first). | Topic 5 | B | SME | Open |
| G240-10 | Maria Pabalan's answers to 220 round 1 (ADO 16993, 19 November 2026; D-091) put the direct debit customer payment journal (DD-CPJL) procedure in 220 Customer Payments: 220 topic 6 now holds the steps of topic 2.1 here, with the approval workflow. When 240 is next updated, replace topic 2.1 with a link to 220 topic 6 and keep `G240-08` (the recording check) with it. Two points to carry: the DD-CPJL approvers are Maria Pabalan, Arash Najafi, Chris Clarke and Zi Chen (this guide names Chris Clarke and Arash Najafi for topic 3), and the receiving team (Receipting Officers) maintains alternate names, while the only eBanking change the Collections team makes is direct debit bank details. | 2.1 Run the Mid-Month Direct Debit Batch; 3 Approve a Direct Debit Run | B | Dec | Open |
| G240-11 | Link the references to other guides to their published files on the Training Hub when this guide is next rebuilt (D-096): 10 references to 220 Customer Payments and 230 Collections (Part 1, topic 1 and topic 2.1). `tools/pg_links.py --fix` adds them; the file is renamed with the `CLAUDE-` prefix in the same change (D-056). | Part 1; topics 1 and 2.1 | B | Dec | Open |
| G240-12 | Name roles, not people, when this guide is next rebuilt (D-099): Chris Clarke is the Group Billing and Credit Manager and Arash Najafi the Collections Manager (Stream, Process, roles legend, topic 3); Maria Pabalan is the Senior Collections Specialist (Daniel Moreira, 23 November 2026) for the references to her in the scheduling file in Key concepts and the *Being worked on* notes. | Part 1; topics 3 to 5 | B | Dec | Open |

---

## 4. Change log

| Date | Change |
|---|---|
| 2026-11-09 | Register created with the v0.1 skeleton, built from the 9 November scoping meeting (D-053). |
| 2026-11-22 | `G240-10` added: the DD-CPJL procedure is now in 220 topic 6 (D-091); topic 2.1 here is to become a link to it, and the approvers and eBanking roles from Maria Pabalan's 220 answers are to be carried in. The Word file is not changed yet. LibreOffice drops the topic 2.1 table when it lays the guide out (undefined *NoteText* and *paragraph* styles): fix it when the topic is replaced. |
| 2026-11-22 | `G240-11` added: 10 references to 220 and 230 to link to the Training Hub when the guide is next rebuilt (D-096). |
| 2026-11-23 | `G240-12` added: names to replace with roles at the next rebuild (D-099). |
| 2026-11-23 | `G240-12`: Maria Pabalan's role is known, Senior Collections Specialist (D-099). The item stays open until the rebuild. |
| 2026-12-08 | 7 December weekly sync recorded (D-112): testing ongoing with unresolved issues and earlier ADO inconsistencies; no push for completion; the draft continues for Maria Pabalan; Daniel Moreira to confirm the testing status with April; reassess once it is clear. No change to the guide or its items. |
