# Bank Reconciliation Procedure Guide

> **v1.4: v1.3 as approved by Ken Lee for the R2R BPOs (ADO 10383), on master template 2.4. Published on the Training Hub, 17 December 2026.**
>
> Markdown preview of the Word guide [`CLAUDE-410-Bank Reconciliation PG v1.4.docx`](CLAUDE-410-Bank%20Reconciliation%20PG%20v1.4.docx), generated from it. The Word file is the editable source (PG-Rules 2.2); this preview is updated after the Word file changes. Open items are in the [validation register](410-Bank%20Reconciliation-Validation.md).
>
> The fixed template content (cover, Contents, *About this guide*, *Additional Resources*) is not repeated here. Screenshots are in the Word file only. Nested tables show as one line per row, and navigation paths with ›.

**Version history**

| ID | Date | Author/s | BPO | Description of change |
|---|---|---|---|---|
| 1.0 | September 2026 | Robie Cochon;<br>Daniel Moreira | Sarah Ge;<br>Joe Turner | First Version |
| 1.1 | November 2026 | Robie Cochon; Daniel Moreira | Sarah Ge; Joe Turner | Review draft |
| 1.2 | November 2026 | Robie Cochon; Daniel Moreira | Sarah Ge; Joe Turner | PG owner updates (draft) |
| 1.3 | December 2026 | Robie Cochon; Daniel Moreira | Sarah Ge; Joe Turner | Review comments and SME answers (draft) |
| 1.4 | December 2026 | Ken Lee; Daniel Moreira | Sarah Ge; Joe Turner | Approved; template 2.4 (final) |

---

## Part 1: What do I need to know? (Bank Reconciliation)

### High-level process

##### Part Description

Compare bank statement transactions and balances with D365 bank and general ledger records. This guide covers Treasury Automation Suite (TAS), as well as the Advanced and Simple reconciliation methods, the operational handoffs that support matching, reconciliation corrections and month-end reporting.

##### Initiation

Bank statements and the related posted transactions are available for daily reconciliation, or the reporting period is ready for month-end reconciliation and review.

##### Stream

| Stream | Process Area | Key Roles |
|---|---|---|
| R2R | Cash and Bank Management /<br>Bank Reconciliation | • Bank Reconciler<br>• Receipting / Accounts Payable<br>• Ledger Owner |

##### Process

The high-level process is as follows:

| # | Action | Who | When | Where |
|---|---|---|---|---|
| **1** | [Reconcile Using Treasury Automation Suite](#1-reconcile-using-treasury-automation-suite) | Bank Reconciler | Daily, once the TAS statement and related operational postings are available | **D365 F&O** |
| **2** | [Reconcile Using the Advanced Method](#2-reconcile-using-the-advanced-method) | Bank Reconciler | When the bank statement is available; complete the reconciliation at month-end | Bank portal, Excel, and **D365 F&O** |
| **3** | [Reconcile Using the Simple Method](#3-reconcile-using-the-simple-method) | Bank Reconciler | For each available statement; complete all statements through month-end | Bank portal, Excel, and **D365 F&O** |
| **4** | [Correct Matches and Reconciliations](#4-correct-matches-and-reconciliations) | Bank Reconciler | As required, when an error is identified and the period remains open | **D365 F&O** |
| **5** | [Run and Review Bank Reconciliation Reports](#5-run-and-review-bank-reconciliation-reports) | Bank Reconciler | As required for vendor-payment matching; weekly for reconciliation monitoring; at month-end after reconciliation is complete | **D365 F&O** |

### Roles and responsibilities

##### Overview

The Bank Reconciler reviews statements, checks proposed journals, matches posted transactions, investigates differences and prepares reconciliation support. Receipting and Accounts Payable teams post their own customer and vendor transactions.

| **Tasks / Business Roles** | **Bank Reconciler** |
|---|---|
| [1. Reconcile Using Treasury Automation Suite](#1-reconcile-using-treasury-automation-suite) | R |
| [1.1 Review the Bank Statement](#11-review-the-bank-statement) | R |
| [1.2 Review and Post Proposed Journals](#12-review-and-post-proposed-journals) | R |
| [1.2.1 When no proposed journal exists](#121-when-no-proposed-journal-exists) | R |
| [1.3 Match Posted Transactions](#13-match-posted-transactions) | R |
| [1.4 Complete TAS Reconciliation](#14-complete-tas-reconciliation) | R |
| [2. Reconcile Using the Advanced Method](#2-reconcile-using-the-advanced-method) | R |
| [2.1 Prepare the BAI2 File](#21-prepare-the-bai2-file) | R |
| [2.2 Import and Confirm Bank Statements](#22-import-and-confirm-bank-statements) | R |
| [2.3 Match and Complete the Monthly Worksheet](#23-match-and-complete-the-monthly-worksheet) | R |
| [3. Reconcile Using the Simple Method](#3-reconcile-using-the-simple-method) | R |
| [3.1 Obtain the Bank Statement](#31-obtain-the-bank-statement) | R |
| [3.2 Clear Transactions and Reconcile the Account](#32-clear-transactions-and-reconcile-the-account) | R |
| [4. Correct Matches and Reconciliations](#4-correct-matches-and-reconciliations) | R |
| [4.1 Unmatch TAS Proposals and Receipts](#41-unmatch-tas-proposals-and-receipts) | R |
| [4.2 Remove Other TAS Matches](#42-remove-other-tas-matches) | R |
| [4.3 Unmatch Advanced Transactions](#43-unmatch-advanced-transactions) | R |
| [4.4.1 Reverse a Reconciliation (TAS)](#441-reverse-a-reconciliation-tas) | R |
| [4.4.2 Reverse a Reconciliation (Advanced Method)](#442-reverse-a-reconciliation-advanced-method) | R |
| [4.5 Delete an Open Duplicate Statement](#45-delete-an-open-duplicate-statement) | R |
| [5. Run and Review Bank Reconciliation Reports](#5-run-and-review-bank-reconciliation-reports) | R |
| [5.1 AP EFT+ Audit Report](#51-ap-eft-audit-report) | R |
| [5.2 Review Bank/GL Statement Reconciliation](#52-review-bankgl-statement-reconciliation) | R |
| [5.3 Run the TAS Bank Account Reconciliation Summary](#53-run-the-tas-bank-account-reconciliation-summary) | R |
| [5.4 Run the Advanced Month-End Reconciliation Report](#54-run-the-advanced-month-end-reconciliation-report) | R |
| [5.5 Run the Simple Month-End Date Range Summary](#55-run-the-simple-month-end-date-range-summary) | R |

### Key concepts

##### Overview

The D365 bank reconciliation method assigned to each bank account is assessed based on business requirements and integration feasibility. Users should follow the assigned method as part of the business process.

TAS is the primary method, Advanced method is used where TAS integration is not feasible, and Simple method is the basic manual method when the former two methods are not applicable.

##### Three reconciliation methods

| Method | Statements and intended use |
|---|---|
| • **Treasury Automation Suite (TAS)** | SKSoft automation within D365. Statements arrive automatically and configured rules propose journals or settlements. Primary method. |
| • **Advanced** | Download statements, convert them with the approved BAI2 Reconstructor, then import and manually match them in D365. No matching rules or automatic journal proposals are used in this process. |
| • **Simple** | Download the bank transaction listing and closing balance. Enter the statement balance in D365 and manually clear matching posted transactions. |

##### Before you begin

You need D365 access to the bank module and TAS where applicable, the required journal names and types, and bank portal access for Advanced or Simple reconciliation. You must understand manual journal processing, the chart of accounts and financial dimensions. Your manager requests your D365 profile, which gives you the access you need.

##### New bank account readiness

System Administration manages bank account setup and the approved reconciliation configuration. Before the first reconciliation, confirm that the bank account exists in D365 and that its assigned method is available. [Raise a D365 support ticket](https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=hTlJi7ThlUut5pisr9vbAW3nO37qt5xOuxzkvF2Oy7BUNzZWVEhZMzBDWjFPRlNQVEFGVVpSNjJRUiQlQCN0PWcu) with the BAU Support team for any missing setup. Do not create an alternative reconciliation method or maintain e-banking details as part of this process.

**How to know which bank reconciliation method to use?**

The bank reconciliation method assigned to a bank account is **not selected by the end users**. Instead, it is *reviewed and assessed on bank account level by the D365 Project team* based on business requirements, system capabilities, integration feasibility, and operational considerations. Following this assessment, the most appropriate reconciliation method is recommended and configured as part of bank account set up in D365.

Bank account set up and configuration in D365 are managed by *D365 System Administration Team*, including the configuration of the approved reconciliation method. Users are therefore required to follow the reconciliation method assigned to the bank account and **must not change or use an alternative method without prior review and approval** from the appropriate stakeholders.

##### Daily statement and posting flow

Bank statement → D365 bank records → Bank Reconciler checks and matches → month-end support → Ledger Owner review.

Receipting and Accounts Payable postings → D365 bank transactions → the same reconciliation. The Bank Reconciler depends on both a complete statement and complete operational postings; one does not replace the other.

TAS receives bank statements automatically each day. Configured rules compare imported items with open invoices, payments and ledger accounts and generate proposals where a rule applies. The Bank Reconciler reviews those proposals before posting. A missing or incomplete statement prevents a reliable reconciliation: [Raise a D365 support ticket](https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=hTlJi7ThlUut5pisr9vbAW3nO37qt5xOuxzkvF2Oy7BUNzZWVEhZMzBDWjFPRlNQVEFGVVpSNjJRUiQlQCN0PWcu) with the BAU Support team promptly, and resolve the import issue before continuing.

##### Journal processing shared by all methods

Use the **Bank Reconciliation Journal (BANKREC)** for applicable bank entries. Customer and vendor payments remain with their operational teams. For Advanced or Simple intercompany settlement, use the **CPJL / VPJL Intercompany** process. Follow [402 Daily General Journal](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/402-Daily%20General%20Journal%20PG.pdf) for journal preparation, validation and posting; this guide covers the reconciliation-specific checks and matching.

[402 Daily General Journal](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/402-Daily%20General%20Journal%20PG.pdf)

[433 Foreign Currency Revaluation](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/433-Foreign%20Currency%20Revaluation%20PG.pdf)

##### Cross-functional touchpoints

Bank reconciliation is dependent on several upstream operational processes. The table below summarizes the key bank-related transactions that feed into the reconciliation process, the stakeholders responsible for initiating and/or posting these transactions, and the activities required by the bank reconciler to finalize the reconciliation.

| **Transaction** | **Operational owner** | **What they do** | **Bank Reconciler Responsibility** |
|---|---|---|---|
| **Customer payments** | • Receipting Officer | Book and match all customer receipts and refunds.<br>Book customer direct debits, including direct debit bounce-backs via **CPJL/Customer Payment Journal** | Match direct debit transactions based on the Accounts Receivable spreadsheet.<br>Flag any pending AR related transaction |
| **External Vendor payments** | • Accounts Payable Team | Book all vendor payments, including vendor payment refunds/rejection using **VPJL/Vendor Payment Journal and VIJCN/** **Vendor Invoice Journal - Credit Note** | Match vendor payments and flag any pending vendor related transaction |
| **Payroll payments** | • Payroll Team | Prepare and submit bank payment files | Prepare and post journals to book payments using **BANKREC/Bank Reconciliation Journal**<br>Raise any variance or pending item |
| **Tax payments and refunds (GST / VAT / PAYG, etc.)** | • Tax Team | Prepare and submit tax liabilities for payment to Accounts Payable Team | Prepare and post journals to book payments using **BANKREC/Bank Reconciliation Journal** .<br>Raise any variance or pending item |
| **Treasury funding** | • Treasury team | Process funding/cash transfers required for cash position management | Prepare and post journals to book treasury fund transfers using **BANKREC/Bank Reconciliation Journal** .<br>Raise any variance or pending item |
| **Intercompany settlements** | • Reporting /Treasury team | Prepare and submit Intercompany balances for settlement to treasury | Apply intercompany settlements against intercompany accounts using **BANKREC Bank Reconciliation Journal (TAS)**<br>**CPJL/VPJL Intercompany (Advanced/Simple Method)**<br>Raise any variance or pending item |
| **Miscellaneous bank transactions e.g. bank charge, interest, CC fees etc.** | • Bank | Automatic charges of bank fee, interest and other bank charges | Validate bank fees against the statement. Prepare and post journal using **BANKREC/Bank Reconciliation Journal** |
| **Credit card and employee expenses payments** | • Accounts Payable Team | Prepare/review credit card and employee expenses payments | Prepare and post journals to book payments using **BANKREC/Bank Reconciliation Journal** .<br>Raised any variances or pending item |
| **One off transactions and other non -recurring journals** | • Various Finance department:<br>• Tax, Restructure (dividends),<br>• Finance Integration/M&A (earnouts),<br>• Treasury (loans, interest on loans) etc. | Review transaction and provide detailed advise on how to post the journal | Prepare and post journals to book payments using **BANKREC/Bank Reconciliation Journal**.<br>Raise any variances or pending item |

---

## Part 2: How do I do it? (Bank Reconciliation)

### 1. Reconcile Using Treasury Automation Suite

##### Description

**TAS** is **SK Soft**'s automation product integrated within D365 that handles bank reconciliation.

**Bank statements are automatically loaded into D365 daily** through **BankFabric**, which securely imports statement files directly from the banks.  If any statements are missing, report it as soon as the issue is identified: [Raise a D365 support ticket](https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=hTlJi7ThlUut5pisr9vbAW3nO37qt5xOuxzkvF2Oy7BUNzZWVEhZMzBDWjFPRlNQVEFGVVpSNjJRUiQlQCN0PWcu) with the BAU Support team.

Once imported, **TAS applies a set of configured automation rules** to evaluate the transactions and compare statement items against open invoices, payments, and GL accounts. When matching criteria are met, TAS automatically generates settlement and journal entry proposals based on the defined rules.  Bank reconciler then reviews these proposed matches and journals within D365 and will either proceed with posting of the proposed journal or manually post a corrected journal. Once posted, the settlements and journals post directly to the GL, completing the reconciliation.

TAS is the **primary method** for bank reconciliation, because,

- The process is automated, eliminating the need for manual bank statement downloads or uploads.
- All bank file transmission is secure, with data encrypted end-to-end via BankFabric
- It's rule-based, meaning matches follow the defined criteria set
- The method supports efficacy, with relevant automation rules being set, this reduces manual matching time and minimizing errors. TAS is integrated within so there's no need to switch between multiple systems

##### Responsibility

- Bank Reconciler: the Accountant from the Reporting team assigned to bank reconciliation.

##### Initiation

- The TAS bank statement has arrived and related operational postings are available.

##### Topic Overview

| Step | Description |
|---|---|
| [1.1 Review the Bank Statement](#11-review-the-bank-statement) | On the **Process bank statements** page, set the **Bank Statement filters** for the account and statement and click **Apply filter**, then check that the **Imported transactions** amount equals the **Unreconciled balance** and **Unmatched balance**. Review each imported transaction's **Amount**, **Note Description** and **Match indicator**.<br>**Output:** the statement's balances are checked, and the transactions that need journal review or matching are identified. |
| [1.2 Review and Post Proposed Journals](#12-review-and-post-proposed-journals) | From **Imported transactions**, open the proposed journal through its **Journal batch number** link and click **Lines**. Check every voucher's accounts, financial dimensions, tax code, amount and description, correct or delete incorrect lines, then **Post** the verified journal.<br>**Output:** correct proposals are posted, and any remaining manual matching or rule maintenance is identified. |
| [1.3 Match Posted Transactions](#13-match-posted-transactions) | On **Process bank statements**, select the imported transaction, open **Transaction reconciliation** and select the posted journals, direct debits or vendor payment batches that make up the bank amount, using the AR spreadsheet or the AP EFT+ audit report. When the **Difference** is **0.00**, click **Post**.<br>**Output:** posted transactions are matched to the bank statement, ready for final reconciliation. |
| [1.4 Complete TAS Reconciliation](#14-complete-tas-reconciliation) | On **Process bank statements**, confirm that every statement item is matched, the **Unreconciled balance** is **0.00** and the **Unmatched count** is **0**, then click **Reconcile statement** and **OK**.<br>**Output:** the TAS statement is reconciled and locked; continue with the reports in [5. Run and Review Bank Reconciliation Reports](#5-run-and-review-bank-reconciliation-reports). |

##### Match indicators

| Match indicator | System status | What this means |
|---|---|---|
| **Green** | Fully matched | The bank transaction has already been matched and posted. |
| **Yellow** | Journal created, not posted | TAS has generated a journal from the bank transaction, but it has not been posted to the ledger yet. |
| **Blue** | Proposed settlement, confirmation required | TAS has identified a possible settlement, for example a customer payment, that has not been confirmed or posted. |
| **Red** | No match found | No proposed journal has been generated by TAS. Manual investigation is required. |

#### 1.1 Review the Bank Statement

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• The account uses TAS and the statement has arrived.<br>• TAS access is available for the relevant company.<br>Responsibility:<br>• Bank Reconciler. |
| 1. *Access* **D365**. | TAS is a global solution. That means that within D365, it can be accessed from any signed in entity. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Process bank statements** page. | From the **Navigation Pane**, *select*:<br>Treasury Automation Suite › Periodic › Bank › Auto-created statements › Process bank statements |
| 4. *Populate* the **Bank Statement filters**. | Apply the relevant filters to the **Bank Statement filters.**<br>*Field \| What to do*<br>**Reconciled**: Set to Unreconciled.<br>**Matched**: Set to Unmatched.<br>**Reconciliation view**: Set to All accounts.<br>**Confidence level**: Set to All.<br>**Company**: Choose the bank account’s company.<br>**Bank account**: Choose the account being reconciled.<br>**Bank statement**: Choose the required statement. This will refresh the page and display the unmatched transactions of the bank selected.<br>**eBankRec customer group id**: Leave blank. |
| 5. *Click* **Apply filter**. | The system should automatically update the **Bank statement balance** below. However to ensure this step is done correctly, clicking Apply filter will force this update. |
| 6. *Check* the **Bank statement balance** section is updated. | Once the above filters have been populated and Apply filter has been clicked, the Bank statement balance section will have the relevant reconciliation information. |
| 7. *Confirm* that the **Imported transactions > Amount** equals the **Unreconciled / Unmatched balances**. | Review the **Imported transactions** to confirm that the **Amount** total equals the **Unreconciled balance** and **Unmatched balance**.<br>**Note:** If the balances do not agree, stop: [Raise a D365 support ticket](https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=hTlJi7ThlUut5pisr9vbAW3nO37qt5xOuxzkvF2Oy7BUNzZWVEhZMzBDWjFPRlNQVEFGVVpSNjJRUiQlQCN0PWcu) with the **BAU Support team**. |
| 8. *Select* an **Imported Transaction**. | Select a line in the Imported transactions grid to reconcile. |
| 9. *Review* the **Amount**. | Check the bank transaction amount. |
| 10. *Review* the **Note Description**. | Identify the transaction’s nature and operational owner. |
| 11. *Review* the **Match indicator**. | Use the Match indicator as a status reference. Review the transaction details and any linked journal proposal to determine the applicable procedure. |
| *STEP COMPLETE* (light blue) | Outcomes:<br>• Statement completeness and balances are checked.<br>• Transactions requiring journal review or matching are identified. |

#### 1.2 Review and Post Proposed Journals

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• The statement has passed [1.1 Review the Bank Statement](#11-review-the-bank-statement)<br>• A proposed journal exists for the selected imported transaction.<br>Responsibility:<br>• Bank Reconciler. |
| 1. *OPTIONAL: Add* the **Journal batch number** column. | Check whether **Imported transactions** shows the **Journal batch number** column:<br>**If…**: ***Then…***<br>**The column is not shown.**: *Click* the **Vertical Ellipsis**. *Click* **Insert column**. *Select* **Journal batch number**. *Click* **Update**.<br>**The column is shown.**: Continue to step 2. |
| 2. *Click* the **Journal Batch Number link**. | Scroll right in **Imported transactions** to the **Journal batch number** column, then click the link to open the proposed journal for the selected transaction. If no journal proposal exists, continue with [1.2.1 When no proposed journal exists](#121-when-no-proposed-journal-exists). |
| 3. *Click* **Lines**. | Click Lines to view the proposed journal and journal lines. |
| 4. *Review* every **Voucher**. | A proposed journal can hold a single voucher, or a batch of vouchers for different bank accounts in the same legal entity. In a batch, review every voucher. Do not post the journal until every voucher has been checked. |
| 5. *Check* the **Ledger Account**. | Confirm the correct posting account. |
| 6. *Check* the **Offset Account**. | Confirm the offset for the bank transaction. |
| 7. *Check* the **Financial Dimensions**. | Verify business unit, cost center and all required dimensions. |
| 8. *Check* the **Tax Code**. | Verify the applicable tax treatment. |
| 9. *Compare* the **Amount** with the **Bank Statement Amount**. | Confirm agreement for the transaction. |
| 10. *Check* the **Description**. | Confirm the transaction is accurately described. |
| 11. *Check* the **Financial Tags**. | Verify applicable tags. |
| 12. *Check* the **Posting Profile**. | Verify it where applicable. |
| 13. *Correct* any **Minor Journal Errors**. | Update the proposed line where the system permits minor changes. Do not post incorrect entries. |
| 14. *Delete* any **Incorrect Journal Lines** that cannot be retained. | For a batch containing correct and incorrect vouchers, remove the incorrect lines rather than posting them. |
| 15. *Click* **Save** after changes. | Save the corrected proposal. |
| 16. *Return* to **Process bank statements**. | Return to the imported transactions. |
| 17. *Refresh* the **Imported Transactions**. | Refresh the page after changing the proposal. |
| 18. *Confirm* the **Deleted Lines** no longer have a **Journal Batch Link**. | Verify the removed proposals are no longer linked. Refer rule changes to the person responsible for D365 TAS. |
| 19. *Open* the **Correct Journal**. | Reopen the retained journal link once every voucher is verified. |
| 20. *Click* **Post**. | Post the verified Journal proposal to the general ledger. |
| 21. *Confirm* the **Posting Result**. | The voucher is recorded and normally matches automatically. Use 1.3 for transactions still requiring matching. |
| *STEP COMPLETE* (light blue) | Outcomes:<br>• Correct proposals are posted.<br>• Remaining manual matching or rule-maintenance needs are identified. |

> **Note:** **Automation rule maintenance:** A proposal needing correction can indicate that its TAS rule requires updating. No proposal can indicate that no rule exists for that transaction type. Refer the requirement to the D365 TAS responsible person. Complete the required manual posting using the shared journal guidance; do not wait for a rule change to create a duplicate proposal.

#### 1.2.1 When no proposed journal exists

> **Note:** If TAS has not proposed a journal for the bank transaction, a manual journal is needed. Prepare and post it as [402 Daily General Journal](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/402-Daily%20General%20Journal%20PG.pdf) describes, then match it to the bank statement in [1.3 Match Posted Transactions](#13-match-posted-transactions).

> **Note:** Where the journal does not post to a subledger, you can start it from the TAS **Process bank statements** page instead, with the steps below. You still complete and post it as that guide describes, and then match it in 1.3.

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• The relevant imported bank transaction has been identified.<br>• No proposed journal exists for the transaction.<br>• The transaction does not require posting to a subledger.<br>Responsibility:<br>• Bank Reconciler. |
| 1. *Select* the **Imported Transaction**. | On the Process bank statements page, select the relevant bank statement transaction in Imported transactions. |
| 2. *Open* **Transaction Reconciliation**. | In the Imported transactions section, select Transaction reconciliation. |
| 3. *Select* **+New**. | Create a new journal using this option only where the transaction does not require posting to a subledger. |
| 4. *Complete* and Post the **Journal**. | Enter, validate and post the journal as [402 Daily General Journal](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/402-Daily%20General%20Journal%20PG.pdf) describes. Posting does not match the journal to the bank transaction: the next step does that. |
| 5. *Match* the **Posted Transaction**. | Return to the bank statement and follow [1.3 Match Posted Transactions](#13-match-posted-transactions). |
| *STEP COMPLETE* (light blue) | Outcomes:<br>• The required journal has been posted.<br>• The posted transaction has been matched to the bank statement using [1.3 Match Posted Transactions](#13-match-posted-transactions). |

#### 1.3 Match Posted Transactions

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• The statement has passed 1.1.<br>• The manual journal or operational payment has already been posted.<br>• AR/AP breakdowns are available where needed.<br>Responsibility:<br>• Bank Reconciler. |
| 1. *Return* to **Process bank statements**. | Use the route and bank statement filters in 1.1. |
| 2. *Identify* the **Posted Transactions** to match. | Use the manual journal, posted direct debit batch or vendor payment batch relevant to the statement item. |
| 3. *Review* the **Supporting Breakdown**. | Use the AR spreadsheet for direct debits. For vendor batches, use AP EFT+ audit report in [5. Run and Review Bank Reconciliation Reports](#5-run-and-review-bank-reconciliation-reports) to identify the invoices in each batch. |
| 4. *Select* the **Imported Transaction**. | Choose the corresponding bank statement line. |
| 5. *Click* **Transaction reconciliation**. | Open the matching window. |
| 6. *Select* the matching **Posted Transaction** or **Batch**. | Select all entries needed to match the bank amount. Receipting books customer direct debits; AP books vendor payments, refunds and rejections. |
| 7. *Compare* **Statement amount** with **Bank transaction sum**. | Check the selected entries fully represent the bank transaction. |
| 8. *Confirm* the **Difference** is **0.00**. | Resolve any difference before posting the match. Use AP batch support to identify FX differences requiring a manual journal. |
| 9. *Click* **Post**. | Record the match. |
| 10. *Confirm* the **Matching Result**. | Check that the transaction is matched. |
| 11. *Repeat* the **Matching Process** for remaining items. | Continue until all relevant manual journals, direct debits and vendor payment batches are matched. |
| *STEP COMPLETE* (light blue) | Outcomes:<br>• Posted transactions are matched to the bank statement.<br>• The statement is ready for final reconciliation. |

#### 1.4 Complete TAS Reconciliation

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• All relevant statement transactions are booked and matched.<br>• Unreconciled balance and unmatched count are zero.<br>Responsibility:<br>• Bank Reconciler. |
| 1. *Return* to **Process bank statements**. | Return to the required bank statement. |
| 2. *Confirm* all **Statement Items** are matched. | Complete remaining journal or matching work first. |
| 3. *Confirm* the **Unreconciled balance** is **0.00**. | Check the statement is ready to close. |
| 4. *Confirm* the **Unmatched count** is **0**. | Check no imported transactions remain unmatched. |
| 5. *Click* **Reconcile statement**. | Use the command in Bank statement balance. |
| 6. *Click* **OK** when prompted. | Confirm reconciliation. |
| 7. *Confirm* the **Statement** is reconciled. | The statement is locked from further changes. Continue with the weekly and month-end reports in [5. Run and Review Bank Reconciliation Reports](#5-run-and-review-bank-reconciliation-reports). |
| *PROCESS COMPLETE* (light green) | Outcomes:<br>• The TAS statement is reconciled.<br>• Weekly / month-end reporting can be completed. |

### 2. Reconcile Using the Advanced Method

##### Description

Prepare bank statements using the approved BAI2 Reconstructor, import and validate the files in D365, and confirm the statements. Create or reopen the monthly reconciliation worksheet, manually match bank statement transactions to posted D365 transactions, resolve outstanding items, and mark the reconciliation as complete.

##### Responsibility

- Bank Reconciler: the Accountant from the Reporting team assigned to bank reconciliation, within their approved D365 access.

##### Initiation

- A statement is available for a bank account assigned the Advanced method.

##### Topic Overview

| Step | Description |
|---|---|
| [2.1 Prepare the BAI2 File](#21-prepare-the-bai2-file) | Outside D365, download the bank statements from the bank portal. In the **BAI2 Reconstructor** workbook, confirm the **Bank Accounts** details, populate the **Transaction Data Drop**, click **Run BaiGen** and check the output details; put more than one generated file into a ZIP file.<br>**Output:** a BAI2 file, or a ZIP file of them, ready to import in 2.2. |
| [2.2 Import and Confirm Bank Statements](#22-import-and-confirm-bank-statements) | On the **Bank statements** page, click **Import statement**, set **Import statement for multiple bank accounts** to **Yes** and **Statement format** to **CSV-to-BAI**, and upload the file. Then **Validate** and **Confirm** the imported statements in chronological order.<br>**Output:** the statements are imported, validated and confirmed, ready for the monthly worksheet. |
| [2.3 Match and Complete the Monthly Worksheet](#23-match-and-complete-the-monthly-worksheet) | On the **Bank reconciliation** page, create or open the month's reconciliation record (**Bank account**, **Cut-off date**) and open the **Worksheet**. **Match** each bank statement transaction with its posted bank transaction, arranging any missing journal first, then click **Mark as reconciled**.<br>**Output:** the month's Advanced reconciliation is marked as reconciled. |

#### 2.1 Prepare the BAI2 File

**Off-system**: this step is completed outside D365, in the bank portal and the BAI2 Reconstructor workbook.

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• The account uses Advanced reconciliation.<br>• Bank portal access and the approved BAI2 Reconstructor are available.<br>Responsibility:<br>• Bank Reconciler. |
| 1. *Download* the **Bank Statements**. | Download the bank statements for the account from the bank portal. |
| 2. *Open* the **BAI2 Reconstructor**. | Open [BAI2 Reconstructor File v1.11.6 (self_cert).xlsm](https://wisetechglobal.sharepoint.com/:x:/r/sites/Atlas/Training/D365%20Templates/BAI2%20Reconstructor%20File%20v1.11.6%20(self_cert).xlsm?d=waf4df3b23475480e8f4be0e238806dd3&csf=1&web=1&e=X3ValR). Follow the **File Instruction** tab. |
| 3. *Confirm* the **Bank Accounts** details. | Check that the **Bank Accounts** details are correct before you add the transaction data. |
| 4. *Populate* the **Transaction Data Drop**. | HSBC data can be copied in the supplied format. Data from other banks must be mapped to the required columns manually. |
| 5. *Click* **Run BaiGen**. | **Run BaiGen** is on **Transaction Source**. |
| 6. *Confirm* the **Output Details**. | Check the output location, company, bank, BSB/account number, opening balance and calculated closing balance before continuing. |
| 7. *Review* the **Generated Files**. | One BAI2 file is produced for each transaction date. |
| 8. *Prepare* the **ZIP File**. | If more than one BAI2 file is produced, prepare a ZIP file that contains them. A single BAI2 file is imported on its own. |
| *STEP COMPLETE* (light blue) | Outcomes:<br>• The BAI2 file, or the ZIP file, is ready to import in 2.2. Import the BAI2 file or ZIP file, not the reconstructor workbook.<br>• [Continue to 2.2 Import and Confirm Bank Statements](#22-import-and-confirm-bank-statements) |

#### 2.2 Import and Confirm Bank Statements

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• The BAI2 files are complete and account details have been checked.<br>• Multiple output files are packaged in a ZIP if required.<br>• The correct legal entity is selected.<br>Responsibility:<br>• Bank Reconciler. |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Bank statements** page. | From the **Navigation Pane**, *select*:<br>Cash and bank management › Bank statement reconciliation › Bank statements |
| 4. *Click* **Import statement**. | In the top-header, click Import statement to open the import parameters. |
| 5. *Set* **Import statement for multiple bank accounts** to **Yes**. | Use the reviewed import configuration; this also supports multiple accounts and entities in one ZIP. |
| 6. *Select* **CSV-to-BAI** as **Statement format**. | Use the configured format for the generated BAI2 files. |
| 7. *Leave* **Bank account** blank. | The reviewed bulk-import configuration identifies accounts from the files. |
| 8. *Click* **Browse**. | Locate the prepared output. |
| 9. *Select* the **BAI2 File** or **ZIP File**. | Use the generated statement output, not a raw bank export. |
| 10. *Click* **Upload**. | Attach the selected file. |
| 11. *Click* **OK**. | Start the import. |
| 12. *Confirm* **Operation completed**. | Check the import result. |
| 13. *Confirm* the **Statement Status** is **Open**. | Imported statements appear on Bank statements pending review. |
| 14. *Select* the **Statements** to validate. | Work in chronological order, including when selecting more than one statement. |
| 15. *Click* **Validate**. | Run the statement checks. |
| 16. *Confirm* **Statement passes validation**. | Resolve validation errors before continuing. Duplicate statements cannot pass validation; use 4.5 to remove an Open duplicate. For any other error: [Raise a D365 support ticket](https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=hTlJi7ThlUut5pisr9vbAW3nO37qt5xOuxzkvF2Oy7BUNzZWVEhZMzBDWjFPRlNQVEFGVVpSNjJRUiQlQCN0PWcu) with the BAU Support team. |
| 17. *Select* the validated **Statements**. | Select the statements ready to become reconciliation sources. |
| 18. *Click* **Confirm**. | Confirm the selected statements. |
| 19. *Confirm* **Status** is **Confirmed**. | The statements become the reconciliation source and are generally locked from editing. |
| *STEP COMPLETE* (light blue) | Outcomes:<br>• Statements are imported, validated and confirmed.<br>• The monthly worksheet can be created or updated. |

#### 2.3 Match and Complete the Monthly Worksheet

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• Statements have passed 2.2.<br>• The relevant posted bank transactions are available.<br>• The account and month-end cutoff are identified.<br>Responsibility:<br>• Bank Reconciler. |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Bank reconciliation** page. | From the **Navigation Pane**, *select*:<br>Cash and bank management › Bank statement reconciliation › Bank reconciliation |
| 4. *Click* **+New** for the first statement of the month. | Create the monthly reconciliation record. If it already exists, select that record and continue to Worksheet. |
| 5. *Select* the **Bank account**. | Choose the account for the new worksheet. |
| 6. *Set* **Cut-off date** to the last day of the month. | Use the reporting period end. |
| 7. *Click* **Save**. | Save the monthly reconciliation record. |
| 8. *Select* the **Reconciliation Record**. | Choose the new or existing record for the account and period. |
| 9. *Click* **Worksheet**. | Open the bank reconciliation worksheet. |
| 10. *Review* the **Bank Statement Transactions**. | The left pane contains imported bank entries. |
| 11. *Review* the **Bank Transactions**. | The right pane contains posted D365 entries waiting to be matched. |
| 12. *Select* a **Bank Statement Transaction**. | Choose a bank entry with an identified match. |
| 13. *Select* the matching **Bank Transaction**. | Choose the corresponding posted D365 entry. |
| 14. *Click* **Match**. | Move the matched entries to Matched transactions. |
| 15. *Repeat* the **Matching Process** for other matches. | Match the remaining related entries. |
| 16. *Arrange* the missing **Journal Posting** where required. | Use the shared journal guidance in Part 1 for fees, payroll and other bank items. Missing customer/vendor postings remain with AR/AP respectively. |
| 17. *Refresh* the **Worksheet** after posting. | The new posted bank entry becomes available in the right pane. |
| 18. *Select* the **Bank Statement Transaction**. | Choose the statement entry corresponding to the newly posted transaction. |
| 19. *Select* the newly posted **Bank Transaction**. | Choose the matching entry in the right pane. |
| 20. *Click* **Match**. | Match the selected entries. |
| 21. *Confirm* all relevant **Transactions** are booked and matched. | Complete remaining items before closing the reconciliation. |
| 22. *Click* **Back**. | Return to the Bank reconciliation page. |
| 23. *Select* the **Reconciliation Record**. | Choose the record just completed. |
| 24. *Click* **Mark as reconciled**. | Start completion. |
| 25. *Click* **Yes** at the confirmation prompt. | Confirm reconciliation now. |
| 26. *Confirm* **Reconciliation completed**. | The record is marked Reconciled and receives a Reconciled date/time. Use [5. Run and Review Bank Reconciliation Reports](#5-run-and-review-bank-reconciliation-reports) for the month-end report. |
| *PROCESS COMPLETE* (light green) | Outcomes:<br>• The Advanced reconciliation is complete.<br>• The month-end reconciliation statement can be retained. |

### 3. Reconcile Using the Simple Method

##### Description

Obtain the bank transaction listing and closing balance, then create or reopen the statement in D365. Compare each bank line with the posted D365 transactions, clear confirmed matches, resolve missing entries, and reconcile the account once the difference is zero.

##### Responsibility

- Bank Reconciler: the Accountant from the Reporting team assigned to bank reconciliation, within their approved D365 access.

##### Initiation

- The bank transaction listing and closing balance are available for an account assigned the Simple method.

##### Topic Overview

| Step | Description |
|---|---|
| [3.1 Obtain the Bank Statement](#31-obtain-the-bank-statement) | Outside D365, download the bank transaction listing from the bank portal in CSV or Excel format, and obtain the bank's closing balance at the statement date.<br>**Output:** the transaction listing and closing balance, ready for 3.2. |
| [3.2 Clear Transactions and Reconcile the Account](#32-clear-transactions-and-reconcile-the-account) | On the **Bank accounts** page, open the account's **Account reconciliation** and create the statement with its **Bank statement date**, **Bank statement** and **Ending balance**. In **Transactions**, **Mark selected as cleared** each D365 transaction on the bank listing, and when the **Unreconciled balance** is **0.00**, click **Reconcile account**.<br>**Output:** the Simple statements are reconciled through month-end. |

#### 3.1 Obtain the Bank Statement

**Off-system**: this step is completed outside D365, in the bank portal.

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• The account uses Simple reconciliation.<br>• Bank portal access is available.<br>Responsibility:<br>• Bank Reconciler. |
| 1. *Download* the **Transaction Listing**. | Download the bank transaction listing from the bank portal, in CSV or Excel format. |
| 2. *Obtain* the **Closing Balance**. | Obtain the bank closing balance as at the statement date. |
| 3. *Keep* the **Transaction Listing**. | Keep the listing to compare with the posted D365 transactions. No bank transaction file is imported for this method. |
| *STEP COMPLETE* (light blue) | Outcomes:<br>• The transaction listing and closing balance are ready for manual reconciliation.<br>• In 3.2, use the statement date and closing balance, and compare each bank line with the posted D365 transactions.<br>• [Continue to 3.2 Clear Transactions and Reconcile the Account](#32-clear-transactions-and-reconcile-the-account) |

#### 3.2 Clear Transactions and Reconcile the Account

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• The CSV/Excel listing and closing balance have been downloaded.<br>• The statement date and bank account are identified.<br>• Operational postings and required manual journals are available.<br>Responsibility:<br>• Bank Reconciler. |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Bank accounts** page. | From the **Navigation Pane**, *select*:<br>Cash and bank management › Bank statement reconciliation › Bank accounts |
| 4. *Select* the **Bank Account**. | Choose the account assigned Simple reconciliation. |
| 5. *Click* **Reconcile**. | Open the reconciliation tab. |
| 6. *Click* **Account reconciliation**. | Open the account’s statements. |
| 7. *Click* **New** for a new statement. | If resuming a statement, select the existing open statement and continue to Transactions. |
| 8. *Enter* **Bank statement date**. | Use the date covered by the downloaded statement. |
| 9. *Enter* **Bank statement**. | Use the statement date as the reference. |
| 10. *Enter* **Ending balance**. | Use the bank’s closing balance at that date. |
| 11. *Click* **Transactions**. | Display unreconciled D365 transactions. This list can include dates outside the current statement period. |
| 12. *Compare* each **Bank Statement Line** with the **D365 Transactions**. | Identify the corresponding entry using the downloaded listing. |
| 13. *Select* the matching **D365 Transaction**. | Choose only the entry represented on the bank statement. |
| 14. *Click* **Mark selected as cleared**. | Mark the selected entry cleared. |
| 15. *Repeat* the **Clearing Process** for other matches. | Clear each confirmed match. |
| 16. *Refer* missing **Customer or Vendor Payments** to **AR/AP**. | The operational team books these payments; do not duplicate its journal. |
| 17. *Arrange* a **Manual Bank Journal** for other missing entries. | Follow the shared BANKREC / journal guidance in Part 1. |
| 18. *Refresh* the **Transaction List** after posting. | Display the newly posted bank entry. |
| 19. *Select* the newly posted **D365 Transaction**. | Match it against the bank listing. |
| 20. *Click* **Mark selected as cleared**. | Clear the newly posted matching entry. |
| 21. *Select* all relevant **Statement Transactions**. | Exclude transactions outside the statement’s date range. |
| 22. *Confirm* the **Unreconciled balance** is **0.00**. | Verify the statement is fully reconciled before completion. |
| 23. *Click* **Reconcile account**. | Complete the account reconciliation. |
| 24. *Confirm* the **Statement** is reconciled. | The statement is locked from further changes. |
| 25. *Repeat* the **Statement Reconciliation** for subsequent statements. | Complete each statement through month-end. A month-end statement is required even with no transactions; in that case, no cleared lines are needed. |
| *PROCESS COMPLETE* (light green) | Outcomes:<br>• The Simple statements are reconciled through month-end.<br>• The date range summary can be produced under [5. Run and Review Bank Reconciliation Reports](#5-run-and-review-bank-reconciliation-reports). |

### 4. Correct Matches and Reconciliations

##### Description

Remove incorrect TAS or Advanced matches, reverse completed reconciliations when further corrections are required, and delete open duplicate statements. Correct the affected transaction and rematch or reconcile it using the relevant method. Unmatching removes the reconciliation link but does not reverse the original posted journal; post a correcting journal where required.

##### Responsibility

- Bank Reconciler: the Accountant from the Reporting team assigned to bank reconciliation, within their approved D365 access.

##### Initiation

- A reconciliation error is identified while the period remains open.

##### Topic Overview

| Step | Description |
|---|---|
| [4.1 Unmatch TAS Proposals and Receipts](#41-unmatch-tas-proposals-and-receipts) | On **Process bank statements**, set **Reconciled** and **Matched** to **All**, select the statement and the matched transaction, and open the **Click-n-match workbench**. Deselect the incorrect match and click **Yes** at the Unmatch prompt.<br>**Output:** the transaction is **Not matched**, ready to correct and rematch; the original journal is not reversed. |
| [4.2 Remove Other TAS Matches](#42-remove-other-tas-matches) | On **Process bank statements**, set **Reconciled** and **Matched** to **All**, select the statement and the matched vendor payment, direct debit or manual journal, and click **Remove match**.<br>**Output:** the match is removed, ready for correction and rematching. |
| [4.3 Unmatch Advanced Transactions](#43-unmatch-advanced-transactions) | On the **Bank reconciliation** page, open the record's **Worksheet**, select the incorrect match under **Matched transactions** and click **Unmatch**.<br>**Output:** the entries are unmatched, ready to correct and rematch in 2.3. |
| [4.4 Reverse a Reconciliation](#44-reverse-a-reconciliation) | For TAS, select the statement on **Process bank statements** and click **Reverse reconciliation** (4.4.1). For the Advanced method, set **Show** to **Reconciled** on the **Bank reconciliation** page, select the record, click **Reverse reconciliation** and then **Yes** (4.4.2).<br>**Output:** the reconciliation is reopened for correction, then reconciled again. |
| [4.5 Delete an Open Duplicate Statement](#45-delete-an-open-duplicate-statement) | On the **Bank statements** page, select the duplicate statement, check that its **Status** is **Open**, and click **Delete**.<br>**Output:** the Open duplicate is removed, and validation continues in chronological order. |

> **Note:** **Posted TAS proposals**

> **Note:** A posted journal generated by a TAS rule cannot be reversed in D365. Where correction is needed, post the required manual correcting journal using the shared journal guide. Review all proposed vouchers before posting.

#### 4.1 Unmatch TAS Proposals and Receipts

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• The affected items are identified.<br>Responsibility:<br>• Bank Reconciler. |
| 1. *Access* **D365**. | TAS is a global solution. That means that within D365, it can be accessed from any signed in entity. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Process bank statements** page. | From the **Navigation Pane**, *select*:<br>Treasury Automation Suite › Periodic › Bank › Auto-created statements › Process bank statements |
| 4. *Set* **Reconciled** to **All**. | Include the required statement. |
| 5. *Set* **Matched** to **All**. | Include matched transactions. |
| 6. *Select* the **Company**. | Choose the relevant company. |
| 7. *Select* the **Bank account**. | Choose the required account. |
| 8. *Select* the **Bank statement**. | Choose the statement containing the incorrect match. |
| 9. *Select* the **Matched Transaction**. | Use this route for a TAS-rule proposal or customer receipt. |
| 10. *Click* **Click-n-match workbench**. | Open the matching workbench. |
| 11. *Deselect* the relevant **Matched Transaction**. | Remove the selection for the incorrect match. |
| 12. *Click* **Yes** at the Unmatch prompt. | The prompt confirms unmatching the item and related items. **Note:** the transaction changes from **Matched** to **Not matched**. |
| 13. *Click* **Close**. | Return to Process bank statements. |
| 14. *Confirm* **Match indicator** is **Not matched**. | Proceed with the required correction and rematching. This does not reverse the original journal. |
| *PROCESS COMPLETE* (light green) | Outcomes:<br>• The incorrect match is removed.<br>• The transaction is available for correction and rematching. |

#### 4.2 Remove Other TAS Matches

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• The incorrect match has been identified.<br>• The applicable period is open; the statement is available for correction.<br>Responsibility:<br>• Bank Reconciler. |
| 1. *Access* **D365**. | TAS is a global solution. That means that within D365, it can be accessed from any signed in entity. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Process bank statements** page. | From the **Navigation Pane**, *select*:<br>Treasury Automation Suite › Periodic › Bank › Auto-created statements › Process bank statements |
| 4. *Set* **Reconciled** to **All**. | Include the required statement. |
| 5. *Set* **Matched** to **All**. | Include matched transactions. |
| 6. *Select* the **Company**. | Choose the relevant company. |
| 7. *Select* the **Bank account**. | Choose the required account. |
| 8. *Select* the **Bank statement**. | Choose the statement containing the incorrect match. |
| 9. *Select* the **Matched Transaction**. | Use this route for a vendor payment, direct debit or manually posted journal. |
| 10. *Click* **Remove match**. | Remove the selected match. |
| 11. *Confirm* the **Transaction** is unmatched. | Correct and rematch the relevant posted transaction as required. |
| *PROCESS COMPLETE* (light green) | Outcomes:<br>• The match is removed and ready for correction. |

#### 4.3 Unmatch Advanced Transactions

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• The affected Advanced reconciliation is identified.<br>• The period is open and the worksheet is available for correction.<br>Responsibility:<br>• Bank Reconciler. |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Bank reconciliation** page. | From the **Navigation Pane**, *select*:<br>Cash and bank management › Bank statement reconciliation › Bank reconciliation |
| 4. *Select* the **Reconciliation Record**. | Choose the affected account and period. |
| 5. *Click* **Worksheet**. | Open the worksheet containing the match. |
| 6. *Click* **Matched transactions**. | Display existing matches. |
| 7. *Select* the **Matched Transaction**. | Choose the incorrect match. |
| 8. *Click* **Unmatch**. | Remove the match. |
| 9. *Review* the **Unmatched Transactions**. | Correct and rematch the entries using [2.3 Match and Complete the Monthly Worksheet](#23-match-and-complete-the-monthly-worksheet). |
| *PROCESS COMPLETE* (light green) | Outcomes:<br>• The incorrect Advanced match is removed. |

#### 4.4 Reverse a Reconciliation

#### 4.4.1 Reverse a Reconciliation (TAS)

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• The TAS statement is reconciled.<br>• The subledger is open and month-end close has not been finalized.<br>Responsibility:<br>• Bank Reconciler. |
| 1. *Access* **D365**. | TAS is a global solution. That means that within D365, it can be accessed from any signed in entity. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Process bank statements** page. | From the **Navigation Pane**, *select*:<br>Treasury Automation Suite › Periodic › Bank › Auto-created statements › Process bank statements |
| 4. *Set* **Reconciled** to **All**. | Include the required statement. |
| 5. *Set* **Matched** to **All**. | Include matched transactions. |
| 6. *Select* the **Company**. | Choose the relevant company. |
| 7. *Select* the **Bank account**. | Choose the required account. |
| 8. *Select* the **Bank statement**. | Choose the statement containing the incorrect match. |
| 9. *Click* **Reverse reconciliation**. | Use the command under Bank statement balance for the selected TAS statement. |
| 10. *Confirm* the **Statement** is available for correction. | Correct the affected items, then repeat reconciliation and update the supporting report. |
| *PROCESS COMPLETE* (light green) | Outcomes:<br>• The TAS reconciliation has been reopened for correction. |

#### 4.4.2 Reverse a Reconciliation (Advanced Method)

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• The Advanced reconciliation is complete.<br>• The period remains open.<br>Responsibility:<br>• Bank Reconciler. |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Bank reconciliation** page. | From the **Navigation Pane**, *select*:<br>Cash and bank management › Bank statement reconciliation › Bank reconciliation |
| 4. *Set* **Show** to **Reconciled**. | Display completed reconciliations. |
| 5. *Select* the **Reconciliation Record**. | Choose the record to reverse. |
| 6. *Click* **Reverse reconciliation**. | Open the reversal prompt. |
| 7. *Click* **Yes**. | Confirm reversal. |
| 8. *Confirm* the **Reconciliation** is available for correction. | Correct the affected items and repeat 2.3 and the month-end report. |
| *PROCESS COMPLETE* (light green) | Outcomes:<br>• The Advanced reconciliation has been reopened for correction. |

#### 4.5 Delete an Open Duplicate Statement

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• An imported duplicate has been confirmed.<br>• The duplicate statement has Open status.<br>Responsibility:<br>• Bank Reconciler. |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Bank statements** page. | From the **Navigation Pane**, *select*:<br>Cash and bank management › Bank statement reconciliation › Bank statements |
| 4. *Select* the duplicate **Statement**. | Identify the duplicate imported record. |
| 5. *Confirm* **Status** is **Open**. | This route applies to an Open statement, not a confirmed or reconciled record. |
| 6. *Click* **Delete**. | Remove the Open duplicate. |
| 7. *Confirm* the duplicate **Statement** is removed. | Continue validation in chronological order for the correct statements. |
| *PROCESS COMPLETE* (light green) | Outcomes:<br>• The Open duplicate is removed. |

### 5. Run and Review Bank Reconciliation Reports

##### Description

Run bank reconciliation reports to support vendor-payment matching, weekly monitoring and month-end reconciliation. Select the report appropriate to the task and the bank account’s assigned reconciliation method. Review the balances and outstanding transactions, investigate differences, and retain month-end reconciliation support for Ledger Owner review.

##### Responsibility

- Bank Reconciler: runs the applicable reports, reviews the results, investigates differences and saves reconciliation support.
- Ledger Owner: reviews the completed month-end reconciliation support.

##### Initiation

- A vendor-payment breakdown is required for matching, the weekly reconciliation review is due, or the month-end reconciliation is ready for reporting.

##### Topic Overview

| Step | Description |
|---|---|
| [5.1 AP EFT+ Audit Report](#51-ap-eft-audit-report) | Open the **AP EFT+ audit report**, click **Filter** under **Records to include**, enter the **File number** and the bank **Account**, and click **OK**. Compare the invoice breakdown with the bank transaction, and investigate any difference.<br>**Output:** the invoices in each payment batch, and any differences, are identified for matching in 1.3. |
| [5.2 Review Bank/GL Statement Reconciliation](#52-review-bankgl-statement-reconciliation) | Weekly, open **Bank/GL statement reconciliation**, set **View** to **All**, filter by **Company** or leave it blank, and click **Apply filter**. Check that each account's balances agree, that **Statement trans not matched** and **Bank transactions not cleared on statement date** are zero, and that **Difference** is zero.<br>**Output:** the reconciliation status is reviewed, and the items to follow up before month-end are identified. |
| [5.3 Run the TAS Bank Account Reconciliation Summary](#53-run-the-tas-bank-account-reconciliation-summary) | At month-end, run the **Bank account reconciliation summary** for the **Bank account** and **End date**, with the three detail options set to **Yes**. Check the ending balance and that there is no unreconciled balance or variance, then save the report as a PDF in SharePoint and notify the Ledger Owner.<br>**Output:** the reviewed summary is saved as month-end support for the Ledger Owner. |
| [5.4 Run the Advanced Month-End Reconciliation Report](#54-run-the-advanced-month-end-reconciliation-report) | On the **Bank reconciliation** page, select the completed record, click **Print reconciliation statement** and then **OK**. In the downloaded Excel report, check the cutoff date, that both unreconciled amounts are 0.00 and that the ending balances agree, then save it in SharePoint and notify the Ledger Owner.<br>**Output:** the reviewed report is saved as balance-sheet reconciliation support for the Ledger Owner. |
| [5.5 Run the Simple Month-End Date Range Summary](#55-run-the-simple-month-end-date-range-summary) | On the **Bank accounts** page, open **Account reconciliation**, set the **View** to **Reconciled** and select the month-end statement, then **Print > Date Range Summary** for the month with every toggle set to **Yes**. Check that **Unreconciled transactions** is zero and the ending balance agrees with the bank statement, then save the PDF in SharePoint and notify the Ledger Owner.<br>**Output:** the reviewed report is saved as month-end support for the Ledger Owner. |

#### 5.1 AP EFT+ Audit Report

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• The vendor-payment batch requiring investigation has been identified.<br>• The relevant bank account or batch payment number is available.<br>Responsibility:<br>• Bank Reconciler. |
| 1. *Access* **D365**. | TAS is a global solution. That means that within D365, it can be accessed from any signed in entity. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **AP EFT+ Audit Report** page. | From the **Navigation Pane**, *select*:<br>Treasury Automation Suite › Reports › AP EFT+ audit report |
| 4. *Click* **Filter** under **Records to include**. | To apply filters here, navigate to **Records to include** and click the **Filter** link. This will open the **SKS_EFT_Audit** form. |
| 5. *Enter* the relevant **Filter criteria**. | In the **SKS_EFT_Audit** form, set the fields as below:<br>*Field \| What to do*<br>**File number**: Enter or select the batch payment number of the payment batch. The batch payment number is shown in the transaction’s description.<br>**Payment specification**: Leave blank.<br>**Payment bank account**: Leave blank.<br>**Account**: Select the bank account from which the payment batch was processed. |
| 6. *Click* **OK**. | Generate the report using the selected filters. |
| 7. *Review* the **Invoice Breakdown**. | Identify the invoices included in each relevant payment batch. Use the breakdown to distinguish invoices belonging to different batches. |
| 8. *Compare* the **Payment Batch** with the **Bank Transaction**. | Use the invoice breakdown to support selection of the posted transactions that correspond to the bank-statement payment. |
| 9. *Investigate* any **Difference**. | Where invoice currency differs from bank-account currency, the invoice total may differ from the bank payment because of exchange differences. Identify any amount requiring a manual posting before the transactions can be fully matched, and post the journal as [402 Daily General Journal](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/402-Daily%20General%20Journal%20PG.pdf) describes. |
| *PROCESS COMPLETE* (light green) | Outcomes:<br>• The invoices included in the relevant payment batch have been identified.<br>• Any differences requiring correction have been identified.<br>• Return to [1.3 Match Posted Transactions](#13-match-posted-transactions) to complete the applicable matching steps. |

#### 5.2 Review Bank/GL Statement Reconciliation

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• The weekly reconciliation review is due.<br>• The entity scope is identified: one company, or all entities.<br>Responsibility:<br>• Bank Reconciler. |
| 1. *Access* **D365**. | TAS is a global solution. That means that within D365, it can be accessed from any signed in entity. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Bank/GL statement reconciliation** page. | From the **Navigation Pane**, *select*:<br>Treasury Automation Suite › Inquiries › Bank › Bank/GL statement reconciliation |
| 4. *Enter* the relevant **Filters**. | Filter by the **Company** field to show one entity, or leave it blank to include all entities. Set the filters as below:<br>*Field \| What to do*<br>**View**: Set to All.<br>**Company**: Enter the company to show one entity. Leave blank to include all entities.<br>**Bank account**: Leave blank to include every bank account.<br>**Bank statement**: Leave blank. No date filter is needed, because each bank statement shows its date. |
| 5. *Click* **Apply filter**. | This will refresh the data on the page to match your filters. |
| 6. *Review* the **Bank-Currency Balances**. | For each bank account, check that **Ending balance**, **Calculated ending balance** and **Bank balance** agree. The amounts are in the account’s **Currency**. |
| 7. *Review* the **Unreconciled Amounts**. | Check that **Statement trans not matched** and **Bank transactions not cleared on statement date** are zero. Both should be zero for month-end closing. |
| 8. *Check* the **Difference**. | Check that **Calculated GL balance** agrees with **Bank balance**, and that **Difference** is zero. |
| 9. *Investigate* any **Difference**. | Identify outstanding transactions or balance discrepancies requiring follow-up before month-end completion. |
| *PROCESS COMPLETE* (light green) | Outcomes:<br>• Reconciliation status has been reviewed for the selected entities and bank accounts.<br>• Outstanding transactions and balance discrepancies requiring follow-up have been identified. |

#### 5.3 Run the TAS Bank Account Reconciliation Summary

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• The bank account uses TAS reconciliation<br>• The month-end reconciliation has been completed<br>• The user has access to the TAS report and the relevant SharePoint folder.<br>Responsibility:<br>• Bank Reconciler. |
| 1. *Access* **D365**. | TAS is a global solution. That means that within D365, it can be accessed from any signed in entity. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Bank account reconciliation summary** page. | From the **Navigation Pane**, *select*:<br>Treasury Automation Suite › Reports › Bank account reconciliation summary |
| 4. *Select* the **Bank account**. | Choose the account being reconciled from the dropdown list. |
| 5. *Set* the **End date**. | Enter the last day of the month being reconciled. |
| 6. *Set* **Reconciliation summary** to **Yes**. | Include the reconciliation summary. |
| 7. *Set* **Imported transaction details** to **Yes**. | Include the imported bank-statement transaction details. |
| 8. *Set* **Bank Transaction detail** to **Yes**. | Include the D365 bank-transaction details. |
| 9. *Click* **OK**. | Generate the Bank account reconciliation summary. |
| 10. *Verify* the **Ending Balance**. | Confirm that the reported ending balance is correct for the bank account and month-end date. |
| 11. *Check* the **Unreconciled Balance**. | Confirm that there is no unreconciled balance. |
| 12. *Check* for any **Variance**. | Confirm that the bank-statement balance reconciles with the ledger balance. Investigate any difference before treating the reconciliation as complete. |
| 13. *Export* the **Report** to PDF. | Create a PDF copy of the reviewed reconciliation summary. |
| 14. *Save* the **PDF Report**. | Save the file in the relevant SharePoint folder as month-end reconciliation support. |
| 15. *Notify* the **Ledger Owner**. | Advise the Ledger Owner that the reconciliation support is available for review. |
| *PROCESS COMPLETE* (light green) | Outcomes:<br>• The month-end TAS reconciliation summary has been reviewed.<br>• The supporting PDF has been saved in SharePoint.<br>• The Ledger Owner has been notified that the support is ready for review. |

#### 5.4 Run the Advanced Month-End Reconciliation Report

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• The bank account uses the Advanced reconciliation method<br>• The month-end reconciliation has been completed<br>Responsibility:<br>• Bank Reconciler. |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Bank reconciliation** page. | From the **Navigation Pane**, *select*:<br>Cash and bank management › Bank statement reconciliation › Bank reconciliation |
| 4. *Select* the **Reconciliation Record**. | Choose the completed reconciliation for the required bank account and month-end period. |
| 5. *Click* **Print reconciliation statement**. | Open the report parameters. Retain the default settings. |
| 6. *Click* **OK**. | Generate the report. An Excel file is downloaded. |
| 7. *Open* the **Excel Report**. | Open the downloaded reconciliation statement for review. |
| 8. **In Green:** Details of the Bank account reconciled<br>• **In Blue:** Cut off date being last day of the month<br>• **In Orange:** Bank statement summary, showing the ending balance per bank as at cutoff date and 0.00 unreconciled amount (in red)<br>• **In Yellow**: Ledger balance summary, showing ending balance as at cutoff date and 0.00 unreconciled amount (in red)<br>• **In Red:** Ending balances as of cutoff date, should reconcile in both bank statement and ledger balance; Unreconciled amount should be 0.00 otherwise, should be investigated and flagged to immediate manager. |  |
| 9. *Verify* the **Bank Account Details**. | Confirm that the report relates to the account being reconciled. These details are highlighted in green in the supporting example. |
| 10. *Verify* the **Cutoff Date**. | Confirm that the cutoff date is the last day of the month being reconciled. The date is highlighted in blue in the supporting example. |
| 11. *Review* the **Bank Statement Summary**. | Check the bank-statement ending balance at the cutoff date. The summary is highlighted in orange in the supporting example. |
| 12. *Check* the **Bank Statement Unreconciled Amount**. | Confirm that the unreconciled amount is 0.00. |
| 13. *Review* the **Ledger Balance Summary**. | Check the ledger ending balance at the cutoff date. The summary is highlighted in yellow in the supporting example. |
| 14. *Check* the **Ledger Unreconciled Amount**. | Confirm that the unreconciled amount is 0.00. |
| 15. *Compare* the **Ending Balances**. | Confirm that the bank-statement and ledger ending balances reconcile. The balances and unreconciled amounts requiring comparison are highlighted in red in the supporting example. |
| 16. *Investigate* any **Difference**. | Investigate any unreconciled amount or difference between the ending balances. |
| 17. *Notify* your **Immediate Manager** of any difference. | Flag any unreconciled amount or balance difference requiring follow-up. |
| 18. *Save* the **Excel Report**. | Save the reviewed report in the relevant SharePoint folder as balance-sheet reconciliation support. |
| 19. *Notify* the **Ledger Owner**. | Advise the Ledger Owner that the reconciliation support is available for review. |
| *PROCESS COMPLETE* (light green) | Outcomes:<br>• The Advanced month-end reconciliation report has been reviewed.<br>• Any unreconciled amount or balance difference has been investigated and flagged to the immediate manager.<br>• The Excel report has been saved in SharePoint.<br>• The Ledger Owner has been notified that the support is available for review. |

#### 5.5 Run the Simple Month-End Date Range Summary

##### Procedure

| **Action** | **Description** |
|---|---|
| *PROCESS START* (light blue) | Pre-requisites:<br>• The bank account uses the Simple reconciliation method<br>• The month-end statement has been reconciled, including a month-end statement with no cleared lines where there were no transactions.<br>• The reporting period and bank-statement ending balance are available.<br>Responsibility:<br>• Bank Reconciler. |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Bank accounts** page. | From the **Navigation Pane**, *select*:<br>Cash and bank management › Bank statement reconciliation › Bank accounts |
| 4. *Select* the **Bank Account**. | Choose the account reconciled using the Simple method. |
| 5. *Select* **Account reconciliation**. | Open the reconciliation statements for the selected bank account. |
| 6. *Change* the **View** to **Reconciled**. | Display completed reconciliation statements. |
| 7. *Select* the **Month-End Statement**. | Choose the statement dated at the end of the month being reconciled. |
| 8. *Select* **Print > Date Range Summary**. | Open the report parameters. |
| 9. *Enter* the **Period Start Date**. | Enter the first day of the month being reconciled. |
| 10. *Enter* the **Period End Date**. | Enter the last day of the month being reconciled. |
| 11. *Set* each **Report Toggle** to **Yes**. | Repeat this action for every toggle shown in the report parameters. |
| 12. *Click* **OK**. | Generate the Date Range Summary report. |
| 13. *Verify* the **Unreconciled Transactions Amount**. | Scroll to the bottom of the report to **Unreconciled transactions**, and confirm that the amount is zero. |
| 14. *Compare* the **Ending Balance** with the **Bank Statement**. | Confirm that the report’s ending balance agrees with the bank statement for the reporting period. Investigate any difference before treating the reconciliation as complete. |
| 15. *Export* the **Report** to PDF. | Create a PDF copy of the reviewed report. |
| 16. *Rename* the **PDF Report**. | Give the file an appropriate name identifying the reconciliation support. |
| 17. *Save* the **PDF Report**. | Save the file in the relevant SharePoint folder. |
| 18. *Notify* the **Ledger Owner**. | Advise the Ledger Owner that the reconciliation support is available for review. |
| *PROCESS COMPLETE* (light green) | Outcomes:<br>• The Simple month-end reconciliation report has been reviewed.<br>• The supporting PDF has been saved in SharePoint.<br>• The Ledger Owner has been notified that the support is ready for review. |

---

## Part 3: Reports (Bank Reconciliation)

##### Overview

Use AP EFT+ audit report to support vendor matching, the TAS inquiry for weekly monitoring, and the report for the account’s reconciliation method as month-end support. Retain the report in the relevant SharePoint folder and notify the Ledger Owner for review.

##### AP EFT+ audit report

| **Navigation** | **Description** |
|---|---|
| Treasury Automation Suite › Reports › AP EFT+ audit report | Identify invoices in vendor payment batches and investigate unmatched items or differences. Filter by bank account or File number. Refer to [5.1 AP EFT+ Audit Report](#51-ap-eft-audit-report) |

##### Bank/GL statement reconciliation

| **Navigation** | **Description** |
|---|---|
| Treasury Automation Suite › Inquiries › Bank › Bank/GL statement reconciliation | Monitor reconciliation status, balances, and outstanding items across bank accounts and entities. Refer to [5.2 Review Bank/GL Statement Reconciliation](#52-review-bankgl-statement-reconciliation) |

##### Bank account reconciliation summary

| **Navigation** | **Description** |
|---|---|
| Treasury Automation Suite › Reports › Bank account reconciliation summary | Review TAS reconciliation status and outstanding items for month-end support. Retain the report as evidence. Refer to [5.3 Run the TAS Bank Account Reconciliation Summary](#53-run-the-tas-bank-account-reconciliation-summary) |

##### Print reconciliation statement

| **Navigation** | **Description** |
|---|---|
| Cash and bank management › Bank statement reconciliation › Bank reconciliation › Print reconciliation statement | Print the completed Advanced reconciliation and confirm the bank and D365 balances agree. Retain the report for review. Refer to [5.4 Run the Advanced Month-End Reconciliation Report](#54-run-the-advanced-month-end-reconciliation-report) |

##### Date Range Summary

| **Navigation** | **Description** |
|---|---|
| Cash and bank management › Bank statement reconciliation › Bank accounts › Account reconciliation › Print › Date Range Summary | Print the reconciled Simple month-end statement and confirm that no unreconciled transactions remain and the ending balance agrees with the bank statement. Retain the report for review. Refer to [5.5 Run the Simple Month-End Date Range Summary](#55-run-the-simple-month-end-date-range-summary) |

---

## Additional Resources

The standard template block, unchanged.
