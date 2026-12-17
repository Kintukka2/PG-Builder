# PG-510 EU Sales List: Markdown preview

Preview of [`CLAUDE-510-EU Sales List PG v0.1.docx`](CLAUDE-510-EU%20Sales%20List%20PG%20v0.1.docx), built from the Word file by [`build/to_md.py`](build/to_md.py). The Word file is the editable source (PG-Rules 2.2); the cover, the Contents and Additional Resources are in the Word file only. Markers such as `[[Q01] G510-01]` show where a review comment sits; the items are in the [validation register](510-EU-Sales-List-Validation.md).

---

## Part 1: What do I need to know? (EU Sales List)

### High-level process

##### Part Description

The **EU sales list** (the recapitulative statement; *yhteenvetoilmoitus* in Finland) reports a legal entity's sales of goods and services to customers in other EU countries, by the customer's country and VAT number. It supports the review, approval and submission of the statement, and reconciliation to the VAT return.

In D365 the Tax team **transfers** the period's transactions into the EU sales list, then generates the **EU sales list file** for the reporting period. The Tax team then uses the file as required; what it does with the file outside D365 is not part of this guide.

Which transactions appear, and the country code they show, depend on two **mappings** set up when the legal entity went live. This guide also shows how to check them when a transaction is missing or a code is blank or wrong.

> **Note:** The EU sales list is live for the Finland legal entity (348) only. When other European legal entities go live, the EU sales list is in the same place in D365; any differences for those countries will be added to this guide.

##### Initiation
- A monthly reporting period has ended, and the EU sales list for that month is due. `[[Q05] G510-05]`

##### Stream

The EU sales list forms part of the **Tax stream**, in the **Indirect Tax** process area.

| Stream | Process Area | Key Roles |
|---|---|---|
| **Tax** | Indirect Tax (EU Sales List) | • Tax team<br>• BAU Support team |

##### Process

The high-level process is as follows:

| # | Action | Who | When | Where |
|---|---|---|---|---|
| 1 | Prepare the EU Sales List | Tax team | Each month, after the reporting period ends. | **D365** |
| 2 | Troubleshoot the EU Sales List | Tax team | When an expected transaction is missing from the EU sales list, or a country code is blank or wrong. | **D365** |

### Roles and responsibilities

##### Overview

The Tax team transfers the transactions, generates the EU sales list file and uses it. When a transaction is missing or a code is wrong, the Tax team checks the mappings, and can ask the BAU Support team for help. `[[Q06] G510-06]`

| **Tasks / Business Roles** | **Tax team** | **BAU Support team** |
|---|---|---|
| 1. Prepare the EU Sales List | R |  |
| 1.1 Transfer Transactions to the EU Sales List | R |  |
| 1.2 Generate the EU Sales List File | R |  |
| 2. Troubleshoot the EU Sales List | R | I |
| 2.1 Check the VAT Country Code of a Country | R | I |
| 2.2 Check the EU Classification of a Country | R | I |

*R = Responsible; I = Informed

### Key concepts

##### Overview

This section explains the **key concepts for the EU sales list**: what the transfer does, the two mappings that decide what the list shows, and why a mapping must be in place before a transaction is created.

##### Transfer and Reporting

The EU sales list is prepared in two actions on the **EU sales list** page:

| Action | What it does |
|---|---|
| 1. **Transfer** | Brings the transactions of the selected reporting types (for Finland, **Item** for goods and **Service** for services) into the EU sales list. |
| 2. **Reporting** | Generates the EU sales list for a reporting period, as an Excel file and a report. |

##### The Two Mappings

Two mappings, both under **Tax** > **Setup**, drive the EU sales list. They are set up when a legal entity goes live and are not changed for each run; most problems with the list are traced to one of them.

| Mapping | Where | What it decides |
|---|---|---|
| **EU classification** | **Foreign trade parameters** > **Country region properties** | Whether each country is **EU** or **domestic** for the legal entity. Only transactions with a country classified as EU appear in the list.<br>Finland is domestic for the Finland legal entity, so domestic sales are left out. |
| **VAT country code** | **Sales tax** > **Country region parameter** | The VAT country code shown in column C of the EU sales list file, from the customer's country.<br>For example, a customer in Austria (**AUT**) shows **AT**, and a customer in Germany shows **DE**. |

> **Important:** A transaction is picked up only if its country was mapped **when the transaction was created**. Adding the mapping afterwards does not bring that transaction into a later EU sales list. `[[Q03] G510-03]`

##### The EU Sales List File

Reporting produces an **Excel file**, which is the EU sales list for the period. Column C shows the VAT country code of each customer's country. Once the file is produced, the EU sales list in D365 is complete, and the Tax team uses the file as required.

---

## Part 2: How do I do it? (EU Sales List)

### 1. Prepare the EU Sales List

##### Description

The **Prepare the EU Sales List** topic covers how the Tax team produces the EU sales list for a month in D365 F&O: transfer the transactions into the EU sales list, then generate the EU sales list file for the reporting period.

##### Responsibility
- Tax team: transfers the transactions, generates the EU sales list file and checks it.

##### Initiation
- A monthly reporting period has ended, and the EU sales list for that month is due.

##### Topic Overview

This topic includes these steps:

| Step | Description |
|---|---|
| 1.1 Transfer Transactions to the EU Sales List | On the **EU sales list** page, click **Transfer**, set **Item** and **Service** to **Yes**, leave the date blank and click **Transfer**.<br>**Output**: The transactions transferred into the EU sales list, ready to report. |
| 1.2 Generate the EU Sales List File | Click **Reporting**, select the month and **Monthly**, set **Generate file** and **Generate report** to **Yes** with a file name, click **OK**, then open the Excel file and check it.<br>**Output**: The EU sales list file for the month, for the Tax team to use. |

#### 1.1 Transfer Transactions to the EU Sales List

##### Procedure

Complete these steps to transfer transactions to the EU sales list:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The reporting period has ended.<br>• Access to the **Tax** module in D365. Your manager requests your D365 profile, which gives you the access you need.<br>Responsibility:<br>• Tax team |
| 1. *Check* the **Entity**. | Confirm you are signed into the Finland legal entity, **348** (top-right). The EU sales list is run in the legal entity that reports it. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **EU sales list** page. `[G510-08]` | From the **Navigation Pane**, *select*:<br>• Tax<br>• Declarations<br>• Sales tax<br>• Foreign trade<br>• EU sales list |
| 4. *Click* **Transfer**. | Click **Transfer** to bring the transactions into the EU sales list. |
| 5. *Set* **Item** to **Yes**. `[[Q01] G510-01]` | Includes sales of goods. |
| 6. *Set* **Service** to **Yes**. | Includes sales of services. |
| 7. *Leave* the date blank. `[[Q02] G510-02]` | With no date, all transactions of the selected reporting types are transferred. |
| 8. *Click* **Transfer**. | Click **Transfer** to run the transfer. |
| *STEP COMPLETE* | • The transactions are transferred into the EU sales list, ready to report.<br>• Continue to 1.2 Generate the EU Sales List File |

#### 1.2 Generate the EU Sales List File

##### Procedure

Complete these steps to generate the EU sales list file:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The transactions for the period are transferred (1.1 Transfer Transactions to the EU Sales List).<br>Responsibility:<br>• Tax team |
| 1. *Click* **Reporting**. | On the **EU sales list** page, click **Reporting**. |
| 2. *Enter* the reporting **parameters**. `[G510-07]` | Enter the parameters for the month:<br>***Field** │ **What to do***<br>◦ Reporting period: *Select the month to report, for example ***November***.*<br>◦ Period type: *Select ***Monthly***.*<br>◦ From date and To date: *Leave the default: the first to the last day of the month, for example 1 November to 30 November.*<br>◦ Generate file: *Select ***Yes***.*<br>◦ File name: *Enter a name for the file that includes the month, for example **November EU sales**.*; <mark>File naming convention to be confirmed by the Tax team.</mark><br>◦ Generate report: *Select ***Yes***, and enter a name for the report.* |
| 3. *Leave* **Records to include** and **Run in the background**. | Leave both sections as they are: the Finland legal entity has a low volume of transactions, so the report runs straight away.<br>**Note:** For a large volume of transactions, use **Run in the background** to run the report as a batch job: give it a name so you can find it, and schedule it. |
| 4. *Click* **OK**. | Click **OK** to generate the EU sales list.<br>***If…** │ **Then…***<br>◦ The browser blocks a pop-up window and nothing is generated.: *Allow pop-ups for D365 in the browser.*; *Click ***OK*** again: the parameters are kept.*<br>◦ The Excel file is produced.: *Continue to the next step.* |
| 5. *Open* the **Excel file**. | Open the Excel file D365 produced. It is the EU sales list for the month. |
| 6. *Check* the **EU sales list**. | Check that the transactions you expect are listed, and that column C shows a VAT country code for each.<br>***If…** │ **Then…***<br>◦ A code in column C is blank or wrong.: *Continue to **2.1 Check the VAT Country Code of a Country**.*<br>◦ An expected transaction is missing.: *Continue to **2.2 Check the EU Classification of a Country**.*<br>◦ The list is complete and correct.: *The EU sales list is ready for the Tax team to use.* |
| *PROCESS COMPLETE* | Outcomes:<br>• The EU sales list file for the month is produced and checked, for the Tax team to use as required. |

### 2. Troubleshoot the EU Sales List

##### Description

The **Troubleshoot the EU Sales List** topic covers how the Tax team checks the two mappings behind the EU sales list (see The Two Mappings) when a country code in the file is blank or wrong, or an expected transaction is missing. The mappings were set up when the legal entity went live; they are checked, not set up again, for each run.

##### Responsibility
- Tax team: checks the mappings and maintains them.
- BAU Support team: helps the Tax team when a mapping needs to be corrected.

##### Initiation
- A country code in column C of the EU sales list file is blank or wrong, or an expected transaction is missing (1.2 Generate the EU Sales List File).

##### Topic Overview

This topic includes these steps:

| Step | Description |
|---|---|
| 2.1 Check the VAT Country Code of a Country | Optional. On **Tax** > **Setup** > **Sales tax** > **Country region parameter**, find the customer's country and check the VAT country code mapped to it.<br>**Output**: The customer's country confirmed as mapped to the right VAT country code, or the mapping to correct. |
| 2.2 Check the EU Classification of a Country | Optional. On **Tax** > **Setup** > **Foreign trade** > **Foreign trade parameters**, open **Country region properties**, find the country and check it is classified as EU.<br>**Output**: The country confirmed as EU, or the classification to correct. |

#### 2.1 Check the VAT Country Code of a Country

##### Procedure

Complete these steps to check the VAT country code of a country:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A country code in column C of the EU sales list file is blank or wrong.<br>• The customer's country.<br>Responsibility:<br>• Tax team |
| 1. *Check* the **Entity**. | Confirm you are signed into the Finland legal entity, **348** (top-right). The EU sales list is run in the legal entity that reports it. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Country region parameter** page. | From the **Navigation Pane**, *select*:<br>• Tax<br>• Setup<br>• Sales tax<br>• Country region parameter |
| 4. *Find* the customer's **country**. | Find the row for the customer's country, for example **AUT** for Austria. |
| 5. *Check* the **VAT country code**. `[[Q04] G510-04]` | Check the code mapped to the country, for example **AT** for **AUT**. This is the code column C shows.<br>***If…** │ **Then…***<br>◦ The country has no code, or the wrong one.: *Correct the mapping, or ask the BAU Support team for help: **Raise a D365 support ticket**.*; <mark>Who corrects the mapping, and how, to be confirmed.</mark><br>◦ The country has the right code.: *Check the customer's country and VAT ID on the customer record.* |
| *PROCESS COMPLETE* | Outcomes:<br>• The customer's country is mapped to the right VAT country code, or the correction is raised. |

#### 2.2 Check the EU Classification of a Country

##### Procedure

Complete these steps to check the EU classification of a country:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• An expected transaction is missing from the EU sales list file.<br>• The country of the transaction's customer.<br>Responsibility:<br>• Tax team |
| 1. *Check* the **Entity**. | Confirm you are signed into the Finland legal entity, **348** (top-right). The EU sales list is run in the legal entity that reports it. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Foreign trade parameters** page. | From the **Navigation Pane**, *select*:<br>• Tax<br>• Setup<br>• Foreign trade<br>• Foreign trade parameters |
| 4. *Open* **Country region properties**. | Open **Country region properties**, which lists each country and its classification for the legal entity. |
| 5. *Find* the **country**. | Find the row for the customer's country. |
| 6. *Check* the **classification**. | Check that the country is classified as **EU**. Finland is classified as domestic for the Finland legal entity.<br>***If…** │ **Then…***<br>◦ The country is not classified as EU.: *Correct the classification, or ask the BAU Support team for help: **Raise a D365 support ticket**.*; *Transactions created before the correction are not picked up (see **The Two Mappings**).*<br>◦ The country is classified as EU.: *Check that the transaction was created after the country was classified as EU.*; *Check that it has a reporting type you transferred (**1.1 Transfer Transactions to the EU Sales List**).* |
| *PROCESS COMPLETE* | Outcomes:<br>• The country is confirmed as EU, or the correction is raised. |

---

## Part 3: Reports (EU Sales List)

##### Overview

This report gives quick access to the EU sales list, which this guide prepares.

##### EU Sales List

| **Navigation** | **Description** |
|---|---|
| • Modules<br>• Tax<br>• Declarations<br>• Sales tax<br>• Foreign trade<br>• EU sales list | The EU sales list for a reporting period, generated as an Excel file and a report (see 1.2 Generate the EU Sales List File). |

---

## Additional Resources
