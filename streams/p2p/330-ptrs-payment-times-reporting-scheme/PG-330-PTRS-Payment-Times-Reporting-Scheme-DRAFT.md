# PTRS (Payment Times Reporting Scheme) Procedure Guide

> **WORKING DRAFT v1.1. Not validated or approved.** Review-comment markers such as `[[Q01] G330-01]` show where each open item sits; <mark>highlighted</mark> text is a note to the author.
>
> Markdown preview of the Word guide [`CLAUDE-330-PTRS (Payment Times Reporting Scheme) PG v1.1.docx`](CLAUDE-330-PTRS%20%28Payment%20Times%20Reporting%20Scheme%29%20PG%20v1.1.docx), generated from it. The Word file is the editable source (PG-Rules 2.2); this preview is updated after the Word file changes. Open items are in the [validation register](330-PTRS-Payment-Times-Reporting-Scheme-Validation.md).
>
> The fixed template content (cover, Contents, *About this guide*, *Additional Resources*) is not repeated here.

**Version history**

| ID | Date | Author/s | BPO | Description of change |
|---|---|---|---|---|
| 1.0 | June 2026 | Daniel Moreira | Ghada Boulos | First version |
| 1.1 | December 2026 | Ghada Boulos; Daniel Moreira | Ghada Boulos | BPO review changes (draft) |

---

## Part 1: What do I need to know? (PTRS)

### High-level process

##### Part Description

The Payment Times Reporting Scheme (PTRS) is an Australian Government scheme that requires large businesses to report on how they pay their small business suppliers. It creates transparency around payment practices, encourages faster and fairer payment of small business suppliers, and helps small businesses identify reliable payers. For WiseTech Global, PTRS is a compliance-driven reporting obligation: as a publicly listed entity, WiseTech must produce accurate payment-times data every six months. Incomplete or incorrect reporting creates compliance and financial-penalty risk, which is why the process follows the steps in this guide.

This guide covers the D365 part of PTRS reporting: generating the PTRS datasets from D365 for WiseTech's D365-managed Australian (AU) entities. The full PTRS submission is consolidated outside D365, so the D365 output is one component of the submission, not the whole of it.

The process has two mechanisms that run together:
- **Small Business Identification (SBI):** supplier ABNs are submitted to the SBI Tool on the Payment Times Reporting Portal. The tool returns valid, small business and invalid ABNs, and the result updates the **SmallBusiness** flag on the vendor master in D365.
- **PTRS report generation:** invoice and payment statistics are calculated in D365 across the in-scope AU entities, and the PTRS Electronic Reporting (ER) format mapping produces the TCP (Trade Credit Payments) and SBTCP (Small Business Trade Credit Payments) datasets that feed the government submission.

The Accounts Payable (AP) team owns the D365 part of the process. The Accounts Payable Manager, as Business Process Owner (BPO), confirms the in-scope reporting entities, owns the SmallBusiness flag on the vendor master and validates the output before it is consolidated.

> **Note:** The final PTRS submission is managed outside D365. Once the D365 output is generated, validated and signed off, it goes to the team responsible for the consolidated submission. Submitting to the Payment Times Reporting Portal is out of scope for this guide.

##### Initiation
- The scheduled PTRS reporting cycle: reports are prepared every six months, once the reporting period has closed, and vendor and payment data are reviewed before the final output is generated.

##### Stream

| Stream | Process Area | Key Roles |
|---|---|---|
| Procure to Pay (P2P) | Accounts Payable: PTRS Reporting | • PTRS Owner<br>• Accounts Payable Manager (BPO) |

##### Process

The high-level process is as follows:

| # | Action | Who | When | Where |
|---|---|---|---|---|
| 1 | 1. Maintain Small Business Vendor Data | PTRS Owner | At the start of each reporting cycle, before statistics are calculated | D365, Excel, Payment Times Reporting Portal |
| 2 | 2. Generate Invoice Statistics in D365 | PTRS Owner | After the vendor data is updated | D365 |
| 3 | 3. Generate PTRS Reports in D365 | PTRS Owner | After invoice statistics are calculated | D365 |
| 4 | 4. Review and Validate PTRS Report Output | PTRS Owner; Accounts Payable Manager validates | After the report is exported | Excel |

> **Note:** The process includes D365, Excel and off-system activities. This guide covers the steps to prepare and generate the D365 PTRS output. The final government submission and the consolidation of non-D365 source systems are outside its scope.

### Roles and responsibilities

##### Overview

The PTRS Owner completes every task in this guide. The Accounts Payable Manager (BPO) confirms the in-scope entities and validates the PTRS output before it is consolidated.

| **Tasks / Business Roles** | PTRS Owner `[[Q01] G330-01]` | Accounts Payable Manager |
|---|---|---|
| 1. Maintain Small Business Vendor Data | R |  |
| 1.1 Extract Vendor Data from D365 | R |  |
| 1.2 Input ABNs into SBI Tool | R |  |
| 1.3 Check Invalid ABNs in the Vendor File | R |  |
| 1.4 Update the Vendor File with SBI Tool Results | R |  |
| 1.5 Import Updated Vendor Data into D365 | R |  |
| 2. Generate Invoice Statistics in D365 | R |  |
| 3. Generate PTRS Reports in D365 | R |  |
| 4. Review and Validate PTRS Report Output | R | R |

*R = Responsible

> **Note:** The roles above complete PTRS reporting day to day; other roles may have access to the same functionality when required.

### Key concepts

##### Overview

This section explains the concepts users need before completing the PTRS procedures.

##### PTRS (Payment Times Reporting Scheme)

The Payment Times Reporting Scheme creates transparency around how large businesses pay small business suppliers. WiseTech Global uses the PTRS reporting process to generate payment-times data from D365 for the in-scope entities and reporting periods.

##### Reporting period

PTRS reporting is completed every six months. The reporting period determines which invoices and payments are included in the report.

| If… | Then… |
|---|---|
| The reporting period has closed | The PTRS Owner confirms the reporting dates and prepares the vendor and payment data. |
| The date range is incorrect | The report output may include incomplete or inaccurate data. |
| Several entities are in scope | Cross-company selection is used in D365 to include them. |

##### SmallBusiness flag

The **SmallBusiness** flag identifies vendors that qualify as small business suppliers for PTRS reporting. It is maintained before the PTRS report is generated.

| If… | Then… |
|---|---|
| The flag is set correctly | The vendor is included correctly in PTRS small business reporting. |
| The flag is missing or incorrect | The SBTCP dataset may be incomplete or inaccurate. |
| Vendor data is updated through the AMCS import | The import log is reviewed to confirm the expected records were processed. |

##### AMCS vendor data import

AMCS (Avantiico Multi Company Solution) is used to export and update vendor master data for the PTRS buying legal entities. The vendor import template is exported to Excel, updated and imported again to apply the SmallBusiness flag changes.

| Step | Purpose |
|---|---|
| Export the vendor import template | Extract vendor data for the PTRS buying legal entities. |
| Prepare the Excel file | Remove the columns that are not needed, keep the SmallBusiness flag, and remove vendors without a valid ABN or in an excluded vendor group. |
| Update the SmallBusiness flag | Use the SBI Tool results to update the vendor records. |
| Import the updated file | Apply the SmallBusiness flag updates to the selected entities. |
| Review the import log | Confirm the import processed correctly. |

##### Invoice statistics

Invoice statistics are calculated before the PTRS report is generated. The calculation gathers the invoice and payment data PTRS reporting needs.

| If… | Then… |
|---|---|
| Statistics are calculated for the correct period | The PTRS report can be generated for that period. |
| The wrong date range is used | The report output may be incomplete or inaccurate. |
| The vendor group filters are incorrect | Excluded vendors may be included, or required vendors left out. |

##### Vendor group exclusions

Some vendor groups are excluded from PTRS reporting under the confirmed reporting requirements:
- Vendor groups **10**, **96**, **97** and **99** are not vendors, and are deleted from the vendor file in 1.1 Extract Vendor Data from D365.
- Intercompany vendors.
- Government agencies.
- Other excluded vendor groups, where confirmed.

##### Cross-company reporting

Cross-company selection includes several legal entities in the PTRS reporting process.

| If… | Then… |
|---|---|
| Only the current entity is selected | The report may leave out data from required entities. |
| The cross-company entities are selected correctly | The report includes invoice and payment data from every required entity. |
| The entity or vendor group mapping is incorrect | The report output may need correcting before consolidation. |

##### TCP and SBTCP datasets

The PTRS output holds two datasets.

| Dataset | Description |
|---|---|
| TCP | Trade credit payments: the dataset of in-scope payments. |
| SBTCP | Small business trade credit payments: the dataset of payments to small business suppliers. |

##### Reviewing the report output

The exported PTRS report is reviewed before it is used for consolidation. The review covers:
- Entity details.
- Reporting period.
- Vendor data.
- Small business supplier information.
- Payment time data.
- The RCTI field.
- The TCP dataset.
- The SBTCP dataset.

---

## Part 2: How do I do it? (PTRS)

### 1. Maintain Small Business Vendor Data

##### Description

Maintaining small business vendor data makes sure vendor records are flagged correctly before the PTRS report is generated in D365.

The topic extracts vendor data from D365, identifies small business suppliers with the Small Business Identification (SBI) Tool on the Payment Times Reporting Portal, updates the vendor file with the SBI Tool results, and imports the updated vendor data back into D365.

The **SmallBusiness** value in the vendor file determines whether a vendor is treated as a small business supplier. It is updated before invoice statistics are generated, because it affects the small business supplier data in the PTRS output.

##### Responsibility
- The PTRS Owner maintains the small business vendor data before the PTRS report is generated: the right PTRS buying legal entities are included, the vendor data is extracted correctly, the SBI Tool results are applied accurately, and the updated vendor file is imported back into D365.
- The Accounts Payable Manager confirms the buying legal entities for the current reporting cycle before this topic is completed.

##### Initiation
- At least once in each PTRS reporting cycle, or whenever the SmallBusiness status of vendors needs refreshing from the latest SBI Tool results.

##### Topic Overview

This topic includes these steps:

| Step | Description |
|---|---|
| 1.1 Extract Vendor Data from D365 | Export the AMCSDataImp_VendTable vendor file from D365 for the PTRS legal entities, and prepare it. |
| 1.2 Input ABNs into SBI Tool | Create a CSV of the VATNum (ABN) values and upload it to the SBI Tool. |
| 1.3 Check Invalid ABNs in the Vendor File | Highlight the vendor records whose ABN the SBI Tool did not recognise. |
| 1.4 Update the Vendor File with SBI Tool Results | Use the SBI Tool results to update the SmallBusiness value in the vendor file. |
| 1.5 Import Updated Vendor Data into D365 | Import the updated vendor file into D365 to update the SmallBusiness flag. |

#### 1.1 Extract Vendor Data from D365

##### Procedure

Complete these steps to extract and prepare the vendor data:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Responsibility:<br>• This step is performed by the PTRS Owner. |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, *click* **Modules**. |
| 3. *Navigate* to the **Import templates** page. | From the **Navigation Pane**, *select*:<br>• Avantiico Multi Company Solution<br>• Setup<br>• Data import<br>• Import templates |
| 4. *Search* for the **AMCSDataImp_VendTable** template. | In the search field, *enter* **AMCSDataImp_VendTable**. The vendor import template is displayed in the list. |
| 5. *Click* the **AMCSDataImp_VendTable** template. | *Click* the **AMCSDataImp_VendTable** hyperlink to open the template details page. |
| 6. *Click* **Export Excel**. | On the Action Pane, under **Export data**, *click* **Export Excel**. The **Template data export** pane is displayed. |
| 7. *Select* the **Legal entities**. | In the **Template data export** pane, *select* the PTRS buying legal entities:<br>**100A, 101A, 111A, 112A, 115A, 156A, 176A, 202A, 203A, 209A, 229A, 230A, 234A, 238A, 315A** |
| 8. *Confirm* the export settings. | Check the export settings before continuing:<br>◦ Template: Check that it shows **AMCSDataImp_VendTable**.<br>◦ Columns: Check that it shows **Included**.<br>◦ Export: Check that it shows **Process now**.<br>◦ Maximum number of records: *Leave the default.* |
| 9. *Click* **OK**. | *Click* **OK** to start the template data export. |
| 10. *Wait* for the export to complete. | The export runs.<br>**Note:** This may take a few minutes, because of the volume of vendor data across the legal entities. |
| 11. *Click* **Download**. | Once the export has been processed, *click* **Download**. The exported **AMCSDataImp_VendTable** Excel file is saved to your **Downloads** folder. |
| 12. *Save* a working copy of the exported file. | Save a copy of the exported file in the agreed PTRS working location before making changes: `[[Q06] G330-06]`<br>• Keep one unchanged copy as the original export.<br>• Use a separate working copy for the SmallBusiness update. |
| 13. *Open* the working copy in Excel. | Open the working copy of the **AMCSDataImp_VendTable** file. |
| 14. *Delete* the columns that are not needed. | Delete the columns that are not part of the PTRS process, to reduce the risk of accidental updates to other fields:<br>• Delete columns **K** to **CA**.<br>• Keep the **SmallBusiness** column (**CB**).<br>• Keep the **VATNum** column (**CI**).<br>• Delete every column after **VATNum**.<br>**Important:** Delete the columns rather than hiding them. Hidden columns increase the risk of unintended field updates. |
| 15. *Confirm* the remaining columns. | Columns A to L now hold:<br>• dataAreaId<br>• AccountNum<br>• VendGroup<br>• Currency<br>• Name<br>• NameAlias<br>• KnownAs<br>• LanguageId<br>• OrgNumber<br>• Party_Type<br>• SmallBusiness<br>• VATNum |
| 16. *Delete* the vendors without a valid ABN. | The export includes vendors whose VAT number is not an ABN. So that only true ABNs go to the SBI Tool, *filter* the **VATNum** column to show the rows that are blank or do not have 11 digits, and *delete* those rows. |
| 17. *Delete* the vendors in vendor groups 10, 96, 97 and 99. | *Filter* the **VendGroup** column to vendor groups **10**, **96**, **97** and **99**, and *delete* those rows. These vendor groups are not vendors for PTRS reporting. |
| *STEP COMPLETE* | • The vendor file is exported and prepared for the SBI Tool.<br>• Continue to 1.2 Input ABNs into SBI Tool |

#### 1.2 Input ABNs into SBI Tool

##### Procedure

Complete these steps to upload the ABNs to the SBI Tool:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The **AMCSDataImp_VendTable** working copy is prepared (1.1 Extract Vendor Data from D365).<br>• You can log in to the Payment Times Reporting Portal.<br>• You have your myID available for verification.<br>Responsibility:<br>• This step is performed by the PTRS Owner. |
| 1. *Copy* the **VATNum** column into a new workbook. | In the working copy of the **AMCSDataImp_VendTable** file, *copy* the full **VATNum** column into a new workbook. The VATNum column holds the ABNs to upload to the SBI Tool. |
| 2. *Save* the workbook as a **CSV (MS-DOS)** file. | Save the new workbook in the agreed PTRS working location as a **CSV (MS-DOS) (*.csv)** file.<br>Use a clear file name, so the upload file can be found later, for example **PTRS_SBI_ABN_Upload_<reporting period>**. |
| 3. *Log in* to the Payment Times Reporting Portal. | Log in to the Payment Times Reporting Portal.<br>**Note:** Have your myID ready for verification. |
| 4. *Click* **Small business identification (SBI) tool**. | On the portal home page, *click* the **Small business identification (SBI) tool** tile. The SBI Tool upload page opens. |
| 5. *Select* the **Calendar year**. | *Select* the calendar year of the PTRS reporting period. |
| 6. *Click* **Select files**. | *Click* **Select files** to browse for the ABN CSV file. |
| 7. *Select* the ABN CSV file. | Select the CSV file saved in step 2. You can also drag and drop the file onto the page. |
| 8. *Click* **Submit**. | *Click* **Submit** to upload the file. The SBI Tool processes it and downloads the SBI Tool results file. |
| 9. *Open* the SBI Tool results file. | Open the downloaded SBI Tool results CSV from your **Downloads** folder. |
| 10. *Format* the **ABN** column as a number. | The ABNs may show in scientific notation because of their length. Change the **ABN** column format from **General** to **Number**, with **0** decimal places, so the ABNs show as full numbers. |
| *STEP COMPLETE* | • The SBI Tool results file is downloaded and ready to use.<br>• Continue to 1.3 Check Invalid ABNs in the Vendor File |

#### 1.3 Check Invalid ABNs in the Vendor File

##### Procedure

Complete these steps to highlight the vendor records with an ABN the SBI Tool did not recognise:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The SBI Tool results file is downloaded and formatted (1.2 Input ABNs into SBI Tool).<br>Responsibility:<br>• This step is performed by the PTRS Owner. |
| 1. *Open* the vendor file. | Open the working copy of the **AMCSDataImp_VendTable** file. |
| 2. *Create* a new worksheet. | In the **AMCSDataImp_VendTable** workbook, create a new worksheet. |
| 3. *Rename* the worksheet to **Invalid**. | Rename the new worksheet to **Invalid**. It holds the ABNs the SBI Tool did not recognise. |
| 4. *Filter* the **ABN** column of the SBI Tool results. | In the SBI Tool results file, *click* the filter drop-down on the **ABN** column, then **Text Filters** > **Custom Filter…**, and *enter* **???????????** (eleven question marks) in the **equals** field. The filter shows the 11-character values. |
| 5. *Copy* the invalid ABN rows to the **Invalid** sheet. | Copy the rows that returned **Not recognised as a valid ABN - please check and try again**, and paste them into the **Invalid** sheet.<br>**Important:** Copy only the rows that returned Not recognised as a valid ABN. Do not copy valid ABNs. |
| 6. *Add* a conditional formatting rule to the vendor data sheet. | Return to the vendor data sheet, select the whole sheet, then *select*:<br>• Conditional Formatting<br>• New Rule<br>• Use a formula to determine which cells to format |
| 7. *Enter* the formula. | In **Format values where this formula is true**, *enter*:<br>**=COUNTIF(Invalid!$A:$A,$L2)>0**<br>**Note:** The rule highlights the vendor records whose VATNum the SBI Tool returned as not valid. |
| 8. *Click* **Format…** and set the highlight. | The highlight format to set is to be confirmed. `[[Q02] G330-02]` |
| 9. *Investigate* the highlighted vendor records. | What to check and do for each highlighted vendor record is to be confirmed. `[G330-02]` |
| *STEP COMPLETE* | • The vendor records with an ABN the SBI Tool did not recognise are highlighted.<br>• Continue to 1.4 Update the Vendor File with SBI Tool Results |

#### 1.4 Update the Vendor File with SBI Tool Results

##### Procedure

Complete these steps to update the SmallBusiness values in the vendor file:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The **AMCSDataImp_VendTable** working copy is prepared (1.1 Extract Vendor Data from D365).<br>• The SBI Tool results CSV is downloaded from the Payment Times Reporting Portal (1.2 Input ABNs into SBI Tool).<br>Responsibility:<br>• This step is performed by the PTRS Owner. |
| 1. *Open* the vendor file. | Open the working copy of the **AMCSDataImp_VendTable** file. This is the file updated with the SBI Tool results before it is imported into D365. |
| 2. *Open* the SBI Tool results file. | Open the SBI Tool results CSV downloaded from the Payment Times Reporting Portal. |
| 3. *Find* the small business rows. | In the SBI Tool results, find the rows that returned **small businesses for payment times reporting**.<br>**Important:** Only the rows that returned as small businesses are copied into the vendor file. |
| 4. *Create* a new worksheet. | In the **AMCSDataImp_VendTable** workbook, create a new worksheet. |
| 5. *Rename* the worksheet to **SBI Results**. | Rename the new worksheet to **SBI Results**. It is used to match the SBI Tool results against the vendor data. |
| 6. *Copy* the small business rows to the **SBI Results** sheet. | Copy the rows that returned **small businesses for payment times reporting**, and paste them into the **SBI Results** sheet.<br>**Important:** Copy only the small business rows. Do not copy invalid ABNs or rows that are not small businesses. |
| 7. *Insert* a temporary formula column. | Return to the vendor data sheet. In the first blank column after the vendor data columns (**M**), create a temporary formula column. It is deleted at the end of this procedure. |
| 8. *Enter* the matching formula. | In the first vendor data row of the formula column, *enter*: `[[Q03] G330-03]`<br>**=IF(K2="","No",IF(COUNTIF('SBI Results'!$A:$A,L2)>0,"Yes","No"))**<br>**Note:** The formula checks whether the vendor's VATNum is on the SBI Results sheet. If it is, the formula returns Yes; if not, No. |
| 9. *Copy* the formula down to the last row. | Copy the formula down to the last vendor row in the sheet. |
| 10. *Review* the formula results. | Compare the values the formula returns with the SBI Tool results, and confirm that:<br>• Vendors on the SBI Results sheet return **Yes**.<br>• Vendors not on the SBI Results sheet return **No**.<br>• The number of Yes values is reasonable against the SBI Tool results. |
| 11. *Copy* the formula results. | Copy the values in the temporary formula column. |
| 12. *Paste* the results into the **SmallBusiness** column. | Paste the copied results from column **M** into the **SmallBusiness** column (**K**).<br>**Important:** Paste values only. Do not paste formulas into the SmallBusiness column. |
| 13. *Delete* the temporary formula column. | Delete the temporary formula column (**M**) once its values are in the SmallBusiness column (**K**). |
| 14. *Review* the updated file. | Before the import, confirm that:<br>• The required columns are still included.<br>• The columns that are not needed have been removed.<br>• The SmallBusiness column has been updated correctly.<br>• No other vendor fields have changed.<br>• The number of rows is reasonable. |
| 15. *Save* the updated import file. | Save the updated **AMCSDataImp_VendTable** file in the agreed PTRS working location. It is imported into D365 in the next procedure. |
| 16. OPTIONAL: *Compare* the ABN lists. | If the SBI Tool returned more ABNs than expected:<br>• Copy the ABNs from the SBI Tool results into column **A** of a blank sheet.<br>• Copy the ABNs from the upload file into column **B**.<br>• Enter this formula in cell **C1** and copy it down: **=IF(COUNTIF($B:$B,A1)=0,"A not found in B","")** |
| *STEP COMPLETE* | • The vendor file holds the updated SmallBusiness values.<br>• Continue to 1.5 Import Updated Vendor Data into D365 |

#### 1.5 Import Updated Vendor Data into D365

##### Procedure

Complete these steps to import the updated vendor data into D365:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The **AMCSDataImp_VendTable** file holds the SBI Tool results (1.4 Update the Vendor File with SBI Tool Results).<br>Responsibility:<br>• This step is performed by the PTRS Owner. |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, *click* **Modules**. |
| 3. *Navigate* to the **Vendors** import page. | From the **Navigation Pane**, *select*:<br>• Avantiico Multi Company Solution<br>• Data import<br>• Vendors<br>• Vendors |
| 4. *Click* **Select File**. | *Click* **Select File** to choose the updated vendor import file. |
| 5. *Select* the updated file. | Select the updated **AMCSDataImp_VendTable** Excel file prepared in 1.4 Update the Vendor File with SBI Tool Results. |
| 6. *Click* **OK**. | *Click* **OK** to upload and import the file into D365. |
| 7. *Review* the import result. | Review the import result or the import log once the upload completes. Confirm the file has processed successfully, with no errors to correct. |
| 8. *Check* the processed line count. | Compare the total and processed line counts in the import log.<br>**Note:** The total line count includes the header row, and the processed line count counts the vendor rows, so a difference of one is expected. If the difference is greater than one, investigate before continuing. |
| 9. OPTIONAL: *Resolve* the import errors. | If errors are displayed, review the error details, correct the updated **AMCSDataImp_VendTable** file, and import it again. |
| 10. *Confirm* the **SmallBusiness** flag update. | Confirm that the SmallBusiness flag has been updated in D365, by reviewing a sample of the updated vendor records or by exporting the vendor data again. |
| *PROCESS COMPLETE* | Outcomes:<br>• The updated vendor data is imported into D365, and the SmallBusiness flag is updated for PTRS reporting.<br>• Next: 2. Generate Invoice Statistics in D365. |

### 2. Generate Invoice Statistics in D365

##### Description

Generating invoice statistics prepares the invoice and payment data PTRS reporting needs.

The PTRS Owner opens the **Statistics on invoices** page, enters the reporting period, applies the posting profile, selects the vendor groups and adds the in-scope entities through cross-company selection.

The statistics are calculated before the PTRS report is generated, because the report uses them for the selected period. If the date range, posting profile, vendor groups or cross-company entities are wrong, the PTRS output may be incomplete or inaccurate.

##### Responsibility
- The PTRS Owner generates the invoice statistics in D365, after confirming the reporting period, posting profile, vendor group exclusions and cross-company entities.

##### Initiation
- After the vendor data has been reviewed and the SmallBusiness flag updated (1. Maintain Small Business Vendor Data).

##### Procedure

Complete these steps to calculate the invoice statistics for the reporting period:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The vendor data is updated (1. Maintain Small Business Vendor Data).<br>• The reporting period **From date** and **To date** are confirmed.<br>• The vendor groups to include, and the excluded vendor groups, are confirmed.<br>• The cross-company entities are confirmed.<br>Responsibility:<br>• This step is performed by the PTRS Owner. |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, *click* **Modules**. |
| 3. *Navigate* to the **Statistics on invoices** page. | From the **Navigation Pane**, *select*:<br>• Accounts payable<br>• Periodic tasks<br>• Statistics on invoices |
| 4. *Click* **Calculate statistics**. | On the Action Pane, *click* **Calculate statistics**. The **Calculate statistics** dialog opens. |
| 5. *Enter* the reporting period dates. | In **From date**, *enter* the first day of the reporting period, and in **To date** the last day: **1 January** to **30 June**, or **1 July** to **31 December**. |
| 6. *Enter* the **Posting profile**. | *Enter* **DEF** in **Posting profile**.<br>**Note:** Do not use another posting profile without confirmation. |
| 7. *Set* the **Vendor group** filter. | Include every relevant vendor group except those excluded from PTRS: intercompany vendors, government agencies and any other excluded groups. `[[Q04] G330-04]`<br>**Note:** Exclusion is applied at vendor group level. See Vendor group exclusions in Part 1 > Key concepts. |
| 8. *Click* **Cross company**. | In the **Calculate statistics** dialog, *click* **Cross company** to open the cross-company selection. |
| 9. *Add* the in-scope entities. | Select each in-scope AU entity that is not the run entity. <mark>The entity list is to be confirmed: the earlier draft lists 100A, 101A, 173A, 229A and 238A (ADO 7700), and 1.1 lists 15 entities.</mark> `[[Q05] G330-05]`<br>**Note:** Entities can be added one at a time, or by filling an Excel list and pasting it into the cross-company selection. |
| 10. *Add* the vendor groups for each entity. | For each entity added, enter the vendor groups to include. The selection can be pasted from Excel. `[G330-07]` |
| 11. *Click* **OK**. | *Click* **OK** to apply the cross-company selection. D365 calculates statistics across the run entity and the entities you added. <mark>Whether the report ignores statistics data that is not deleted is to be confirmed in report testing.</mark> `[G330-08]` |
| 12. *Confirm* the statistics were calculated. | The message **Statistics was updated for** *n* **invoices** is displayed. Confirm that statistics have been calculated for the expected entities and vendor groups. |
| *PROCESS COMPLETE* | Outcomes:<br>• Invoice statistics are calculated for the reporting period across the in-scope entities.<br>• Next: 3. Generate PTRS Reports in D365. |

### 3. Generate PTRS Reports in D365

<mark>Held until the PTRS report testing and config changes are complete: the PTRS processing parameters (step 8), the Dataset step (step 10), the report parameters (step 13) and the review of the Datasets tab (step 17). `[G330-09]`</mark>

##### Description

Generating the PTRS report creates the D365 output for PTRS review and consolidation, after invoice statistics have been calculated for the reporting period.

The PTRS Owner uses the **Payment times report** function to delete the previous report if needed, run **PTRS processing** for the reporting period, and run the **PTRS report** with the correct format mapping. The format mapping determines the structure of the exported report, so selecting the right one is critical.

The report is saved to your Downloads folder, and is reviewed before it is used for consolidation.

##### Responsibility
- The PTRS Owner generates the PTRS report in D365, after confirming that invoice statistics have been calculated and that the report parameters are correct.

##### Initiation
- After invoice statistics have been calculated for the reporting period (2. Generate Invoice Statistics in D365).

##### Procedure

Complete these steps to generate the PTRS report:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• Invoice statistics are calculated for the reporting period (2. Generate Invoice Statistics in D365).<br>• The reporting period **From date** and **To date** are confirmed.<br>• It is confirmed whether the previous report needs to be deleted.<br>Responsibility:<br>• This step is performed by the PTRS Owner. |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, *click* **Modules**. |
| 3. *Navigate* to the **Statistics on invoices** page. | From the **Navigation Pane**, *select*:<br>• Accounts payable<br>• Periodic tasks<br>• Statistics on invoices |
| 4. *Click* **Payment times report**. | On the Action Pane, *click* **Payment times report**. The **Payment times report** page opens. |
| 5. *Select* the previous report entry. | Select the last (previously generated) report entry in the list. |
| 6. OPTIONAL: *Click* **Delete**. | *Click* **Delete** to remove the previous report entry, and confirm the prompt. |
| 7. *Click* **PTRS processing**. | *Click* **PTRS processing**. The **PTRS processing** pane opens. |
| 8. *Enter* the **From date** and **To date**. | Enter the reporting period dates. They match the dates used in 2. Generate Invoice Statistics in D365. |
| 9. *Click* **OK**. | *Click* **OK** to run PTRS processing for the reporting period. |
| 10. OPTIONAL: *Click* **Dataset**. | When to use **Dataset** is confirmed in report testing. |
| 11. *Click* **PTRS report**. | *Click* **PTRS report** to open the report dialog. |
| 12. *Select* the **Format mapping**. | In **Format mapping**, *select* **WTG_Payment times - PTRS 2024 (AU)**.<br>**Important:** Always select the WTG_Payment times format. Do not use an older version, if one is listed. |
| 13. *Confirm* the report parameters. | Review the other report parameters, which are confirmed in report testing. |
| 14. *Click* **OK**. | *Click* **OK** in the report dialog. A confirmation prompt may appear. |
| 15. *Click* **OK** on the confirmation prompt. | *Click* **OK** to run the report. D365 generates the Excel file. |
| 16. *Open* the generated file. | Open your **Downloads** folder and confirm the file has been saved. It is named **Standard Payment Times Report**. |
| 17. *Review* the **Datasets** tab. | Open the **Datasets** tab in the file. What to check here is confirmed in report testing. |
| *PROCESS COMPLETE* | Outcomes:<br>• The Standard Payment Times Report is generated and saved.<br>• Next: 4. Review and Validate PTRS Report Output. |

### 4. Review and Validate PTRS Report Output

##### Description

Reviewing and validating the PTRS output makes sure the exported report is complete, accurate and ready for consolidation, after it has been generated and exported from D365.

The PTRS Owner reviews the entity and reporting period details, checks the TCP and SBTCP datasets, and confirms that the required fields are populated: small business supplier data, payment times, RCTI data and the other key fields. Any gap, error or unexpected result is investigated before the report is used in the wider PTRS submission.

##### Responsibility
- The PTRS Owner reviews and validates the PTRS output.
- The Accounts Payable Manager (BPO) validates the report before consolidation.

##### Initiation
- After the PTRS report has been exported from D365 (3. Generate PTRS Reports in D365).

##### Procedure

Complete these steps to review and validate the PTRS output:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The **Standard Payment Times Report** is saved in your Downloads folder (3. Generate PTRS Reports in D365).<br>Responsibility:<br>• This step is performed by the PTRS Owner. |
| 1. *Open* the **Standard Payment Times Report** file. | In your **Downloads** folder, double-click the file to open it in Excel. |
| 2. *Review* the report sections. | The report contains these sections:<br>• **Entity Details:** Entity Name, ABN, ACN, ARBN.<br>• **Report Details:** the reporting period start and end dates.<br>• **Approver:** the responsible member name and approval date.<br>• **Payment Practices**<br>• **Payment Terms**<br>• **Payment Times:** the most common payment term, the average, median, 80th and 95th percentile payment times, and the distribution (within 30, 31 to 60, and over 60 days).<br>• **Miscellaneous:** supply chain finance arrangements, procurement process fees, Peppol-enabled procurement percentage.<br>• **Report comments**<br>• **Datasets:** the TCP and SBTCP datasets. |
| 3. *Open* the **Datasets** tab. | *Click* the **Datasets** tab in the workbook. |
| 4. *Check* the TCP dataset fields. | Confirm the TCP dataset holds the expected fields:<br>• Payer Name, Payer ABN/ACN/ARBN.<br>• Payee Name, Payee ABN.<br>• Payment Date, Payment Amount.<br>• Credit Card Payment Y/N, eInvoice Enabled Payment Y/N.<br>• Partial Payment Y/N.<br>• Invoice Date, Invoice Receipt Date (if known).<br>• Payment Terms.<br>• RCTI Y/N.<br>• Small Business Payee Y/N.<br>• Payment Time. |
| 5. *Check* the vendor exclusions. | Confirm that intercompany, government and any other excluded vendor groups do not appear in the TCP dataset. |
| 6. *Flag* any RCTI issues. | RCTI Y/N is maintained by hand at vendor level. If a vendor in the dataset is suspected of raising both RCTI and non-RCTI invoices, flag it with the Accounts Payable Manager. <mark>The RCTI validation step is confirmed once the transaction-level RCTI user story is closed.</mark> `[G330-10]` |
| 7. *Check* the SBTCP dataset. | In the **Datasets** tab, confirm that every row of the SBTCP dataset has **Small Business Payee** set to **Yes**, and that the vendors listed match the small business ABNs returned by the SBI Tool (1.4 Update the Vendor File with SBI Tool Results). |
| 8. *Check* the partial payment treatment. | Where several payments settle one trade credit arrangement, confirm that only the payment that settles the full amount appears in the SBTCP dataset. <mark>The partial payment treatment is confirmed once ADO 9361 and 10642 are deployed.</mark> `[G330-11]` |
| 9. *Send* the report to the BPO for validation. | Send the validated workbook to the Accounts Payable Manager. Once they approve it, the report is ready for consolidation. |
| 10. *Consolidate* the D365 output. | The PTRS Owner consolidates the D365 output with the outputs from WiseTech's other ERPs and the EMS. |
| 11. *Submit* the consolidated dataset. | Once the dataset is confirmed, the consolidated PTRS report is submitted to the Payment Times Reporting Portal.<br>**Note:** This activity is outside D365 and is included for completeness only. |
| *PROCESS COMPLETE* | Outcomes:<br>• The PTRS output is validated by the Accounts Payable Manager and ready for the consolidated PTRS submission. |

---

## Part 3: Reports (PTRS)

##### Overview

These reports and outputs support PTRS reporting.

##### Statistics on invoices

| Navigation | Description |
|---|---|
| • Accounts payable<br>• Periodic tasks<br>• Statistics on invoices | The invoice and payment statistics that feed the PTRS report, filtered by reporting period, posting profile, vendor group and cross-company selection. |

##### Payment times report

| Navigation | Description |
|---|---|
| • Accounts payable<br>• Periodic tasks<br>• Statistics on invoices<br>• Payment times report | The payment times reports generated from the calculated statistics. PTRS processing and the PTRS report are run from here. |

##### Standard Payment Times Report

| Navigation | Description |
|---|---|
| • Accounts payable<br>• Periodic tasks<br>• Statistics on invoices<br>• Payment times report<br>• PTRS report | The Excel PTRS output, with the entity, reporting period and payment times details and the TCP and SBTCP datasets, used for PTRS review and consolidation. |

---

## Additional Resources
