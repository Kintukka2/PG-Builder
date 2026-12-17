# Validation Register: Q5101 Run the EU Sales List

| Field | Value |
|---|---|
| QRG (editable source) | [`CLAUDE-Q5101-Run the EU Sales List QRG v0.1.docx`](CLAUDE-Q5101-Run%20the%20EU%20Sales%20List%20QRG%20v0.1.docx) |
| Markdown preview | [`QRG-Q5101-Run the EU Sales List-DRAFT.md`](QRG-Q5101-Run%20the%20EU%20Sales%20List-DRAFT.md) |
| Ticket | ADO 17871, *QRG Creation - Q5101 - Run the EU Sales List* (renamed by the PG Admin), for user story 15371 |
| Status | **Working draft v0.1** (17 December 2026). Approved-source path (PG-Rules 11.6): no SME rounds; next is the PG owner's `/final-check`. |
| People | PG owner Daniel Moreira; BPO and approver Gareth Kirkby and Eric Yuen (the Tax defaults); SME April Pei |
| Code | Q5101 (Assigned 2026-12-17 by the PG Admin, 510–519 Indirect Tax; D-129) |
| Template | QRG master template release 1.1, portrait. Four pages. |
| Items | 2 open, both blocking (Q5101-01, Q5101-02), each with its note to the author and review comment. 2 non-blocking (Q5101-03, Q5101-04). |
| Last updated | 2026-12-17 |

This file is the QRG's question log (PG-Rules 6.1). Item IDs are stable and never reused. Each open item that still needs an answer has one Word review comment at the place it matters most, starting with its ID (6.3).

---

## 1. Sources

| Source | What the QRG takes from it |
|---|---|
| Walkthrough presented by April Pei (Tax SME), with Robie Cochon, 17 December 2026 (Teams, 19 minutes): [transcript and AI recap](sources/EU_Sales_List___Process_Walkthrough__PG_Development.docx). The PG Admin approved it as the source (11.6). The recording is in the PG owner's OneDrive (*Recordings*). | The process and its order: Transfer with Item and Service, Reporting for the month with a file and a report, the batch option for large volumes, opening the Excel file, column C, the two mappings and where they are, the timing rule for mappings, and who maintains them (the Tax team, or the BAU team). |
| [Copilot's notes on the recording](sources/Copilot%20notes%20on%20the%20walkthrough%20recording%20%282026-12-17%29.md), with the PG owner's 17 cropped screenshots (customer data, names and photos blurred). AI-generated, so each label used was checked against the screenshots (1.2, 1.3). | Every screen label, the menu paths and the field values. Three corrections to the transcript: the legal entity is **234A**, not 348; the path has no **Sales tax** level; the Transfer pane has four reporting types (Item, Service, Investment, Not assigned) and no triangulation. Also the pop-up block and its fix, the two downloads, Protected View, the NOR warning and its blank code (Q5101-02), and the December line that is not in the November file. |
| User story 15371, *EU Sales List (recapitulative statement / yhteenvetoilmoitus)* | Purpose only: what the list reports. |

Screenshots: seven, cropped from the screenshots above to the controls the steps use (`screenshots/fig2` to `fig8`).

## 2. Drafting decisions

Editorial and drafting choices made while writing, so they are not asked (8.2).

| # | Decision | Reason |
|---|---|---|
| 1 | A QRG, not a PG: one user goal (run the list for a month), code **Q5101**, title *Run the EU Sales List*, first QRG in 510–519 Indirect Tax. | The PG Admin's decision of 17 December 2026; 11.1, 11.5, D-129. |
| 2 | Approved-source path: no SME rounds. What the source shows is written as shown, and what it does not settle is an item for the PG owner. | 11.6; the PG Admin's decision. |
| 3 | Five sections: 01 Open, 02 Transfer, 03 Generate the file, 04 Check (Check \| Confirm table), 05 Fix a blank code or a missing transaction. | The walkthrough's own order; the SME asked for the mapping checks "so the team can quickly troubleshoot". |
| 4 | Item and Service only on Transfer, with Investment and Not assigned left at No, and the Date fields blank. | As shown on screen. The SME said there was "no harm in just taking everything"; the QRG keeps what she did. The screenshots show the Reporting dates select the month: the 14 December line was transferred but is not in the November file. |
| 5 | Reporting period **Monthly**; **Quarterly** exists in the dropdown but is not mentioned. | As shown; the walkthrough and user story are monthly. |
| 6 | The legal entity is an example (**234A** for Finland), and Who says the list is live for Finland only. | Other EU entities will use the same page when they go live (the SME); Q5101-04. |
| 7 | The example file name is **November-file**, as on screen, not the transcript's "November EU sales". | Screen evidence (1.3). |
| 8 | The pop-up block is a Cases row at **OK**, with the browser's exact options; the browser prompt is a figure. The D365 address is not written out. | Seen in the recording; the UAT address would mislead in Production. |
| 9 | Batch processing is a Note: **Batch processing** **Yes** with a **Task description**. Recurrence and batch groups are left out. | The SME and the PG owner in the walkthrough; the screen labels from the recording. |
| 10 | Section 05 checks the mappings; correcting one is *correct it, or ask the BAU Support team* with the support ticket link. No edit steps. | The SME: the Tax team can maintain the mappings or ask the BAU team. The edit was not shown, so the QRG does not describe it (1.1). |
| 11 | The VAT return, submission of the file, and multi-entity runs are left out. | The SME: the EU sales list is complete once the file is produced; multi-entity runs were not investigated. |
| 12 | No security role; Who is the Tax team. The UAT role problem in the walkthrough is not mentioned. | 4.2. |
| 13 | No related guide in Links: the umbrella 500 Tax does not cover the EU sales list as far as the sources show, and the QRG does not depend on a PG (11.1). | 11.3. |
| 14 | Figure 1 (the menu path) left out so page 1 holds sections 01 and 02. | 11.2: as short as the task allows. |

---

## 3. Items (`Q5101`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Route** says how the item is closed.

| ID | Item to confirm | Location | Priority | Route | Status |
|---|---|---|---|---|---|
| Q5101-01 | File naming convention for the file and the report. The walkthrough used *November-file*; the SME said the convention is the Tax team's. | Section 03 > step 2 > File name (ACTION note and review comment) | B | PG owner, with the Tax team (BPO Eric Yuen). | Open |
| Q5101-02 | Lines for a country outside the EU. In the recording a NOR (Norway) transaction was transferred with List code *EU trade*, D365 warned *Country/Region NOR is not established as an EU member state*, and line 3 of the file has no Country/region code. What does the user do with such a line before the file is used? | Section 04 > Warnings (ACTION note and review comment) | B | PG owner, with the SME or the Tax team. | Open |
| Q5101-03 | A transaction created before its country was mapped is not picked up later. The QRG warns about it (Watch out), but no source says how to get such a transaction reported. | Sidebar > Watch out; Section 05 > step 6 | N | PG owner, if the Tax team needs it. | Open |
| Q5101-04 | Other EU legal entities: only Finland is live. Differences for other countries are to be checked before the QRG says it covers them (ticket 17871's acceptance criteria). | Sidebar > Who | N | When the next EU legal entity goes live. | Open |

---

## 4. Question rounds

None: approved source (PG-Rules 11.6). The walkthrough was presented by the Tax SME and approved by the PG Admin as the source, so the QRG has no SME rounds.

---

## 5. Versions of the QRG

Release 1.x of the QRG template has no version history table, so versions are recorded here and on the card (11.5).

| Version | Date | What changed |
|---|---|---|
| 0.1 | 2026-12-17 | First draft, from the 17 December walkthrough and the recording's screenshots. Four pages. |
