# Copilot notes on the walkthrough recording (17 December 2026)

What M365 Copilot read from the Teams recording *EU Sales List | Process Walkthrough & PG Development* (17 December 2026, 19 minutes), at the PG owner's request, with 17 cropped screenshots (names, profile photos, customer accounts, VAT numbers and amounts blurred). AI-generated: each label used in Q5101 was checked against the cropped screenshots in [`../screenshots/`](../screenshots/) (PG-Rules 1.2, 1.3). Timestamps are positions in the recording file.

## Corrections to the transcript

- **Legal entity:** the screen shows **234A** (Aktiv Data Oy Ab, the Finnish entity), not 348.
- **Menu path:** Tax › Declarations › Foreign trade › EU sales list. **Sales tax** is a separate folder beside **Foreign trade**, not a level on the way.
- **Transfer dialog:** no triangulation option. The four reporting types are **Item**, **Service**, **Investment** and **Not assigned**.

## 1. Navigation

| Timestamp | On-screen label | Type | Value/default |
|---|---|---|---|
| 4:40–4:48 | Company picker in the top bar | field | Changed from 101a to 234A |
| 4:52 | ☰ menu > Tax | menu | Under Modules |
| 4:56–5:04 | Declarations > Foreign trade > EU sales list | menu | Also under Declarations: Sales tax, Withholding tax. Also under Foreign trade: Intrastat |
| 5:06 | Breadcrumb: Tax > Declarations > Foreign trade > EU sales list | menu | |
| 5:06 | Page: EU sales list, Standard view | title | |
| 5:06 | Edit, New, Delete, Transfer, Validate, Error text, Totals, Reporting, Mark, Copy lines, Options | buttons | Error text is greyed out |
| 5:06 | Selection | field | Included |
| 5:06 | Overview | tab | |
| 5:06 | Grid columns: Dispatch, Number, Account number, Country/region, Tax exempt number, Invoice date, Invoice, Items value, Services value, Investment val..., Not assigned v..., List code | columns | List code = EU trade |

## 2. Transfer

| Timestamp | On-screen label | Type | Value/default |
|---|---|---|---|
| 5:24 | Transfer | button | |
| 5:27 | Transfer transactions for EU sales list | dialog title | |
| 5:27 | "Select reporting types and invoice information to restrict the transactions that will be transferred to the EU sales list form and printed on the EU sales list report. You can make changes to the list before you print the report." | text | |
| 5:27 | REPORTING TYPE (SALES) | heading | |
| 5:27 | Item / Service | toggles | No → Yes (about 5:35) |
| 5:27 | Investment / Not assigned | toggles | No (not changed) |
| 5:27 | CUSTOMER INVOICE JOURNAL: Date / List code | fields | Date blank / !Not included |
| 5:27 | PROJECT INVOICE: Date / List code | fields | Date blank / !Not included |
| 5:27 | Run in the background | section | Collapsed, not opened |
| 5:27 | Select, Transfer, Cancel | buttons | Transfer clicked about 5:42 |

## 3. Reporting

No separate month field: choose **Monthly** and the **From date**; the **To date** fills itself in.

| Timestamp | On-screen label | Type | Value/default |
|---|---|---|---|
| 5:58 | Reporting | button | |
| 6:17 | EU sales list reporting | dialog title | |
| 6:17 | Parameters > DATE | section / heading | |
| 6:17 | Reporting period | dropdown | Default Not selected. Options: Not selected, Monthly, Quarterly. Set to Monthly |
| 6:26 | From date | field | 11/1/2026 |
| 6:26 | To date | field | 11/30/2026 (greyed out, filled in automatically) |
| 6:17 | EXPORT OPTIONS | heading | |
| 6:30 | Generate file | toggle | No → Yes |
| 6:50 | File name | field | November-file |
| 6:58 | Generate report | toggle | No → Yes |
| 7:06 | Report file name | field | November-file |
| 7:10 | Records to include > Filter > EU SALES LIST | section / link / heading | |
| 7:10 | Reporting status / List code | fields | Included / !Not included |
| 7:18 | Run in the background > Recurrence, Alerts | section / links | |
| 7:18 | Batch processing | toggle | No |
| 7:18 | Task description | field | EU sales list reporting |
| 7:18 | Batch group | dropdown | Blank |
| 7:18 | Private / Critical Job | toggles | No / No |
| 7:18 | Monitoring category | dropdown | Undefined |
| 7:50 | OK, Cancel | buttons | OK clicked |

## 4. Pop-up block

| Timestamp | On-screen label | Type | Value/default |
|---|---|---|---|
| 8:03 | Operation canceled | D365 message bar | |
| 8:03 | "The window could not be opened. Please check your pop-up blocker settings and add an exception for Dynamics 365 Finance and Operations." | D365 message | Show diagnostic information, Copy, OK |
| 8:04 | Pop-up blocked | browser address-bar icon | Clicked |
| 8:05 | Pop-ups blocked: link to November-file.txt | browser prompt | |
| 8:06 | Always allow pop-ups and redirects from https://wtg-uat.sandbox.operations.dynamics.com / Continue blocking | options | Changed to Always allow |
| 8:07 | Done, Manage | buttons | Done clicked |
| about 8:10 | OK | button | Clicked on the D365 message |
| 8:16–8:28 | Reporting > OK | buttons | Ran again; the dialog kept the earlier values |

## 5. Output

Excel opened from the browser's Downloads panel, not from a D365 message.

| Timestamp | On-screen label | Type | Value/default |
|---|---|---|---|
| 8:32 | "EU sales list reporting — Check EU sales list Account number: [hidden] Country/Region NOR is not established as an EU member state." | D365 warning bar (yellow) | |
| 8:32 | Downloads panel: November-file.txt, November-file.xlsx, Open file, See more | browser | Two files downloaded |
| 8:44 | Open file under November-file.xlsx | link | Clicked |
| about 8:56 | "November-file - Protected View"; "PROTECTED VIEW… Enable Editing" | Excel | |
| about 8:56 | A1 EU sales list, A2 company name, From date 1/11/2026, To date 30/11/2026, Tax exempt number | cells | Excel shows D/M/YYYY |
| about 8:56 | Row 8: Line number, Direction, Country/region code, Tax exempt number, Name, Amount type, Amount | columns | Amount type = Services value |
| about 8:56 | Sales, Purchase; Total (Items value), Total (Triangular trade), Total (Services value), Grand total | totals | Sheet tab: Report |

## 6. Country/region parameters

| Timestamp | On-screen label | Type | Value/default |
|---|---|---|---|
| 11:10–11:20 | Tax > Setup > Sales tax > Country/region parameters | menu | |
| 11:25 | Country/region parameters, Standard view; Edit, New, Delete, Options; Filter | title / buttons | |
| 11:25 | Country/region, Sales tax, Check tax exempt number | columns | Check tax exempt number blank on every row |
| 11:25 | AUT→AT, BEL→BE, CYP→CY, DEU→DE, DNK→DK, ESP→ES, EST→EE, FIN→FI, FRA→FR, GRC→GR, HUN→HU, IRL→IE, ITA→IT, LTU→LT, LUX→LU, LVA→LV, MLT→MT | rows | Visible rows only |

## 7. Foreign trade parameters

| Timestamp | On-screen label | Type | Value/default |
|---|---|---|---|
| 12:52–13:00 | Tax > Setup > Foreign trade > Foreign trade parameters | menu | |
| 13:04 | Foreign trade parameters; Save, Options | title / buttons | Opens on the Intrastat tab |
| 13:04 | Tabs: Intrastat, Agent, Contact, EU sales list, Country/region properties, Number sequences | tabs | |
| 13:08 | Country/region properties: "Set up foreign trade properties for various countries/regions"; New, Delete, State/province | tab / buttons | |
| 13:08 | Party country/region, Intrastat code, Currency, Country/region type | columns | |
| 13:08 | FIN = Domestic; AUT, BEL, CYP, DEU, DNK, ESP, EST, FRA, GRC, HUN, IRL, ITA, LTU, LUX = EU | values | The dropdown was not opened |

## 8. Shown on screen but not said aloud

| Timestamp | On-screen label | Type | Value/default |
|---|---|---|---|
| 5:08 | "Try out the new views menu" | D365 tip | Dismissed |
| 5:42 | "Please wait. We're processing your request." | message | After Transfer and after each OK |
| 5:46 | Environment Marker for teams | browser extension pop-up | Not part of D365 |
| 5:54 | An 8th row after the transfer: 234A-000091, invoice date 12/14/2026 | data | Not a November date; not in the November file |
| 8:32 | NOR warning (section 5) | warning | Line 3 of the Excel output has a blank Country/region code |
