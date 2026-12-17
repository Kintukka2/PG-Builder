# Validation Register: 510 EU Sales List

| Field | Value |
|---|---|
| Guide (editable source) | [`CLAUDE-510-EU Sales List PG v0.1.docx`](CLAUDE-510-EU%20Sales%20List%20PG%20v0.1.docx) |
| Markdown preview | [`PG-510-EU-Sales-List-DRAFT.md`](PG-510-EU-Sales-List-DRAFT.md) |
| Ticket | ADO 17871 (PG Creation - EU Sales List), for user story 15371 |
| Status | **Working draft v0.1** (2026-12-17). Round 1 (6 questions to April Pei) drafted on the board, not sent. |
| People | PG owner Daniel Moreira; BPO and approver Gareth Kirkby and Eric Yuen (the Tax defaults); SME April Pei |
| Code | 510, family 510–519 Indirect Tax; confirmed by the PG Admin on 2026-12-17 |
| Items | 8 open (all blocking): 6 asked in round 1, G510-07 for the Tax team, G510-08 for the PG owner from the recording. 1 non-blocking (G510-09). |
| Last updated | 2026-12-17 |

This file is the guide's question log (PG-Rules 6.1). Item IDs are stable and never reused, also after a merge. Each open item that still needs an answer has one Word review comment at the place it matters most, starting with its ID, or with its question number once asked (6.3, 8.6).

---

## 1. Sources

| Source | What the guide takes from it |
|---|---|
| Walkthrough with April Pei, with Robie Cochon, 17 December 2026 (Teams, 19 minutes): [transcript and AI recap](sources/EU_Sales_List___Process_Walkthrough__PG_Development.docx); the recording is in the PG owner's OneDrive (*Recordings*, 80 MB) | The whole process: the Finland legal entity (348), the navigation, Transfer (Item and Service, date blank), Reporting (month, Monthly, Generate file, file name, Generate report), the batch option, the pop-up block, the Excel output and column C, the two mappings and where they are, the timing rule for mappings, ownership of the setup, the VAT return as a separate report, multi-entity runs not investigated. The AI recap is checked against the transcript (1.2). |
| User story 15371, *EU Sales List (recapitulative statement / yhteenvetoilmoitus)*, as captured in the PG owner's screenshots and AVA's summary of 10 December 2026 | Purpose: intra-community goods and services, reverse-charge services and triangulation, by customer VAT number and country; review, approval and submission by the 20th of the following month; reconciliation to the VAT return; goods and services reported separately; VAT IDs through Registration IDs. Used for the purpose and the questions, not for steps. |
| PG ticket 17871, *PG Creation - EU Sales List* | Topics to cover and acceptance criteria. Its navigation (*Tax > Declarations > Foreign Trade > EU Sales List*) is replaced by the walkthrough's, which adds **Sales tax** (D3). |

Screenshots: none in v0.1. The PG owner took screenshots during the walkthrough; they go in with G510-08.

## 2. Drafting decisions

Editorial and drafting choices made while writing, so they are not asked (8.2).

| # | Decision | Reason |
|---|---|---|
| D1 | The guide ends when the EU sales list file is produced and checked. What the Tax team does with the file (review, approval, submission) is not described. | The SME: "For the EU sales list, this is it … the tax team will just take this and do what they need to do." |
| D2 | The VAT return is out of this guide's scope; Part 1 mentions reconciliation to it as the list's purpose only. | The SME: the VAT return is another report, and the EU sales list is complete without it. The recap's follow-up (decide whether to include it) is the PG owner's; this decision closes it unless the PG owner reopens it. |
| D3 | Navigation is *Tax > Declarations > Sales tax > Foreign trade > EU sales list*, from the walkthrough, not the ticket's shorter path. | The walkthrough is the newer source and was read from the screen (1.2). |
| D4 | Two topics: 1 Prepare the EU Sales List (1.1 Transfer, 1.2 Generate the file) and 2 Troubleshoot the EU Sales List (2.1 VAT country code, 2.2 EU classification). | The SME split the process the same way and asked for the mapping checks "so the team can quickly troubleshoot". |
| D5 | Topic 2 checks the mappings; it does not set them up. | The SME: the setup is done when an entity goes live (data migration), and the Tax team does not set it up for each run. |
| D6 | Access is written as rule 4.2 (Tax module access through the manager's request for a D365 profile). The UAT role problem in the walkthrough is not in the guide. | Rule 4.2; the role problem was the PG owner's test environment. |
| D7 | Batch processing is a note: not needed for Finland's volume; for a large volume, run in the background as a named, scheduled batch job. | The SME and the PG owner in the walkthrough; the recap's follow-up. |
| D8 | The pop-up block is a case at the **OK** step: allow pop-ups and click **OK** again; the parameters are kept. | Seen in the walkthrough. |
| D9 | Multi-entity runs (raised by Robie Cochon) are out of scope. | The SME: not investigated, as only Finland is live. No decision was made. |
| D10 | The Finland legal entity is named by its code, **348**, at the *Check the Entity* step. | The SME named it so in the walkthrough. |
| D11 | Code 510, the first code in 510–519 Indirect Tax, not the umbrella 500 Tax. | The numbering register: GST/VAT procedures are in Indirect Tax, and tax-specific reports stay with their family. Proposed by `tools/pg_number.py`, confirmed by the PG Admin on 2026-12-17. |

---

## 3. Items (`G510`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Route** says how the item is closed: a question to the SME (with its round and number), a source, a screen check, or a decision.

| ID | Item to confirm | Location | Priority | Route | Status |
|---|---|---|---|---|---|
| G510-01 | Reporting types on Transfer: only Item and Service were selected, with "no harm in just taking everything". Which does the user select, and does triangulation (user story 15371) need another type? | Topic 1 > 1.1 > step 5 | B | Round 1, Q01 (April Pei) | Open |
| G510-02 | Transfer with no date takes all transactions. What happens to transactions already transferred or reported in an earlier month? | Topic 1 > 1.1 > step 7 | B | Round 1, Q02 | Open |
| G510-03 | A transaction created before its country was mapped is not picked up later. What does the user do so it is reported? | Part 1 > Key concepts > The Two Mappings (also 2.2 step 6) | B | Round 1, Q03 | Open |
| G510-04 | Correcting a mapping: does the Tax team user change it in D365 (steps needed) or raise a D365 support ticket? | Topic 2 > 2.1 > step 5 (also 2.2 step 6) | B | Round 1, Q04 | Open |
| G510-05 | Reporting period: is the EU sales list for Finland always Monthly? | Part 1 > High-level process (also 1.2 step 2) | B | Round 1, Q05 | Open |
| G510-06 | Responsibility and timing: the role that runs the list (written as *Tax team*), and the due date (user story: by the 20th of the following month). | Part 1 > Roles and responsibilities (every Responsibility) | B | Round 1, Q06 | Open |
| G510-07 | File naming convention for the EU sales list file. | Topic 1 > 1.2 > step 2 (File name) | B | The Tax team (BPO Eric Yuen), per the SME; not in April's round | Open |
| G510-08 | Screen labels as spoken in the walkthrough: the navigation path; the Transfer fields (Item, Service, the date); the Reporting fields (reporting period, Monthly, From and To date, Generate file, File name, Generate report, Records to include, Run in the background); Country region parameter; Foreign trade parameters > Country region properties; EU and domestic. Check against the recording, and add the screenshots. | Topic 1 > 1.1 > step 3 (all topics) | B | PG owner, from the 17 December recording and screenshots (1.3) | Open |
| G510-09 | Other EU countries: only Finland is live. Differences for other countries are to be identified and checked before they are added (ticket acceptance criteria). | Part 1 > High-level process (note) | N | When the next EU legal entity goes live | Open |

---

## 4. Question rounds

Each round is kept on the [PG Builder Board](https://claude.ai/artifact/5GPzzPrEYyUSAn12EBgWLf), opened from the card's questions link (8.1). This section lists each round's questions and the route of every open item not asked (8.6).

### Round 1 (`r-510-1`), to April Pei, ADO 17871: drafted 2026-12-17, not sent

| Q | Theme | Place | Item |
|---|---|---|---|
| Q01 | Reporting types on Transfer | Topic 1 > 1.1 > step 5 | G510-01 |
| Q02 | Transactions from earlier months | Topic 1 > 1.1 > step 7 | G510-02 |
| Q03 | Transactions created before the mapping | Part 1 > Key concepts > The Two Mappings | G510-03 |
| Q04 | Correcting a mapping | Topic 2 > 2.1 > step 5 | G510-04 |
| Q05 | Reporting period | Part 1 > High-level process; Topic 1 > 1.2 > step 2 | G510-05 |
| Q06 | Who runs it, and by when | Part 1 > Roles and responsibilities | G510-06 |

Not asked: G510-07 goes to the Tax team (the SME said the naming convention is theirs); G510-08 is closed by the PG owner from the recording (8.2, screen labels); G510-09 waits for the next EU go-live.

---

## 5. Versions of the guide

| Version | Date | What changed |
|---|---|---|
| 0.1 | 2026-12-17 | First draft, from the 17 December walkthrough. |
