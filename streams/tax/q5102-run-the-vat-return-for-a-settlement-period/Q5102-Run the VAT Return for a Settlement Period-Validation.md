# Validation Register: Q5102 Run the VAT Return for a Settlement Period

| Field | Value |
|---|---|
| QRG (editable source) | Not drafted yet: blocked (see Status). |
| Ticket | [ADO 17933](https://dev.azure.com/wtg-finance/Atlas%20D365/_workitems/edit/17933), *QRG Creation - Q5102 - Run the VAT Return for a Settlement Period* (linked 2026-12-17) |
| Status | **Blocked** (17 December 2026), at the PG Admin's decision. The report is a pilot: the Tax team reports from Power BI, the sales side takes calculated VAT instead of the actual VAT from Ntrax, and some mappings and wording are not final. Drafting starts once the VAT logic and mapping fix is in (Q5102-01). |
| People | PG owner Daniel Moreira; BPO and approver Gareth Kirkby and Eric Yuen (the Tax defaults); SME April Pei (presented the walkthrough); Ciara Brady (Tax SME) to clarify the Tax team's manual steps and review before sign-off |
| Code | Q5102 (Assigned 2026-12-17, 510–519 Indirect Tax; D-129) |
| Items | 4 open, all blocking. |
| Last updated | 2026-12-17 |

This file is the QRG's question log (PG-Rules 6.1). Item IDs are stable and never reused. Once drafted, each open item that still needs an answer has one Word review comment at the place it matters most, starting with its ID (6.3).

---

## 1. Sources

| Source | What it gives |
|---|---|
| Walkthrough part 2, presented by April Pei, with Robie Cochon, 17 December 2026 (Teams, 7 minutes): [transcript and AI recap](sources/EU_Sales_List___Process_Walkthrough__PG_Development_1.docx). The recording is in the PG owner's OneDrive (*Recordings*). | The task: Tax › Declarations › Sales tax › Report sales tax for settlement period; Monthly from 1 November; Include reverse; OK; the report downloads. The Tax team splits purchases into goods and services by hand when reporting to the tax authority. The report's status: a pilot, with the VAT logic and mappings under investigation. |
| [Copilot's notes on the recording](sources/Copilot%20notes%20on%20the%20walkthrough%20recording%2C%20part%202%20%282026-12-17%29.md), with the PG owner's [13 screenshots](sources/recording-screenshots/). AI-generated; to be checked against the screenshots (1.2, 1.3). | The labels of both dialogs (*Sales tax settlement incl. corrections*; *Electronic report parameters*), the UAT error in the Action center, the download, and the report's lines 301 to 320. |

## 2. Drafting decisions

| # | Decision | Reason |
|---|---|---|
| 1 | A QRG, code **Q5102**, title *Run the VAT Return for a Settlement Period*, family 510–519 Indirect Tax. | The PG Admin, 17 December 2026; 11.1, 11.5, D-129. |
| 2 | Blocked, not drafted: sources and screenshots stored now. | The PG Admin's decision; the report is a pilot (Q5102-01). |

---

## 3. Items (`Q5102`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Route** says how the item is closed.

| ID | Item to confirm | Priority | Route | Status |
|---|---|---|---|---|
| Q5102-01 | **Blocker.** The report takes calculated VAT on the sales side instead of the actual VAT from Ntrax, and some mappings and wording are wrong (for example, goods and services should default to services). Chris is investigating; the Tax team will revisit the report once actual VAT is used. | B | Chris's fix, then the Tax team's decision to use the report. Unblocks the card. | Open |
| Q5102-02 | The run was never seen end to end in one environment: the menu and first dialog are UAT only (where the run failed with a Format mapping error), the working run and output SIT only. Labels also differ (*Sales tax* and *VAT relief* in UAT, *GST* in SIT, linked to the Australian language setting). | B | Screen check once the fix is in, in one environment with the Production language setting (1.3). | Open |
| Q5102-03 | The Tax team's manual step: splitting lines 304–306 (and 313–314) into goods and services for the tax authority. Is it in the QRG, and how? | B | Ciara Brady (Tax SME), as the walkthrough's follow-up proposes. | Open |
| Q5102-04 | Approved-source path or SME rounds: decide once drafted, depending on whether the fixed report is shown by an approved source (11.6). | B | PG Admin. | Open |

---

## 4. Question rounds

None yet.

---

## 5. Versions of the QRG

| Version | Date | What changed |
|---|---|---|
| — | 2026-12-17 | Card created, blocked; sources stored; ADO 17933 linked. Not drafted. |
