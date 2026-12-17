# Validation Register: Q1001 Get D365 Help from AVA

| Field | Value |
|---|---|
| QRG (editable source) | [`CLAUDE-Q1001-Get D365 Help from AVA QRG v0.1.docx`](CLAUDE-Q1001-Get%20D365%20Help%20from%20AVA%20QRG%20v0.1.docx) |
| Markdown preview | [`QRG-Q1001-Get D365 Help from AVA-DRAFT.md`](QRG-Q1001-Get%20D365%20Help%20from%20AVA-DRAFT.md) |
| Ticket | [ADO 17934](https://dev.azure.com/wtg-finance/Atlas%20D365/_workitems/edit/17934), *QRG Creation - Q1001 - Get D365 Help from AVA* |
| Status | **Published** (17 December 2026) on the Training Hub: [QRG - Get D365 Help from AVA.pdf](https://wisetechglobal.sharepoint.com/:b:/r/sites/Atlas/Training/D365%20Quick%20Reference%20Guides/QRG%20-%20Get%20D365%20Help%20from%20AVA.pdf?d=wd5196ec99a7843f0a6bf2517912fe580&csf=1&web=1&e=kkDESU), in D365 Quick Reference Guides. Approved-source path (PG-Rules 11.6); `/final-check` at final level: 16 pass, 0 warn, 0 fail. |
| People | PG owner, SME and approver Daniel Moreira (PG Admin; SME and approver for AVA content, D-135); BPO Ken Lee (the General stream default, D-106) |
| Code | Q1001 (Assigned 2026-12-17 by the PG Admin, 100–109 High-level and general D365 guides, opened for QRGs by D-135; D-129) |
| Template | QRG master template release 1.1, portrait. Two pages. |
| Items | None blocking. 1 open, non-blocking (Q1001-02). Q1001-01 closed. No notes to the author or review comments. |
| Last updated | 2026-12-17 |

This file is the QRG's question log (PG-Rules 6.1). Item IDs are stable and never reused. Each open item that still needs an answer has one Word review comment at the place it matters most, starting with its ID (6.3).

---

## 1. Sources

| Source | What the QRG takes from it |
|---|---|
| [*QRC – Introduction to AVA (Atlas Virtual Assistant)*](sources/QRC%20-%20Introduction%20to%20AVA%20Atlas%20Virtual%20Assistant.pdf), v2.0, 21 August 2026, owner Atlas Program, written and approved by the PG Admin (11.6, D-135). Its source of truth is the AVA Detailed Design Document. | Where AVA is available (5.1); the suggested prompts and an example request (5.2); the single clarifying question (2, 4.1); what a documented answer contains (5.3); the routing table and what each agent does and does not do (3, 4, 6); the support destinations and when AVA redirects (7, 7.1, 7.2); the boundaries in Watch out (2.1, 10.1). |
| [AVA chat example](sources/AVA%20chat%20example.png), supplied by the PG Admin with the QRC | Figure 1, as a placeholder (Q1001-02). |
| The PG Admin, 17 December 2026 (chat), with a screenshot of AVA's app page in Teams | Section 01's open step stands as written; **Microsoft Teams** links to AVA's Teams app, which installs AVA and opens its page with an **Open** button (Q1001-01). The Training Hub *Install AVA* step is removed: the Teams link installs AVA. |

## 2. Drafting decisions

Editorial and drafting choices made while writing, so they are not asked (8.2).

| # | Decision | Reason |
|---|---|---|
| 1 | A QRG with one user goal, getting an answer from AVA: code **Q1001**, title *Get D365 Help from AVA*, stream General, first QRG in 100–109. | The PG Admin's decision of 17 December 2026 (D-135); 11.1, 11.5. |
| 2 | Approved-source path: no SME rounds. | The PG Admin wrote and approved the QRC and is the SME and approver for AVA content (11.6, D-135). |
| 3 | Four sections: 01 Open AVA, 02 Ask your question, 03 Who answers your question (If… \| Then…), 04 When AVA hands you on (If… \| Then…). | The order the reader uses AVA in. The QRG master template allows Field, Check and If… tables only (11.4), so the agents are routed by an If… \| Then… table. |
| 4 | The source's *D365 Finance (Atlas) Issue Form* is written **Raise a D365 support ticket**, with the BAU Support team, linked to the support form. | 4.2 and D-130: one name for the support route. |
| 5 | Left out: document control and its author (4.1), the architecture's internals, the governance table, Work IQ and web search, *TIM*, the benefits and positioning sections, and the one-page summary. | Nothing the reader acts on (build-qrg 6.5). The boundaries the reader needs are in Watch out and in section 03. |
| 6 | **Cost Centre** and **Cost Centre Code** keep the source's spelling, as the dimension names AVA's FIN agent uses. Prose is in US spelling (*summarize*, *judgement* kept as the source's term). | 2.2: labels match the source; text in US English. |
| 7 | *Business Process Owner* written in full in section 04. | The reader may not know *BPO*. |
| 8 | The example request in 02 is the source's *Find a guide* example; WIA's example (*Summarize Atlas D365 work item 12345*) is the source's, in US spelling. | 1.1. |
| 9 | Figure 1 is the PG Admin's chat example, used as a placeholder at their decision. It is a mock-up marked EXAMPLE, not a capture, and cites *PG 303 Procurement (Purchase Requisitions)*: 303 is a former code (requisitions are 340). | The PG Admin: "use the chat image for now as a placeholder and we will update it later" (Q1001-02). |
| 10 | The Atlas D365 User Support Hub is named, not linked: no link for it is in the repository's sources. | 3.5 covers guides only; the Hub is a page the reader knows from every PG's Additional Resources. |
| 11 | Section 02 > step 1 says *select one of the suggested prompts AVA shows*, without listing them: the QRC's prompts (*What is AVA?*, *Get Started* …) differ from those AVA shows in Teams (*Lets get started!* …). | The PG Admin, 17 December 2026. |
| 12 | No *ADO* or *Azure DevOps*: an existing work item is *a ticket already logged*, and Watch out says AVA *cannot log or change a ticket*. WIA's example request keeps the source's words. | The PG Admin: most D365 users do not know what ADO is. |

---

## 3. Items (`Q1001`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Route** says how the item is closed.

| ID | Item to confirm | Location | Priority | Route | Status |
|---|---|---|---|---|---|
| Q1001-01 | How to open AVA once installed. The QRC says AVA is available through Microsoft 365 Copilot and Microsoft Teams, and the Training Hub has the installer, but neither gives the steps. | Section 01 > step 1 (step 2 in the first draft) | B | PG owner (the AVA SME). | Closed 2026-12-17: the PG Admin confirmed step 2 as written; **Microsoft Teams** links to AVA's Teams app, and a Note says to click **Open** on AVA's page, from the PG Admin's screenshot. |
| Q1001-02 | Figure 1 is a placeholder: replace it with a capture of AVA in Teams or Copilot, cropped, with no person's name (3.7, 4.1). The placeholder cites the former code 303. | Section 02 > step 3 > figure 1 | N | PG owner, when a capture is available. | Open |

---

## 4. Question rounds

None: approved source (PG-Rules 11.6). The QRC was written and approved by the PG Admin, the SME and approver for AVA content.

---

## 5. Versions of the QRG

Release 1.x of the QRG template has no version history table, so versions are recorded here and on the card (11.5).

| Version | Date | What changed |
|---|---|---|
| 0.1 | 2026-12-17 | Published 17 December 2026. First draft, from the QRC v2.0. Two pages. Before it went out (the version keeps its number, 5.5): Q1001-01 closed, with the Teams link and the Open note in section 01; the Training Hub *Install AVA* step removed, as the Teams link installs AVA, and the sidebar link becomes *AVA in Microsoft Teams*; the suggested prompts are not listed, and *ADO* is not named (drafting decisions 11 and 12) (PG Admin). |
