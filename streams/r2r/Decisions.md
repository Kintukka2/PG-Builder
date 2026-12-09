# Project Context and Decisions: R2R (Record to Report)

| Field | Value |
|---|---|
| Topic | D365 Record to Report: general ledger, bank, intercompany, period-end and fixed assets |
| Last updated | 2026-12-09 |
| Current focus | **420 Intercompany Accounting and Reconciliation v1.1**: alignment with the PG Rules and template 2.1 (ADO 16429). 402 v1.1 (ADO 15757) and 406 v1.1 (ADO 13784) done. |

This file records the stream's context and the decisions made while building its guides. Decision IDs come from the [decision log](../../standards/decisions/README.md). A guide's own drafting choices are in the *Drafting decisions* section of its validation register.

---

## 1. Guides

All published on the Training Hub. Working copies stored 9 December 2026; no update started.

| Guide | Word file | Baseline `pg_check.py` fails (draft level) |
|---|---|---|
| 402 Daily General Journal | [v1.1](402-daily-general-journal/CLAUDE-402-Daily%20General%20Journal%20PG%20v1.1.docx) | None since v1.1 (ADO 15757, 9 December 2026). v1.0 had 12 nested tables in Table Grid and Part 1 without a page break. v1.1: every nested table in PG Nested Table with the template's nested-table styles; the two-field Journal Header table split into two steps (*Select* the **Name**, *Enter* the **Description**), its note kept; headers Field \| What to do and Option \| Meaning; the Import Journal Name and Description row split; Cases actions one bullet each; Part 1 starts on a new page. Then rebuilt on master template 2.1 (PG Admin, 9 December 2026): the template's styles and lists throughout (PG Body Text, Bullet 1.2, Bullet-nav, Table-Heading, PROCESS START/END Body, PG Notes Box), no CW styles; About this guide from the template; automatic topic numbers; the four *Procedure: Follow the steps on the next page* callouts removed; template headings (Part Description, Process Area, Key Roles, Overview, *R = Responsible, Outcomes:); the second Petty Cash bullet removed |
| 406 Ledger Settlement | [v1.1](406-ledger-settlement/CLAUDE-406-Ledger%20Settlement%20PG%20v1.1.docx) | None. v1.1 (ADO 13784, 9 December 2026): rebuilt on master template 2.1 (template styles and lists, Bullet-nav paths, automatic topic numbers); the filter steps in 2.1, 2.2 and 3 become a Fields table; *Locate* the **Main Account** becomes *Check*; the three Remaining amount steps merged; *Part 3 topic 4* becomes a link to the Ledger settlements inquiry report; a missing settlement account goes to the Accounting Manager, then the BAU Support team through the D365 issue form (4.2), and D365 project / System Administration leaves Key Roles; US spelling Inquiries and reports, Ledger settlements inquiry (PG Admin) |
| 410 Bank Reconciliation | [v1.2](410-bank-reconciliation/CLAUDE-410-Bank%20Reconciliation%20PG%20v1.2.docx) | Version history ends at 1.0; 3 nested tables in Table Grid. The published file still holds 37 review comments (Ken Lee, Robie Cochon, Daniel Moreira) |
| 420 Intercompany Accounting and Reconciliation | [v1.1](420-intercompany-accounting-and-reconciliation/CLAUDE-420-Intercompany%20Accounting%20and%20Reconciliation%20PG%20v1.1.docx) | None. v1.1 (ADO 16429, 9 December 2026): rebuilt on master template 2.1 (template styles and lists, Bullet-nav paths, automatic topic numbers); the journal-line fields in 1.2, the Records to include filters in 2 and the report filters in 3 become Fields tables; *Click* **Simulate posting**; roles matrix and Topic Overview links carry the topic numbers and titles; the 402 and 433 references become Training Hub links (the 433 link pointed to the old 401 file); intercompany vendor setup links to 300 Vendor Onboarding and Maintenance, topic 1 (200 does not cover intercompany customers); a missing or wrong intercompany customer or vendor goes to the BAU Support team through the D365 issue form, and the System Administration and access statements are removed (4.2); Part 3 paths drop **Modules** and the AR labels follow the AP style; Vendor open transaction report, US spelling (PG Admin) |
| 421 Intercompany Recharge | [v1.0](421-intercompany-recharge/CLAUDE-421-Intercompany%20Recharge%20PG%20v1.0.docx) | 105 paragraphs in CW_Bullet 1 |
| 422 Intercompany Settlement | [v1.0](422-intercompany-settlement/CLAUDE-422-Intercompany%20Settlement%20PG%20v1.0.docx) | None |
| 430 Month-End Accruals | [v1.0](430-month-end-accruals/CLAUDE-430-Month-End%20Accruals%20PG%20v1.0.docx) | None. Replaced on 9 December 2026 by the PG Admin's fixed file: the review comment deleted, and the CW_Bullet 1 paragraphs no longer there |
| 431 Prepaid Expense and Deferrals | [v1.0](431-prepaid-expense-and-deferrals/CLAUDE-431-Prepaid%20Expense%20and%20Deferrals%20PG%20v1.0.docx) | Security roles named; 2.1 without a page break. Renamed from *Prepaid Expense and Deferral Process* on 9 December 2026 (PG Admin); the guide's own title text and the Hub PDF change at its next update |
| 432 Deferred Revenue Accounting | [v1.0](432-deferred-revenue-accounting/CLAUDE-432-Deferred%20Revenue%20Accounting%20PG%20v1.0.docx) | 5 paragraphs in CW_Bullet 1; 1.3 without a page break; BPO names in reader-facing text |
| 433 Foreign Currency Revaluation | [v1.0](433-foreign-currency-revaluation/CLAUDE-433-Foreign%20Currency%20Revaluation%20PG%20v1.0.docx) | Security roles named; Part 1 without a page break |
| 434 Reporting Currency Adjustment Journal (RCAJ) | [v1.0](434-reporting-currency-adjustment-journal-rcaj/CLAUDE-434-Reporting%20Currency%20Adjustment%20Journal%20%28RCAJ%29%20PG%20v1.0.docx) | 1.2.1 without a page break |
| 460 Tangible Fixed Assets | [v1.0](460-tangible-fixed-assets/CLAUDE-460-Tangible%20Fixed%20Assets%20PG%20v1.0.docx) | Version history ends at 1.2; 13 paragraphs in CW_Bullet 1; 1.1.3 without a page break |
| 461 Intangible Fixed Assets | [v1.0](461-intangible-fixed-assets/CLAUDE-461-Intangible%20Fixed%20Assets%20PG%20v1.0.docx) | Version history ends at 0.2; 9 paragraphs in CW_Bullet 1 |

Not stored: **400 General Ledger Reports**, **440 Payroll Accounting** and **450 Financial Reporting**. They are published, but are older guides not reviewed or updated in the recent cycle (PG Admin, 9 December 2026).

## 2. Context

- **9 December 2026. Published Word files supplied** by the PG Admin: the Word files of the R2R guides published on the Training Hub. Each is stored unchanged, renamed to PG-Rules 5.3 with the `CLAUDE-` prefix, in its own guide folder.
- **Former codes.** Two files arrived under their former codes: *401-Foreign Currency Revaluation* is **433** and *403-Reporting Currency Adjustment Journal (RCAJ)* is **434**, as the numbering register's historical mappings give (401 → 433, 403 → 434). They are stored under the current codes; the text inside each file is unchanged.
- **Titles** follow the numbering register: *Intercompany Accounting and Reconciliation* (the Hub file uses "&"), *Prepaid Expense and Deferrals* (renamed from *Prepaid Expense and Deferral Process*, D-122) and *Month-End Accruals* (the file name had no "PG").
- **Versions.** Each keeps the version its file name gave, except **431**: its file was named v0.01, but its version history and publication are v1.0, so it is stored as v1.0. **410** is v1.2 and **460** and **461** v1.0, while their version histories end at 1.0, 1.2 and 0.2; the matching row is added at each guide's update, when the PG Admin says what the version stands for. Until then `tools/pg_check.py` reports the mismatch.
- **410 Bank Reconciliation.** v1.2 is the published file and replaces the v1.1 draft with Ken Lee's review comments (stored 25 November 2026) as the working copy. v1.1 moves to [`410-bank-reconciliation/sources/`](410-bank-reconciliation/sources/) as the review record. v1.2 still holds 37 review comments, which do not show in the published PDF.
- **Baseline.** The fails in section 1 are what each published guide needs at its next update to meet the current PG Rules (v1.4) and master template v2.0. None is fixed now: the files are stored as published.

## 3. Decisions log

| ID | Date | Decision |
|---|---|---|
| D-119 | 2026-12-09 | **A third kind of nested table: If… \| Then… (Cases).** Raised on 402 Daily General Journal, which uses it often: an error message or none after *Simulate posting*, approval required or not, a line kept or left out. The PG Admin added it to PG-Rules 3.6 (v1.5) beside Fields and Options, in the PG Nested Table style. Each **If…** row is one case the user can tell apart; **Then…** gives what it means and the next move: one short action, where to continue, or *End of the procedure*. A case that needs several actions in sequence is numbered steps, and **Then…** points to them. `tools/pg_check.py` accepts the header. |
| D-120 | 2026-12-09 | **Up to four actions in a Cases table.** The PG Admin amended D-119 after reviewing 402: each **Then…** may hold up to four short actions, one bullet each, before the case becomes numbered steps. PG-Rules 3.6 v1.6. The PG Admin's revised 402 keeps every case within four. |
| D-121 | 2026-12-09 | **Template release 2.1.** At the PG Admin's request, the master template shows the third kind of nested table: the standalone topic gains step 6, *Check* **[Result]**, with an If… \| Then… example in the PG Nested Table style and a note on when to use it. The authoring guide moves to 2.1 to match. PG-Rules 2.2 names release 2.1 (v1.7). Guides already in progress move to 2.1 at their next version. |
| D-122 | 2026-12-09 | **431 is renamed Prepaid Expense and Deferrals.** The register had *Prepaid Expense and Deferral Process*; the PG Admin's own file list and the SharePoint draft use *Prepaid Expense and Deferrals*, and the PG Admin chose that. The folder, Word file, numbering register (2.5), R2R Word standard and board card follow. The guide's cover and Part headings, and the Training Hub PDF, change at 431's next update. |
