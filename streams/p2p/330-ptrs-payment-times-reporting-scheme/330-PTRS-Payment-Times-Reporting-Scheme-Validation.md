# Validation Register: 330 PTRS (Payment Times Reporting Scheme)

| Field | Value |
|---|---|
| Guide (editable source) | [`CLAUDE-330-PTRS (Payment Times Reporting Scheme) PG v1.1.docx`](CLAUDE-330-PTRS%20%28Payment%20Times%20Reporting%20Scheme%29%20PG%20v1.1.docx) |
| Markdown preview | [`PG-330-PTRS-Payment-Times-Reporting-Scheme-DRAFT.md`](PG-330-PTRS-Payment-Times-Reporting-Scheme-DRAFT.md) |
| Ticket | ADO 13416 |
| Status | **Working draft v1.1** (2026-12-09): v1.0 converted into master template v2.0, with the BPO's review changes applied. Round 1 sent to the BPO on 9 December 2026. |
| People | PG owner Daniel Moreira; BPO Ghada Boulos (Accounts Payable Manager); approver Ghada Boulos; SME Ghada Boulos |
| Code | 330, confirmed by the PG Admin on 9 December 2026 |
| Items | 11 open (7 blocking, 4 non-blocking), 1 closed. Round 1 asks 4 (Q01–Q04); 7 wait for the report testing and config changes (5) or the PG owner (2). |
| Last updated | 2026-12-09 |

This file is the guide's question log (PG-Rules 6.1). Item IDs are stable and never reused, also after a merge. Each open item that still needs an answer has one Word review comment at the place it matters most, starting with its ID, or with its question number once asked (6.3, 8.6).

---

## 1. Sources

| Source | What the guide takes from it |
|---|---|
| `PTRS_Payment_Times_Reporting_Scheme_PG.docx`: the v1.0 draft (June 2026) the BPO reviewed, in the earlier CW template. Held outside the repository. | All process content, the screenshots, and the Payment Times Reporting Portal link. |
| The BPO's review changes, *36 PTRS PG Updates* (Teams, 4 December 2026; copied to ADO 13416): five changes, applied in v1.1. | 1.1 step 7: add 112A and 234A. 1.1: a new final step that deletes vendors with a blank VAT number or one that is not 11 digits, and vendors in groups 10, 96, 97 and 99. 1.2 step 2: save as an MS-DOS CSV. Topic 2 step 6: GEN is now DEF. Topic 2 step 12: the BPO's screenshot. |
| ADO 13416 comments (PG Admin, 2026): unblocked, P1, WAVE 2; the report testing and config changes are still in progress. | The hold on topics 3 and 4 (G330-08 to G330-11). |
| `36-PTRS Reporting v0.1-DRAFT2.docx`: the earlier local draft (board history, October 2026). Not used. | Superseded by v1.0. |

## 2. Drafting decisions

Editorial and drafting choices made while writing, so they are not asked (8.2).

| # | Decision | Reason |
|---|---|---|
| D1 | Converted v1.0 into master template v2.0: Bullet 1.2 lists, Bullet-nav navigation paths, one PG Nested Table (1.1 step 8), Action and Description rows, and page breaks before every Part, topic and subtopic. | PG-Rules 2.2, 2.3, 3.1, 3.3, 3.6. |
| D2 | Version 1.1, not 1.0: v1.0 went to the BPO for review, and her changes are the round of answers applied to it. | PG-Rules 5.5. |
| D3 | Stream is **Procure to Pay (P2P)**, not Order-to-Cash as v1.0 said. | ADO 13416 area Atlas D365\P2P\AP; numbering family 330 (Shared 300). |
| D4 | The v1.0 topic *0.1 Vendor Master Data Sanity Check* is removed, and v1.0's topic 5 becomes topic 4. | The PG owner, 9 December 2026: the check was the PG owner's own suggestion, not something the BPO asked for (G330-02). |
| D5 | "PTRS Reporting Owner", "AP Team" and "Business Approver" are written as **PTRS Owner** and **Accounts Payable Manager** (the BPO, from the stakeholder register). The person named as owner of the SmallBusiness flag is written as the Accounts Payable Manager. | PG-Rules 4.1; the role title is asked (Q01). |
| D6 | Separate *Locate* steps are merged into the action they lead to: 1.1 "Locate the exported file" into *Click Download*; 1.2 "Navigate to the SBI Tool page" into *Click Small business identification (SBI) tool*; topic 4 "Locate the SBTCP dataset" into *Check the SBTCP dataset*. | PG-Rules 3.1. |
| D7 | 1.2: the descriptions of *Click Submit* and *Open the SBI Tool results file* were swapped in v1.0, and are put back on the right rows. | Editorial. |
| D8 | Topic 2 step 5: the example dates in v1.0 (1 January or 30 June; 1 July or 31 December) are corrected to the two half-year periods, 1 January to 30 June and 1 July to 31 December. The step keeps one row for both dates, so the BPO's step numbers still match. | The PTRS processing screenshot shows 1/01/2026 to 30/06/2026. |
| D9 | Topic 2 step 6: the note "other posting profiles (Default, Intercompany loans, Prepayment) require confirmation" is shortened to "do not use another posting profile without confirmation", because DEF is now the posting profile. | The BPO's change (GEN is now DEF). |
| D10 | Topic 2: the v1.0 "Requirement / What to confirm" boxes for topics 2, 3 and 4 become the procedure's pre-requisites. | PG-Rules 3.1 (PROCESS START). |
| D11 | Topics 3 and 4 get the standard navigation pattern (Check the Entity, Modules, Statistics on invoices), taken from topic 2, because each is a standalone topic. Topic 4's blank D365 steps ("Navigate to the XXX page") are dropped: the review happens in Excel. | PG-Rules 3.1. |
| D12 | Topic 3 step 12: the format mapping is **WTG_Payment times - PTRS 2024 (AU)**, from v1.0's step and its note, and not "Payment times - PTRS 2024 (AU)" from v1.0's description. | The step and its note are the specific source. Checked in report testing (G330-12). |
| D13 | The v1.0 nested "Issue / Action" table in 1.3 (step 16) becomes a bulleted description. | PG-Rules 3.6: nested tables are Field or Option only. |
| D14 | Part 3 keeps three quick-access entries. The v1.0 table of report fields is dropped, because topic 4 step 4 lists the fields. | PG-Rules 2.4. |
| D15 | The v1.0 Keywords section is dropped. It is not in template v2.0, and it named people. | PG-Rules 2.2, 4.1. |
| D16 | The v1.0 step 12 screenshot in topic 2 (vendor names on the Statistics on invoices page) is replaced with the BPO's screenshot. The topic 2 step 7 screenshot is left out because it shows GEN, and is listed in section 6 to be captured again. The PTRS processing screenshot is cropped to remove the browser bar. | The BPO's change; PG-Rules 3.7. |

---

## 3. Items (`G330`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Route** says how the item is closed: a question to the SME (with its round and number), a source, a screen check, or a decision.

| ID | Item to confirm | Location | Priority | Route | Status |
|---|---|---|---|---|---|
| G330-01 | v1.0 calls the person who runs PTRS reporting the PTRS Owner, the PTRS Reporting Owner and the AP Team. Which role title the guide uses, and whether another role performs or approves a topic. | Part 1 > Roles and responsibilities (main); every Responsibility | B | Round 1, Q01 | Open |
| G330-02 | v1.0 topic 0.1 (Vendor Master Data Sanity Check): still needed, its placement, the highlight format and what to do with each highlighted vendor. | Was Topic 1 > 1.3 | B | Decision: removed by the PG owner, 9 December 2026, before round 1 was sent. It was the PG owner's suggestion, not a BPO ask (D4). | Closed |
| G330-03 | The 1.3 matching formula tests K2 (SmallBusiness) for a blank value before matching L2 (VATNum). Should it test L2? | Topic 1 > 1.3 > step 8 | N | PG owner: the formula is the PG owner's own; the BPO reviewed it and it worked as intended in testing, so the SME is not asked (8.2). No comment (non-blocking). | Open |
| G330-04 | The vendor groups to enter in **Vendor group**. The v1.0 screenshot showed 20;30;40;50;60;97;98;99. Are groups 10, 96, 97 and 99 (not vendors, the BPO's change to 1.1) also left out here? | Topic 2 > step 7; Part 1 > Key concepts > Vendor group exclusions | B | Round 1, Q02 | Open |
| G330-05 | The cross-company entities: v1.0 lists 100A, 101A, 173A, 229A and 238A (ADO 7700), while 1.1 step 7 lists 15 entities, including 112A and 234A. | Topic 2 > step 9 | B | Round 1, Q03 | Open |
| G330-06 | Where "the agreed PTRS working location" is, so the guide can name or link it. | Topic 1 > 1.1 > step 12 (main); 1.2 > step 2; 1.3 > step 15 | N | Round 1, Q04 | Open |
| G330-07 | v1.0 asks for the Excel list of entities and vendor groups to become a template linked from the guide. | Topic 2 > step 10 | N | PG owner: create the template and give its link (PG-Rules 3.5) | Open |
| G330-08 | v1.0 notes a discussion on statistics data not deleting, and asks to confirm the report ignores it. | Topic 2 > step 11 | B | Held: report testing and config changes | Open |
| G330-09 | Topic 3 is incomplete: the PTRS processing parameters (**Exclude credit card payments with pay…**, **Recalculate dataset**, step 8), when to use **Dataset** (step 10), the other report parameters (step 13), and what to check on the **Datasets** tab (step 17). | Topic 3 (main); steps 8, 10, 13, 17 | B | Held: report testing and config changes | Open |
| G330-10 | The RCTI validation step, once the transaction-level RCTI user story is closed. | Topic 4 > step 6 | B | Held: report testing and config changes | Open |
| G330-11 | The deployed partial-payment treatment (ADO 9361 and 10642), before the guide relies on the SBTCP rule. | Topic 4 > step 8 | B | Held: report testing and config changes | Open |
| G330-12 | Confirm the format mapping name, **WTG_Payment times - PTRS 2024 (AU)** (drafting decision D12). | Topic 3 > step 12 | N | Held: report testing and config changes; no comment (non-blocking) | Open |

---

## 4. Question rounds

Each round is kept on the [PG Builder Board](https://claude.ai/artifact/5GPzzPrEYyUSAn12EBgWLf), opened from the card's questions link (8.1). This section lists each round's questions and the route of every open item not asked (8.6).

### Round 1 (`r-330-1`): sent 9 December 2026

Sent by the PG owner to Ghada Boulos (BPO and SME) in ADO 13416, with the v1.1 review copy. Answers outstanding. Topics 3 and 4 are not asked about until the report testing and config changes are complete.

| Q | Item | Question |
|---|---|---|
| Q01 | G330-01 | Role title for the person who runs PTRS reporting (Part 1 > Roles and responsibilities) |
| Q02 | G330-04 | The vendor groups for the Vendor group filter (Topic 2 > step 7) |
| Q03 | G330-05 | The cross-company entities (Topic 2 > step 9) |
| Q04 | G330-06 | The agreed PTRS working location: share, name or link it in the guide? (Topic 1 > 1.1 > step 12) |

**Closed before round 1 was sent:** G330-02 (topic removed by the PG owner, D4). The questions were renumbered Q01–Q04 before sending.

**Not asked in round 1:** G330-03 (PG owner: the formula worked as intended in the BPO's testing); G330-07 (PG owner: the Excel template and its link); G330-08 to G330-12 (held until the report testing and config changes are complete, PG Admin, 9 December 2026).

---

## 5. Versions of the guide

| Version | Date | What changed |
|---|---|---|
| 1.0 | June 2026 | First version (outside the repository, CW template), reviewed by the BPO. |
| 1.1 | 2026-12-09 | Converted into master template v2.0 (D1 to D16). The BPO's five changes applied: 1.1 step 7 adds 112A and 234A; 1.1 steps 16 and 17 delete vendors without a valid ABN and vendors in groups 10, 96, 97 and 99; 1.2 step 2 saves as CSV (MS-DOS); topic 2 step 6 uses posting profile DEF; topic 2 step 12 uses the BPO's screenshot. Code 330 confirmed. Before round 1 was sent, the PG owner removed the invalid ABN check (v1.0 topic 0.1), and 1.4 and 1.5 became 1.3 and 1.4. |

## 6. Screenshots

| Place | Screenshot | Status |
|---|---|---|
| Topic 2 > step 6 or 7 | The **Calculate statistics** dialog with posting profile **DEF** and the confirmed vendor groups. The v1.0 screenshot shows GEN, so it is left out. | To capture after Q04 is answered |
| Topic 3 > steps 8 to 17 | PTRS processing, the PTRS report dialog and the Datasets tab, after report testing. | To capture after report testing |
