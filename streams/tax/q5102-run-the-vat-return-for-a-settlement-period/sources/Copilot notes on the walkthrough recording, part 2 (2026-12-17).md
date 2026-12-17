# Copilot notes on the walkthrough recording, part 2 (17 December 2026)

What M365 Copilot read from the second Teams recording of the walkthrough (*…-20261217_101938-Meeting Recording.mp4*, 7 minutes), at the PG owner's request, with the 13 cropped screenshots in [`recording-screenshots/`](recording-screenshots/) (profile initials, other browser tabs, names, amounts and the user's folder path blurred). AI-generated: check each label against the screenshots before use (PG-Rules 1.2, 1.3). Timestamps are positions in the recording file.

## What affects the guide

- **SIT never shows the menu or the first dialog.** The SIT screen share opens on the second dialog, already filled in. Sections 1 and 2 come from UAT only.
- **Legal entity:** 234A in UAT (top bar). In SIT the company field is covered; the web address has cmp=234A and the report names Aktiv Data Oy Ab (the Finnish entity).
- **GST vs VAT:** UAT shows *Sales tax* and *VAT relief*; SIT shows *GST* throughout, including the breadcrumb and the report. The language setting is not visible in either environment.
- **The UAT error** is in the Action center (bell icon), with a Message details pane, not in a message bar.
- **The report** downloads in the browser and opens from the Downloads folder in Excel's Protected View.
- D365 shows dates as M/D/YYYY in UAT and D/M/YYYY in SIT.

## 1. Navigation (UAT, legal entity 234A)

| Timestamp | Env | On-screen label | Type | Value/default |
|---|---|---|---|---|
| 0:29 | UAT | ☰ > Modules > Tax | menu | Indirect taxes, Inquiries and reports, Declarations, Setup |
| 0:32–0:38 | UAT | Declarations > Sales tax > Report sales tax for settlement period | menu | Marked as a favourite (★) |
| 0:38 | UAT | Other items in Sales tax: Settle and post sales tax, Tax declaration of import | menu | Other folders under Declarations: Withholding tax, Foreign trade |
| 2:10 | SIT | Breadcrumb: Tax > Declarations > GST > Report GST for settlement period | menu | SIT reads GST where UAT reads Sales tax |
| — | both | User language | — | Not visible |

## 2. First dialog (UAT, 234A)

| Timestamp | Env | On-screen label | Type | Value/default |
|---|---|---|---|---|
| 0:41 | UAT | Sales tax settlement incl. corrections | dialog title | |
| 0:41 | UAT | Parameters | section | |
| 0:41 | UAT | Settlement period | dropdown | Blank by default. One option: MONTHLY / Monthly. Set to MONTHLY |
| 1:02–1:04 | UAT | From date | field | Blank → 11/1/2026, picked from the calendar |
| 0:41 | UAT | "You can enable batch mode on tax periods. Go to Tax > Indirect taxes > Sales tax > Sales tax settlement period, enable parameter Use batch processing for sales tax settlement." | text | Help text beside the fields |
| 1:08 | UAT | OK, Cancel | buttons | OK clicked |

## 3. Second dialog (UAT 1:16–1:30; SIT 2:10–2:20)

| Timestamp | Env | On-screen label | Type | Value/default |
|---|---|---|---|---|
| 1:16 / 2:10 | both | Electronic report parameters | dialog title | |
| 1:16 | both | Include reverse | toggle | Default No → Yes (UAT about 1:21; already Yes in SIT) |
| 1:16 | both | Bank account / Contact person / Signatory person | dropdowns | All blank |
| 1:16 | UAT | VAT relief - sales amount / VAT relief - tax amount | fields | 0.00 / 0.00 |
| 2:10 | SIT | GST relief - sales amount / GST relief - tax amount | fields | 0.00 / 0.00 |
| 1:16 / 2:17 | both | Records to include > Filter | section / button | Opened in SIT only |
| 2:10 | SIT | Run in the background > Recurrence, Alerts; Batch processing No; Task description "Run of Format mapping 'VAT D..."; Batch group blank; Private / Critical Job No; Monitoring category Undefined | section | Collapsed in UAT |
| 1:28 / 2:20 | both | OK, Cancel | buttons | OK clicked |

No format, file-name or output options appear in this dialog.

## 4. Error (UAT, 234A)

| Timestamp | Env | On-screen label | Type | Value/default |
|---|---|---|---|---|
| 1:31 | UAT | Bell icon | button | Opens the Action center; no message bar |
| 1:34 | UAT | "An error occurred during the 'Format mapping' run. For more information, contact your system administrator." | message | With a Message details link |
| 1:34 | UAT | "Evaluating binding of format component Excel/VAT return." | message | |
| 1:37 | UAT | Message details: the two messages, plus "The given key was not present in the dictionary." | message | |

## 5. Output (SIT)

| Timestamp | Env | On-screen label | Type | Value/default |
|---|---|---|---|---|
| 2:24 | SIT | Browser Downloads panel: VAT Declaration Excel (FI) (2).xlsx | download | |
| 2:28–2:32 | SIT | File Explorer Downloads folder | file | Opened from here |
| 2:38 | SIT | "VAT Declaration Excel (FI) (2).xlsx - Protected View" | Excel | Editing not enabled |
| 2:40 | SIT | Sheet tab: VAT return; title GOODS AND SERVICES TAX | tab / title | |
| 2:40 | SIT | Taxpayer's name (GST-liable party's name); Business ID or personal identity code; Tax period (MONTHLY); Date from (2026-11-01); Date to (2026-11-30) | header cells | Business ID blank |
| 2:40 | SIT | Columns: GST code, Description, Amount (Euro) | columns | |

Rows, in order: 301 Tax on domestic sales at standard tax rate · 302 Tax on domestic sales at higher reduced tax rate · 303 Tax on domestic sales lower reduced tax rate · 304 Tax on imports of goods from outside the EU · 305 Tax on goods purchased from other EU Member States · 306 Tax on services purchased from other EU Member States · 307 Tax deductible for the tax period · 308 Tax payable / Negative tax that qualifies for refund (–) (bold) · 309 Turnover taxable at zero GST rate · 310 Imports of goods from outside the EU · 311 Sales of goods to other EU Member States · 312 Sales of services to other EU Member States · 313 Purchases of goods from other EU Member States · 314 Purchases of services from other EU Member States · 315 Turnover that qualifies for GST relief · 316 Tax that qualifies for GST relief · 317 Amount of GST relief · 318 Tax on purchases of construction services and scrap metal (reverse charge) · 319 Sales of construction services and scrap metal (reverse charge) · 320 Purchases of construction services and scrap metal (reverse charge).

## 6. Shown on screen but not said aloud

| Timestamp | Env | On-screen label | Type | Value/default |
|---|---|---|---|---|
| 0:41 | UAT | Batch-mode help text (section 2) | text | Setup path Tax > Indirect taxes > Sales tax > Sales tax settlement period |
| 1:10 / 1:28 | UAT | "Please wait. We're processing your request." | message | After each OK |
| 2:34–2:36 | SIT | AMCSDataImp_SalesLine (1).xlsx shows briefly | Excel | Opened by mistake; not part of the process |
| 2:46–3:50 | SIT | Rows 304–306 highlighted while discussed | Excel | |
| all | SIT | File and sheet say VAT; contents say GST | labels | |
