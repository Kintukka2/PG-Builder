# PG-240 Direct Debit and Credit Card Payments: Markdown preview

Preview of [`CLAUDE-240-Direct Debit and Credit Card Payments PG v0.1.docx`](CLAUDE-240-Direct%20Debit%20and%20Credit%20Card%20Payments%20PG%20v0.1.docx), built from the Word file by [`build/to_md.py`](build/to_md.py). The Word file is the editable source (PG-Rules 2.2); screenshots, the cover, the Contents and Additional Resources are in the Word file only. Markers such as `[G240-13]` show where a review comment sits; the items are in the [validation register](240-Direct-Debit-and-Credit-Card-Payments-Validation.md).

---

## Part 1: What do I need to know? (Direct Debit and Credit Card Payments)

### High-level process

##### Part Description

A **direct debit** collects a customer's invoices from their bank account on an agreed date, under the direct debit agreement (DDA) the customer signed. This guide covers the whole cycle in D365: setting a customer up for direct debit, creating the direct debit customer payment journal (**DD-CPJL**), having it approved, sending the direct debit file to the bank through **Treasury Automation Suite**, and following up what the bank sends back: rejections, bounce-backs and reversals. `[G240-01]`

Credit card payments are agreed with the customer in the same way, on a credit card agreement (CCA), but are not yet processed in D365. Their topic is a placeholder until they are.

Recording and settling ordinary customer payments is in 220 Customer Payments. Matching direct debits on the bank statement is done by the Bank Reconciler, in 410 Bank Reconciliation.

##### Initiation
- A customer signs a direct debit agreement, or their direct debit details change.
- A scheduled direct debit run is due: for Australia and New Zealand, on the 12th for the 14th and on the 26th for the 1st.
- A Collections Officer requests an ad hoc direct debit, by 12:00.
- A direct debit journal is submitted for approval.
- Every business day after the bank statements load: checking the bank's responses and the bank statement.

##### Stream

Direct debit payments form part of the **Order to Cash (O2C) stream**, in the **Accounts Receivable** process area.

| Stream | Process Area | Key Roles |
|---|---|---|
| **O2C** | Accounts Receivable (Direct Debit and Credit Card Payments) | • Collections Officer<br>• Receipting Officer<br>• Approver (Group Billing and Credit Manager, Collections Manager, Senior Collections Specialist or Group Financial Controller) |

##### Process

The high-level process is as follows:

| # | Action | Who | When | Where |
|---|---|---|---|---|
| 1 | Maintain a Customer's Direct Debit Details | Collections Officer | When a customer signs a direct debit agreement, or their details change. | **D365** |
| 2 | Run a Direct Debit | Receipting Officer | On the scheduled run dates, and the same day for an ad hoc request received by 12:00. | **D365; Teams** |
| 3 | Approve a Direct Debit Journal | Approver | When a direct debit journal is submitted for approval. | **D365; Teams** |
| 4 | Follow Up a Direct Debit | Receipting Officer; Collections Officer | Every business day after the bank statements load, until each file is settled. | **D365; Outlook** |
| 5 | Credit Card Payments | To be confirmed | When credit card payments are processed in D365. | **D365** |

### Roles and responsibilities

##### Overview

The **Collections Officer** is the customer's contact: they collect the direct debit agreement, maintain the customer's direct debit details, ask for ad hoc direct debits, and agree with the customer what happens after a rejection. The **Receipting Officer** runs the direct debits for their ledgers from end to end: the journal, the approval follow-up, the file to the bank and every check afterwards. Collections Officers have no access to Treasury Automation Suite, so the Receipting Officer tells them about every rejection. Two **Approvers** approve each direct debit journal in the D365 workflow.

| **Tasks / Business Roles** | **Collections Officer** | **Receipting Officer** | **Approver** |
|---|---|---|---|
| 1. Maintain a Customer's Direct Debit Details | R |  |  |
| 2. Run a Direct Debit | I | R | I |
| 2.1 Create the Direct Debit Journal |  | R |  |
| 2.2 Check and Validate the Journal |  | R |  |
| 2.3 Submit the Journal for Approval |  | R | I |
| 2.4 Send the Direct Debit File to the Bank |  | R |  |
| 2.5 Run an Ad Hoc Direct Debit | I | R |  |
| 3. Approve a Direct Debit Journal |  | I | R |
| 4. Follow Up a Direct Debit | R | R |  |
| 4.1 Check the Bank's Responses |  | R |  |
| 4.2 Handle a Rejected Direct Debit | R | R |  |
| 4.3 Check the Bank Statement for Bounce-backs |  | R |  |
| 4.4 Reverse a Posted Direct Debit Payment |  | R |  |
| 4.5 Report a Missing Inbound File |  | R |  |

*R = Responsible; I = Informed

### Key concepts

##### Overview

This section explains what you need before you run a direct debit: the agreement and the schedule, the methods of payment and bank files, the statuses Treasury Automation Suite shows, and the kinds of failure.

##### Direct Debit Agreement

A customer is debited only under a signed **direct debit agreement (DDA)**, at the same time every month. The Collections Officer holds the agreement; a customer is set up in D365 only once it is on file. A customer who disputes an invoice in time is not debited for it: the Collections Officer excludes the customer or the invoice with **Exclude from credit management**, as in 230 Collections.

##### Direct Debit Schedule

For Australia and New Zealand, the Receipting Officer prepares each run a day or two before the debit date, so there is time to fix any issue: `[[Q08] G240-06]`

| Run | Prepare on | Debit date |
|---|---|---|
| **Monthly, mid-month** | The 12th | The 14th, or the next business day |
| **Monthly, start of month** | The 26th | The 1st, or the next business day |
| **Smart Freight** | With the mid-month run | The 15th, or the next business day |
| **Ad hoc** | The day the request arrives, if it arrives by 12:00 | The date in the request |

> **Important:** Never debit a customer before the date in their agreement. When the debit date falls on a weekend or public holiday, use the next business day. Ad hoc requests that arrive after 12:00 are processed the next day.

##### Ad Hoc Direct Debits

An **ad hoc** direct debit is any debit outside the schedule, for example reprocessing a direct debit that failed once the customer has agreed. The Collections Officer emails the request to the shared Accounts Receivable inbox of the region, not to a person, by 12:00. The Receipting Officer processes it the same day, entering the customer and invoice in the journal instead of running a payment proposal (2.5 Run an Ad Hoc Direct Debit).

##### Methods of Payment and Bank Files

Each direct debit **method of payment** belongs to one bank and creates one kind of bank file, identified by its **Format ID** on the **Create and send direct debit** page. One journal holds one method of payment, and becomes one file.

| Method of payment | Bank and region | Format ID |
|---|---|---|
| **DDWBCAU** | Westpac, Australia | AU-WESTPACBANK-120 |
| **DDWBCNZ** | Westpac, New Zealand | AU-WESTPACBANK-160-AR |
| **DDHSBCHK** | HSBC, Hong Kong | UK-HSBC-XML-HK-AR |
| **DDHSBCSG** | HSBC, Singapore | UK-HSBC-XML-SG-AR |
| **DDHSBCUK** | HSBC, United Kingdom | UK-HSBC-XML-UK-AR |
| **DDHSBCUS** | HSBC, United States | UK-HSBC-XML-US-AR |
| **DDREV** | Direct debit reversal: posting only, no file | None |

> **Note:** The Format ID does not always name the region: **AU-WESTPACBANK-160-AR** is New Zealand, and the HSBC formats all start with **UK**. Check the method of payment, not the Format ID prefix.

##### Approval

Every direct debit journal goes through the D365 approval workflow before its file can be sent. The Approvers are the Group Billing and Credit Manager, the Collections Manager, the Senior Collections Specialist and the Group Financial Controller; two of them approve each journal. D365 emails them *Please approve direct debit journal*, with the journal number and description. Because the email is easy to miss, the Receipting Officer also posts each journal in the **DD approval chat** in Teams, and follows it up the same day until it is approved.

##### Statuses

**Create and send direct debit** shows a status for each file, and **Direct debit file details** (opened with **Line details**) a status for each customer line:

| Status | Where | Meaning |
|---|---|---|
| **Not processed** | Outbound status | The file is ready; **Begin Processing** has not been run. |
| **Transmitted** | Outbound status | The file has been sent; Bank Fabric sends it to the bank in its next hourly batch. |
| **Completed** | Outbound status | The bank has acknowledged the file. |
| **Partially Accepted**, **Rejected** | Outbound status | Some or all lines failed. **Current total** is lower than **Original total**. |
| **Customer profile accepted**, **Accepted/Released** | Last inbound status | The bank accepted the line. It can still change to Rejected for up to three business days. |
| **Rejected** | Last inbound status | The bank rejected the line. It stays in the journal, unposted, for follow-up. |
| **Blank** | Last inbound status | No response from the bank yet. If it is still blank on the debit date, see 4.5 Report a Missing Inbound File. |

##### When a Direct Debit Fails

| Kind of failure | What you see | Who acts |
|---|---|---|
| **The file or the customer's details are wrong** | **Rejected** in Last inbound status, without a reason. | Receipting Officer, with the Collections Officer. A system cause is the Receipting Officer's to investigate. |
| **The customer's account cannot pay: insufficient funds, no authority, a closed account** | The debit is made, then the bank returns it a few days later as a reversal, a negative amount on the bank statement. | Collections Officer, who contacts the customer. The Receipting Officer checks the reversal reached D365. |

A direct debit is never resubmitted only because it was rejected: the Collections Officer first confirms the customer's permission to reprocess it.

##### Not in This Guide
- Alternate names, settlement rules and ordinary customer payments: 220 Customer Payments.
- Reversing or transferring a customer payment posted in a manual journal: 220 Customer Payments, section 3.
- Excluding a disputed customer or invoice from collection: 230 Collections. `[G240-19]`
- Matching direct debits on the bank statement: 410 Bank Reconciliation.

---

## Part 2: How do I do it? (Direct Debit and Credit Card Payments)

### 1. Maintain a Customer's Direct Debit Details

##### Description

Use this topic to set a customer up for direct debit, or change their details, once their signed direct debit agreement is on file. A customer is picked up by a direct debit run only when their **Method of payment**, **Customer bank accounts** record and **Customer eBanking details** record, with its **Payment specifications**, are complete.

> **Note:** Westpac New Zealand needs a pre-notification six banking days before the first debit from a new customer bank account. Set up New Zealand customers early enough for it.

##### Responsibility
- Collections Officer: sets up and maintains the customer's direct debit details.

##### Initiation
- A customer signs a direct debit agreement.
- A direct debit customer's bank details change, or they stop paying by direct debit.

##### Procedure

Complete these steps to maintain a customer's direct debit details:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The customer's signed direct debit agreement is on file.<br>• The customer exists in D365.<br>Responsibility:<br>• Collections Officer |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right), for example **101A**. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **All customers** page. | From the **Navigation Pane**, *select*:<br>• Accounts receivable<br>• Customers<br>• All customers |
| 4. *Open* the **customer**. | Click the customer's **Account** link, then click **Edit**. |
| 5. *Select* the **Method of payment**. | On the **Payment defaults** FastTab, select the direct debit method of payment of the customer's bank and region, for example **DDWBCAU** (see Methods of Payment and Bank Files). |
| 6. *Select* the **Payment specification**. | If more than one is offered, select the one for the customer's bank, for example **DE** for Westpac Australia. |
| 7. *Add* the customer's **bank account**. | Open **Customer bank accounts** and click **New**. Enter the details from the agreement:<br>***Field** │ **What to do***<br>◦ Bank account: *Enter a short ID for the account.*<br>◦ BSB number: *Enter the BSB, for Australian and New Zealand accounts.*<br>◦ Bank account number: *Enter the account number from the agreement.*<br>◦ SWIFT code, IBAN: *Enter them where the bank uses them.*<br>◦ Currency: *Select the currency of the account.* |
| 8. *Add* the **Direct Debit** address purpose. | Only for a customer of **101A** in the United States or Singapore:<br>On the **Addresses** FastTab, add **Direct Debit** to the **Purpose** of the customer's address. |
| 9. *Click* **Save**. | Click **Save**. |
| 10. *Navigate* to the **Customer eBanking details** page. | From the **Navigation Pane**, *select*:<br>• Treasury Automation Suite<br>• Common<br>• Customer eBanking details |
| 11. *Open* the customer's **eBanking record**. `[[Q07] G240-07]` | Filter the list by the customer's **Invoice account** and select the record.<br>***If…** │ **Then…***<br>◦ The customer has a record.: *Click ***Edit***.*<br>◦ The customer has no record.: *Click ***New***.*; *Select the customer in ***Invoice account***.* |
| 12. *Set* **Direct debit active**. | On the **Direct debit settings** FastTab, set **Direct debit active** to **Yes**. Leave **Inactive date** blank. |
| 13. *Click* **Payment specifications**. | Click **Payment specifications** on the action pane. |
| 14. *Add* the **payment specification**. | Click **New** and enter:<br>***Field** │ **What to do***<br>◦ Method of payment: *Select the method set on the customer in step 5.*<br>◦ Payment specification: *Select the payment specification set in step 6.*<br>◦ Customer bank account: *Select the bank account added in step 7.* |
| 15. *Click* **Update customer defaults**. | Click **Update customer defaults** to make this the customer's default, which D365 uses on the direct debit journal lines. |
| 16. *Click* **Save**. | Click **Save**.<br>***If…** │ **Then…***<br>◦ The customer stops paying by direct debit.: *Set an ***Inactive date*** on the eBanking record instead of deleting it.*; *Change the customer's ***Method of payment***.*<br>◦ The customer's bank details change.: *Add the new bank account and payment specification, then click ***Update customer defaults***.* |
| *PROCESS COMPLETE* | Outcomes:<br>• The customer is set up for direct debit and is picked up by the next run of their method of payment. |

### 2. Run a Direct Debit

##### Description

A **direct debit run** collects the invoices due from every customer on one method of payment. The Receipting Officer creates a **DD-CPJL** journal from a payment proposal, checks and validates it, submits it for approval, and once it is approved sends its file to the bank from **Create and send direct debit**.

Run each method of payment as its own journal: for example, New Zealand first, then Australia, then Smart Freight. You are responsible for every run in your ledgers until it is sent and followed up.

##### Responsibility
- Receipting Officer: creates, checks and submits the journal, follows up its approval, and sends the file.

##### Initiation
- A scheduled run is due (see Direct Debit Schedule).
- A Collections Officer requests an ad hoc direct debit by 12:00.

##### Topic Overview

This topic includes these steps:

| Step | Description |
|---|---|
| 2.1 Create the Direct Debit Journal | On **Customer payment journal**, create a **DD-CPJL** journal, run **Payment proposal** > **Create payment proposal** with the method of payment, currency and customer group filters, set the payment attributes with **Multiple change**, and click **Create payments**.<br>**Output**: A DD-CPJL journal with a line for each customer due. |
| 2.2 Check and Validate the Journal | Remove negative and zero lines, merge duplicate customer lines and clear their marks in **Settle transactions**, then click **Validate** > **Validate direct debit** until no exceptions remain.<br>**Output**: A validated journal with no exceptions. |
| 2.3 Submit the Journal for Approval | Click **Workflow** > **Submit**, post the journal in the DD approval chat, and follow it in **Workflow** > **View history** until it is approved.<br>**Output**: An approved journal, ready to send. |
| 2.4 Send the Direct Debit File to the Bank | On **Create and send direct debit**, check the run's lines and total, set the **Effective date** to the debit date, then click **Begin Processing**.<br>**Output**: The file Transmitted to the bank. |
| 2.5 Run an Ad Hoc Direct Debit | Optional. For an ad hoc request, create a DD-CPJL journal with the requested customer and invoice instead of a payment proposal, then check, submit and send it as above.<br>**Output**: The ad hoc file Transmitted to the bank. |

#### 2.1 Create the Direct Debit Journal

##### Procedure

Complete these steps to create the direct debit journal:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A scheduled run is due (see Direct Debit Schedule).<br>• The customers are set up for direct debit (1. Maintain a Customer's Direct Debit Details).<br>Responsibility:<br>• Receipting Officer |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right), for example **101A**. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Customer payment journal** page. | From the **Navigation Pane**, *select*:<br>• Accounts receivable<br>• Payments<br>• Customer payment journal |
| 4. *Click* **New**. | Click **New** on the action pane. D365 creates a journal batch number. |
| 5. *Select* the **Name**. | Select **DD-CPJL**. Direct debit journals always use this name. |
| 6. *Enter* the **Description**. | Enter the bank and region, *DD*, the run type and the **debit date**, not today's date, for example *WBC AU DD Monthly 14.11.2026*. The Approvers see this description in their approval email.<br>**Note:** Copy the description of the previous run of the same method of payment and change the date. |
| 7. *Click* **Lines**. | Click **Lines** to open the journal lines. |
| 8. *Click* **Create payment proposal**. | Click **Payment proposal** > **Create payment proposal**. The **Customer payment proposal** pane opens. |
| 9. *Enter* the **invoice selection**. | Under **Tax invoice selection criteria**:<br>***Field** │ **What to do***<br>◦ Select invoices by: *Select ***Due date***.*<br>◦ From date: *Leave blank.*<br>◦ To date: *Enter the debit date.* |
| 10. *Click* **Filter**. | Under **Records to include**, click **Filter**. The query opens on the **Range** tab. |
| 11. *Enter* the **filters**. `[[Q06] G240-17]` | Check every row; the filters keep the values of the last run, but can reset. Add a row with **Add** where one is missing:<br>***Field** │ **What to do***<br>◦ Customers, Method of payment: *Select the run's method of payment, for example ***DDWBCAU*** or ***DDWBCNZ***.*<br>◦ Customer transactions, Method of payment: *Select the same method of payment.*<br>◦ Customers, Exclude from credit management: *Select ***No***.*<br>◦ Customer transactions, Exclude from credit management: *Select ***No***.*<br>◦ Customer transactions, Currency: *Select the run's currency, for example ***AUD*** or ***NZD***. Leave blank only for Singapore, where USD invoices are debited too.*<br>◦ Customers, Customer group: *Select ***1001*** for core customers, or the Smart Freight group for the Smart Freight run.*<br>◦ Customers, Customer account: *Leave blank.* |
| 12. *Click* **OK**. | Click **OK** to close the query. |
| 13. *Set* **Check customer balance**. `[[Q06] G240-18]` | Expand **Advanced parameters** and set **Check customer balance** to **Yes**, so each customer is debited once for all their invoices. Leave the other parameters as they are. |
| 14. *Click* **OK**. | Click **OK**. The proposal lists every invoice due for the selected customers. |
| 15. *Select* all **lines**. | Select the check box in the header of the list to select every line. |
| 16. *Click* **Multiple change**. | Click **Multiple change**. Run it every time: the values do not always come through from the customer. |
| 17. *Enter* the **payment attributes**. | Select each check box and enter:<br>***Field** │ **What to do***<br>◦ Payment date: *Enter the debit date.*<br>◦ Method of payment: *Select the run's method of payment.*<br>◦ Payment specification: *Select the payment specification offered, for example ***DE*** for Westpac Australia.*<br>◦ Bank account: *Select ***100045BANK*** for Australia, including Smart Freight, or account ***46*** for New Zealand.*<br>◦ Payment ID: *Leave blank.* |
| 18. *Click* **OK**. | Click **OK**. D365 shows *Multiple change Operation completed*. |
| 19. *Click* **Create payments**. | Click **Create payments**. D365 creates a journal line for each customer. |
| *STEP COMPLETE* | • The DD-CPJL journal has a line for each customer due, with the method of payment, payment date and bank account.<br>• Continue to 2.2 Check and Validate the Journal |

#### 2.2 Check and Validate the Journal

##### Procedure

Complete these steps to check and validate the journal:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The DD-CPJL journal lines are created (2.1 Create the Direct Debit Journal).<br>Responsibility:<br>• Receipting Officer |
| 1. *Review* the **Credit** column. | Look for negative and zero amounts: they stop the journal from posting.<br>***If…** │ **Then…***<br>◦ A line is negative.: *Look for a debit for the same customer that it can be matched against.*; *If there is none, delete the line.*<br>◦ A line is zero.: *Delete the line.* |
| 2. *Check* the **bank account** and **method of payment**. | Check that every line has the method of payment, **Offset account type** **Bank** and the run's bank account in **Offset account**. |
| 3. *Sort* the **Account** column. | Sort **Account** from A to Z, so lines for the same customer sit together. |
| 4. *Merge* each **duplicate customer**. | A customer can appear twice when their invoices were created in different systems (D365 and CargoWise). For each one:<br>• Select both lines; the footer shows their total.<br>• Enter the total in **Credit** on the first line.<br>• Delete the second line. |
| 5. *Click* **Settle transactions**. | With the merged line selected, click **Settle transactions**. |
| 6. *Click* **Unmark all**. | Click **Unmark all**, so no invoice stays marked against the line, and close the page.<br>**Note:** Check that the line's amount has not changed. If it has, enter the total again. |
| 7. *Check* the **number of lines**. | Compare the number of customers with the previous run of the same method of payment. A difference can be a customer who opted out or was excluded; ask the Collections Officer when it is not expected. |
| 8. *Click* **Validate direct debit**. | Click **Validate** > **Validate direct debit**.<br>**Important:** Use **Validate direct debit**, not **Simulate posting**. Simulate posting checks the journal as an ordinary payment journal and gives different errors. |
| 9. *Review* the **result**. | Check the message:<br>***If…** │ **Then…***<br>◦ No errors.: *Continue to **2.3 Submit the Journal for Approval**.*<br>◦ *Exception found in journal batch number*: *Click ***Exception list*** on the action pane.*; *Correct each line it shows, for example clear the marks in ***Settle transactions*** where they do not match the line amount.*; *Close the exception list.*; *Repeat this step.* |
| *STEP COMPLETE* | • The journal is validated with no exceptions.<br>• Continue to 2.3 Submit the Journal for Approval |

#### 2.3 Submit the Journal for Approval

##### Procedure

Complete these steps to submit the journal for approval:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The journal is validated with no exceptions (2.2 Check and Validate the Journal).<br>Responsibility:<br>• Receipting Officer |
| 1. *Return* to the **Customer payment journal** page. | Click the back arrow to return to the list of journals. |
| 2. *Select* the **journal**. | Select the journal's row, so it is highlighted. |
| 3. *Click* **Workflow**. | Click **Workflow** > **Submit**. The submit dialog opens. |
| 4. *Click* **Submit**. | Add a comment only for a resubmission or an issue the Approvers should know about, then click **Submit**. |
| 5. *Post* the journal in the **DD approval chat**. | In Teams, post the entity, the bank account and the debit date, for example *WBC AU DD Monthly 14.11.2026, bank account 45, please approve*. The Approvers act on the chat message. |
| 6. *Click* **View history**. | Click **Workflow** > **View history** to see who has approved.<br>***If…** │ **Then…***<br>◦ Both approvals are in.: *Continue to **2.4 Send the Direct Debit File to the Bank**.*<br>◦ An approval is still missing after a couple of hours.: *Tag the Approver who has not approved in the DD approval chat.*<br>◦ The journal is rejected or returned.: *Read the comment in the history.*; *Correct the journal (**2.2 Check and Validate the Journal**).*; *Submit it again, with a comment.* |
| *STEP COMPLETE* | • The journal is approved the same day.<br>• Continue to 2.4 Send the Direct Debit File to the Bank |

#### 2.4 Send the Direct Debit File to the Bank

> **Important:** Set the **Effective date** before you click **Begin Processing**. The file is debited on its Effective date, which does not come from the journal: a file sent with today's date debits customers today. `[[Q01] G240-13]`

##### Procedure

Complete these steps to send the direct debit file to the bank:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The journal is approved (2.3 Submit the Journal for Approval).<br>Responsibility:<br>• Receipting Officer |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right), for example **101A**. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Create and send direct debit** page. | From the **Navigation Pane**, *select*:<br>• Treasury Automation Suite<br>• Periodic<br>• Accounts receivable<br>• Create and send direct debit |
| 4. *Find* the **approved journal**. | An approved journal takes a few minutes to appear as a new **Outbound id** with **Outbound status** **Not processed**. Refresh the page until it does. |
| 5. *Select* the **row**. | Click the row so it is highlighted. Do not tick it yet. |
| 6. *Click* **Select/view payments**. | Click **Select/view payments** and check it is the run you expect: the method of payment and the number of lines. |
| 7. *Check* the **payment details**. | Open the payment details and add the footer with the **Sum** of the amount, then check:<br>• The number of rows equals the number of customers in the journal.<br>• The total equals the journal's total, in the transaction currency.<br>• Every line has the bank account, currency, method of payment and payment date.<br>**Note:** Do not compare the value on the previous page: it is in the accounting currency, not the transaction currency. |
| 8. *Return* to **Create and send direct debit**. | Click the back arrow. |
| 9. *Enter* the **Effective date**. | On the row, enter the debit date in **Effective date**: the next business day when the debit date falls on a weekend. |
| 10. *Select* the **row**. | Tick the row. **Next Action** shows **Create & Send**. |
| 11. *Click* **Begin Processing**. | Click **Begin Processing**. When D365 shows *Process complete*, **Outbound status** changes to **Transmitted**. |
| 12. *Repeat* for each **file**. | Send one file at a time, checking each as above. |
| *PROCESS COMPLETE* | Outcomes:<br>• The direct debit file is Transmitted. Bank Fabric sends it to the bank in its next hourly batch, and the bank debits the customers on the Effective date.<br>• Follow the file in 4.1 Check the Bank's Responses. |

#### 2.5 Run an Ad Hoc Direct Debit

##### Procedure

Complete these steps to run an ad hoc direct debit:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A Collections Officer's ad hoc request, received in the shared Accounts Receivable inbox by 12:00, naming the customer, the invoice and the date.<br>Responsibility:<br>• Receipting Officer |
| 1. *Check* the **request**. | In the shared Accounts Receivable inbox, check the request names the customer, the invoice and the debit date, and arrived by 12:00. A later request is processed the next day. |
| 2. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right), for example **101A**. |
| 3. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 4. *Navigate* to the **Customer payment journal** page. | From the **Navigation Pane**, *select*:<br>• Accounts receivable<br>• Payments<br>• Customer payment journal |
| 5. *Click* **New**. | Click **New**, select **DD-CPJL** in **Name**, and enter a description with *Ad hoc*, for example *WBC NZ DD Ad hoc 06.11.2026*. |
| 6. *Click* **Lines**. | Click **Lines** to open the journal lines. |
| 7. *Enter* the **customer** and **invoice**. `[[Q05] G240-21]` | Add a line for the customer, select the requested invoice, and check the line's method of payment, payment date and bank account, as in 2.1 Create the Direct Debit Journal, steps 15 to 18. Do not run a payment proposal. |
| 8. *Validate* and **submit** the journal. | Validate the journal (2.2 Check and Validate the Journal), then submit it and post it in the DD approval chat as an ad hoc request (2.3 Submit the Journal for Approval). |
| 9. *Send* the **file**. | Once it is approved, send the file with the requested date as its **Effective date** (2.4 Send the Direct Debit File to the Bank). |
| *PROCESS COMPLETE* | Outcomes:<br>• The ad hoc direct debit file is Transmitted to the bank, for the requested date. |

### 3. Approve a Direct Debit Journal

##### Description

Each direct debit journal must be approved in the D365 workflow before its file can be sent. Two Approvers approve each journal. Approve it the same day it is submitted: a run approved late misses its bank batch.

##### Responsibility
- Approver (Group Billing and Credit Manager, Collections Manager, Senior Collections Specialist or Group Financial Controller): reviews and approves direct debit journals.

##### Initiation
- The email *Please approve direct debit journal*, or a request in the DD approval chat.

##### Procedure

Complete these steps to approve a direct debit journal:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A direct debit journal is submitted and assigned to you.<br>Responsibility:<br>• Approver |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right), for example **101A**. |
| 2. *Open* your **work items**. | On the dashboard, open **Work items assigned to me**, or *select*:<br>• Common<br>• Common<br>• Work items |
| 3. *Click* the **work item ID**. | Click the ID of the direct debit journal approval to open the journal. |
| 4. *Review* the **journal**. | Check the description (entity, bank account and debit date), the lines and the total. |
| 5. *Select* the **action**. | Click **Workflow** and select:<br>***Option** │ **Meaning***<br>◦ Approve: *The journal is correct.*<br>◦ Request change: *Return it to the Receipting Officer to correct.*<br>◦ Reject: *Stop the run.* |
| 6. *Enter* a **Comment**. | Explain a Request change or Reject, then confirm. |
| 7. *Confirm* in the **DD approval chat**. | Reply in the DD approval chat once you have acted, so the Receipting Officer knows. |
| *PROCESS COMPLETE* | Outcomes:<br>• The journal is approved, or returned to the Receipting Officer with a comment. |

### 4. Follow Up a Direct Debit

##### Description

A file is not finished when it is sent. The bank responds line by line over the following days; accepted lines post to the customers automatically and rejected lines stay in the journal. Customers' banks can also return a debit later, as a reversal on the bank statement. The automation does not catch everything, so the Receipting Officer checks each file and the bank statement every business day, and tells the Collections Officer about every failure.

##### Responsibility
- Receipting Officer: checks the responses and the bank statement, reverses and reports what needs it, and tells the Collections Officer about failures.
- Collections Officer: contacts the customer about a failed direct debit and says whether to reprocess it.

##### Initiation
- Every business day after the bank statements load, about 8:30 for Australia, for three business days after each debit date (five for the United States).

##### Topic Overview

This topic includes these steps:

| Step | Description |
|---|---|
| 4.1 Check the Bank's Responses | On **Create and send direct debit**, open each recent file's **Line details** and check **Last inbound status**, then check the accepted customers are posted in the journal and **All customers**.<br>**Output**: Every line of the file accepted and posted, or its rejected lines known. |
| 4.2 Handle a Rejected Direct Debit | Filter **Last inbound status** for **Rejected**, export the lines and email the Collections Officer, then reprocess or cancel each line as they say.<br>**Output**: Each rejected line reprocessed or cancelled, with the Collections Officer's instruction. |
| 4.3 Check the Bank Statement for Bounce-backs | On **Imported bank statements**, filter each direct debit bank account and statement date, and check the negative amounts for bounce-backs that did not reach D365.<br>**Output**: Every bounce-back found and posted. |
| 4.4 Reverse a Posted Direct Debit Payment | Optional. On **Direct debit file details**, select a posted line the bank returned and click **Reverse posted payment**, then post the reversal journal.<br>**Output**: The customer's invoice open again. |
| 4.5 Report a Missing Inbound File | Optional. When **Last inbound status** is still blank on the debit date, raise a D365 support ticket, or add to the existing one, with a screenshot of the file.<br>**Output**: The missing response reported and followed until the journal posts. |

#### 4.1 Check the Bank's Responses

##### Procedure

Complete these steps to check the bank's responses:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A direct debit file was sent in the last three business days (five for the United States).<br>• The day's bank statements have loaded, about 8:30 for Australia.<br>Responsibility:<br>• Receipting Officer |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right), for example **101A**. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Create and send direct debit** page. | From the **Navigation Pane**, *select*:<br>• Treasury Automation Suite<br>• Periodic<br>• Accounts receivable<br>• Create and send direct debit |
| 4. *Select* the **file**. | Click a white area of the file's row so it is highlighted, with nothing ticked. Use the method of payment and **Format ID** to find your files (see Methods of Payment and Bank Files). |
| 5. *Click* **Line details**. | Click **Line details**, not **Select/view payments**. **Direct debit file details** shows each customer line with its **Last inbound status**. |
| 6. *Review* **Last inbound status**. | Check each line:<br>***If…** │ **Then…***<br>◦ Every line is accepted.: *Continue with step 7.*<br>◦ A line is **Rejected**.: *Go to **4.2 Handle a Rejected Direct Debit**.*<br>◦ The status is blank on the debit date.: *Go to **4.5 Report a Missing Inbound File**.*<br>**Note:** An accepted line can still change to Rejected: check each file for three business days after the debit date, not counting weekends; five for the United States. |
| 7. *Open* the **journal**. | In a second browser tab, open **Customer payment journal**, open the run's journal and click **Lines**.<br>Once the bank has responded, only rejected lines stay in the journal; the accepted lines are posted. |
| 8. *Check* the **customers' accounts**. | For the accepted customers, check the payment is posted in **All customers** > **Transactions**. Do not rely on the status alone. |
| *PROCESS COMPLETE* | Outcomes:<br>• Every line of the file is accepted and posted to the customer, or its rejected lines are known and followed up. |

#### 4.2 Handle a Rejected Direct Debit

##### Procedure

Complete these steps to handle a rejected direct debit:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A line of a direct debit file shows **Rejected** (4.1 Check the Bank's Responses).<br>Responsibility:<br>• Receipting Officer<br>• Collections Officer |
| 1. *Filter* **Last inbound status**. | On **Direct debit file details**, click the **Last inbound status** column, filter for **Rejected** and click **Apply**. |
| 2. *Export* the **rejected lines**. | Export the filtered lines to Excel. |
| 3. *Email* the **Collections Officer**. | Send the rejected customers to the Collections Officer and ask how to proceed. The bank gives no reason: include a screenshot of each line. |
| 4. *Follow* the **instruction**. | Wait for the Collections Officer, who contacts the customer. Do not reprocess a direct debit only because it was rejected.<br>***If…** │ **Then…***<br>◦ The customer agrees to be debited again.: *Resubmit the rejected line for approval and send it.*; *Or process it as an ad hoc direct debit (**2.5 Run an Ad Hoc Direct Debit**).*<br>◦ The customer will pay by EFT instead.: *Cancel the rejected line, so the invoice is open for the customer's payment.*<br>◦ The rejection has a system cause.: *Investigate it.*; *Report it (**4.5 Report a Missing Inbound File**).*<br><mark>Steps to resubmit or cancel a rejected line: to be confirmed.</mark> `[[Q02] G240-14]` |
| *PROCESS COMPLETE* | Outcomes:<br>• Each rejected line is reprocessed or cancelled, on the Collections Officer's instruction. |

#### 4.3 Check the Bank Statement for Bounce-backs

Bounce-backs and refunds arrive as negative amounts on the bank statement. Most reach **Process customer settlements** and reverse automatically, but not all. Check the statement of each direct debit bank account every business day, especially in the days after a run. Matching the direct debits themselves is the Bank Reconciler's (410 Bank Reconciliation).

##### Procedure

Complete these steps to check the bank statement for bounce-backs:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The day's bank statements have loaded, about 8:30 for Australia. There is no statement for a weekend.<br>Responsibility:<br>• Receipting Officer |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right), for example **101A**. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Imported bank statements** page. | From the **Navigation Pane**, *select*:<br>• Treasury Automation Suite<br>• Periodic<br>• Bank<br>• Auto-created statements<br>• Imported bank statements<br>**Note:** Not **Imported bank transactions**, which lists the files imported. |
| 4. *Filter* the **bank account**. | Set **View** to **All**, and select one direct debit bank account in **Bank account**, for example **100045BANK** for Australia. Check each account in turn. |
| 5. *Filter* the **Bank statement date**. | Filter **Bank statement date** to the days you have not yet checked. A row without a **Bank statement** number, such as the opening balance, is not a statement. |
| 6. *Open* the **statement**. | Open the statement to see its transactions.<br>**Note:** Check the statement even when **Import un-matched count** shows zero. |
| 7. *Filter* the **Amount**. | Filter **Amount** to less than zero. Only negative amounts, money leaving the account, can be bounce-backs or refunds. |
| 8. *Review* each **negative amount**. | Read the transaction note:<br>***If…** │ **Then…***<br>◦ It names a direct debit journal (*101-* and the journal number), an invoice or a customer.: *It is a bounce-back. Check it reached ***Process customer settlements***; if not, post it (step 9).*<br>◦ It says *AR refund*, with a customer code.: *It is a refund paid by Accounts Payable. Check it against the customer's open transactions.*<br>◦ It is intercompany (*IC*), a bank fee or a merchant fee.: *Leave it: it is not a customer payment.*<br>◦ You cannot tell.: *Check the customer's open transactions for the same amount, or ask in the team chat.* |
| 9. *Post* the **bounce-back**. | Post a bounce-back that did not reach Process customer settlements, and tell the Collections Officer.<br><mark>How to post a bounce-back by hand: to be confirmed.</mark> `[[Q04] G240-15]` |
| *PROCESS COMPLETE* | Outcomes:<br>• Every bounce-back and refund on the direct debit bank accounts is in D365, and the Collections Officer knows about each failed direct debit. |

#### 4.4 Reverse a Posted Direct Debit Payment

Use this topic when the bank returns a direct debit after it was posted to the customer. **Reverse posted payment** creates a reversal in a **CPJL** journal with method of payment **DDREV**; it is not posted automatically, so you review and post it. A payment posted in a manual customer payment journal is reversed as in 220 Customer Payments, section 3.2.

##### Procedure

Complete these steps to reverse a posted direct debit payment:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A posted direct debit payment was returned by the bank, and the return is confirmed.<br>Responsibility:<br>• Receipting Officer |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right), for example **101A**. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Create and send direct debit** page. | From the **Navigation Pane**, *select*:<br>• Treasury Automation Suite<br>• Periodic<br>• Accounts receivable<br>• Create and send direct debit |
| 4. *Click* **Line details**. | Select the file that holds the payment and click **Line details**. |
| 5. *Select* the **line**. | Select the customer line the bank returned. |
| 6. *Click* **Reverse posted payment**. | Click **Reverse posted payment**. D365 creates the reversal in a **CPJL** journal, with method of payment **DDREV**.<br><mark>Reverse posted payment: steps from the configuration document, to be confirmed.</mark> `[[Q03] G240-16]` |
| 7. *Open* the **reversal journal**. | Open the reversal journal from the **Customer payment journal** page:<br>• Accounts receivable<br>• Payments<br>• Customer payment journal |
| 8. *Review* the **lines**. | Check the customer, invoice and amount of each reversal line. |
| 9. *Click* **Post**. | Click **Post**. The customer's invoice is open again, and the Collections Officer can follow it up. |
| *PROCESS COMPLETE* | Outcomes:<br>• The returned direct debit is reversed, and the customer's invoice is open again. |

#### 4.5 Report a Missing Inbound File

Without the bank's inbound file, a journal never posts. When **Last inbound status** is still blank on the debit date, report it: do not wait, and do not process the file again.

##### Procedure

Complete these steps to report a missing inbound file:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A direct debit file has no **Last inbound status** on its debit date (4.1 Check the Bank's Responses).<br>Responsibility:<br>• Receipting Officer |
| 1. *Take* a **screenshot**. | On **Create and send direct debit**, take a screenshot of the whole screen, showing the entity, the journal and the blank **Last inbound status**. |
| 2. *Check* for an existing **ticket**. | Check whether the issue is already reported, for example by asking in the team chat.<br>***If…** │ **Then…***<br>◦ A ticket exists.: *Add a comment with the screenshot, for example **The NZD file has not come back with the inbound file**.*; *Do not raise a new ticket.*<br>◦ There is no ticket.: *Raise a D365 support ticket**.*; *Give the entity, the journal, how you reached the page, what you expected and the screenshot.* |
| 3. *Follow* the **ticket**. | Check the file each day until the inbound file arrives and the journal posts. The issue stays yours until then. |
| *PROCESS COMPLETE* | Outcomes:<br>• The missing response is reported, and followed until the journal posts. |

### 5. Credit Card Payments

##### Description

Customers agree to pay by credit card on a credit card agreement (CCA). Credit card payments are not yet processed in D365: they are taken in the card payment platforms, and ad hoc credit card requests follow the same 12:00 cut-off as direct debits. This topic is a placeholder until credit cards are processed in D365.

<mark><mark>Credit card payments in D365: being worked on.</mark> `[[Q09] G240-09]`</mark>

---

## Part 3: Reports (Direct Debit and Credit Card Payments)

##### Overview

This page lists the reports that give quick access to direct debit information.

<mark><mark>Reports used in direct debit work: to be confirmed.</mark> `[[Q10] G240-20]`</mark>

---

## Additional Resources
