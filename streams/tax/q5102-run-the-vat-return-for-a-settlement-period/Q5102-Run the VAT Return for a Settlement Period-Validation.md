# Validation Register: Q5102 Run the VAT Return for a Settlement Period

| Field | Value |
|---|---|
| QRG (editable source) | [`CLAUDE-Q5102-Run the VAT Return for a Settlement Period QRG v0.1.docx`](CLAUDE-Q5102-Run%20the%20VAT%20Return%20for%20a%20Settlement%20Period%20QRG%20v0.1.docx) |
| Markdown preview | [`QRG-Q5102-Run the VAT Return for a Settlement Period-DRAFT.md`](QRG-Q5102-Run%20the%20VAT%20Return%20for%20a%20Settlement%20Period-DRAFT.md) |
| Ticket | [ADO 17933](https://dev.azure.com/wtg-finance/Atlas%20D365/_workitems/edit/17933), *QRG Creation - Q5102 - Run the VAT Return for a Settlement Period* (linked 2026-12-17) |
| Status | **Blocked** (17 December 2026), at the PG Admin's decision. The report is a pilot: the Tax team reports from Power BI, the sales side takes calculated VAT instead of the actual VAT from Ntrax, and some mappings and wording are not final. v0.1 drafted with what is known (17 December 2026), at the PG owner's request; revisited once the VAT logic and mapping fix is in (Q5102-01). Path not decided yet (Q5102-04). |
| People | PG owner Daniel Moreira; BPO and approver Gareth Kirkby and Eric Yuen (the Tax defaults); SME April Pei (presented the walkthrough); Ciara Brady (Tax SME) to clarify the Tax team's manual steps and review before sign-off |
| Code | Q5102 (Assigned 2026-12-17, 510–519 Indirect Tax; D-129) |
| Template | QRG master template release 1.1, portrait. Three pages. |
| Items | 4 open, all blocking; Q5102-01 to -03 each with a note to the author and review comment, Q5102-04 for the PG Admin. |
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
| 2 | The card stays Blocked; v0.1 is drafted with what is known, to revisit once unblocked. | The PG Admin set it Blocked; the PG owner asked for the draft on 17 December 2026. |
| 3 | Labels are UAT's (*Sales tax*, *VAT relief*), where the menu and first dialog were seen; SIT's *GST* is item Q5102-02. | Only UAT shows the start of the run (1.3). |
| 4 | Four sections: 01 Open, 02 Choose the settlement period, 03 Run the report (with an If… \| Then… table for the Format mapping error, read in the Action center), 04 Open and check the return (Check \| Confirm). | The order shown in the recording. |
| 5 | Only **Include reverse** is set in the second pane; the other fields are a Note (left as they are). | As shown in both environments. |
| 6 | The Format mapping error is a case with a support ticket, not a fix. | The SME: it failed in UAT because the configuration had not passed testing; the user cannot fix it (4.2 support route). |
| 7 | The manual goods and services split is stated, with lines 304 to 306 as the example, without steps. | The SME pointed at lines 304 to 306; the steps are not in the sources (1.1); Q5102-03. |
| 8 | Watch out (sidebar and page 3): the figures are not for use while the report is a pilot. | The SME and the Tax team's position; removed when Q5102-01 closes. |
| 9 | Left out: the batch-mode help text and its setup path, the second downloaded file, the workbook opened by mistake. | Not acted on by the reader (11.1). |
| 10 | Screenshots: five, cropped to the panes from the PG owner's screenshots; amounts, the company name and user initials blurred or cut off. | 3.7, 4.1, 11.4. |

---

## 3. Items (`Q5102`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Route** says how the item is closed.

| ID | Item to confirm | Priority | Route | Status |
|---|---|---|---|---|
| Q5102-01 | **Blocker** (Description; ACTION note and review comment). The report takes calculated VAT on the sales side instead of the actual VAT from Ntrax, and some mappings and wording are wrong (for example, goods and services should default to services). Chris is investigating; the Tax team will revisit the report once actual VAT is used. | B | Chris's fix, then the Tax team's decision to use the report. Unblocks the card. | Open |
| Q5102-02 | Section 01 > step 2 (ACTION note and review comment). The run was never seen end to end in one environment: the menu and first dialog are UAT only (where the run failed with a Format mapping error), the working run and output SIT only. Labels also differ (*Sales tax* and *VAT relief* in UAT, *GST* in SIT, linked to the Australian language setting). | B | Screen check once the fix is in, in one environment with the Production language setting (1.3). | Open |
| Q5102-03 | Section 04 > step 2 > Goods and services (ACTION note and review comment). The Tax team's manual step: splitting lines 304–306 (and 313–314) into goods and services for the tax authority. Is it in the QRG, and how? | B | Ciara Brady (Tax SME), as the walkthrough's follow-up proposes. | Open |
| Q5102-04 | Approved-source path or SME rounds: decide once drafted, depending on whether the fixed report is shown by an approved source (11.6). | B | PG Admin. | Open |

---

## 4. Question rounds

None yet.

---

## 5. Versions of the QRG

| Version | Date | What changed |
|---|---|---|
| 0.1 | 2026-12-17 | First draft with what is known while Blocked: walkthrough part 2 and the recording's screenshots. Three pages. |
