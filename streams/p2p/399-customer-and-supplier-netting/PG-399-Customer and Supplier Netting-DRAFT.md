# PG-399 Customer and Supplier Netting: Markdown preview

Preview of [`CLAUDE-399-Customer and Supplier Netting PG v1.1.docx`](CLAUDE-399-Customer%20and%20Supplier%20Netting%20PG%20v1.1.docx), built from the Word file by [`to_md.py`](../398-rcti-and-rci/build/to_md.py). The Word file is the editable source (PG-Rules 2.2); the cover, the Contents and Additional Resources are in the Word file only. Markers such as `[G399-01]` show where a review comment sits; the items are in the [validation register](399-Customer%20and%20Supplier%20Netting-Validation.md).

---

## Part 1: What do I need to know? (Customer and Supplier Netting)

### High-level process

##### Part Description

Customer and supplier netting offsets open Accounts Receivable (AR) and Accounts Payable (AP) transactions for the same business partner. It reduces cash movements by settling matching balances and leaving the net balance outstanding.

##### Initiation
- Open balances for a business partner acting as both a customer and a supplier are identified for netting by the AR/AP team.

##### Stream

| Stream | Process Area | Key Roles |
|---|---|---|
| **O2C / P2P** | Customer and Supplier Netting | • Accounts Receivable team<br>• Accounts Payable team |

##### Process

The high-level process is as follows:

| # | Action | Who | When | Where |
|---|---|---|---|---|
| 1 | Complete Customer and Supplier Netting | AR/AP team | When customer and supplier balances need to be offset under an active agreement. | **D365 F&O, Docentric** |
| 2 | Reverse a Netting Journal | AR/AP team | A posted netting transaction needs reversal. | **D365 F&O** |

### Roles and responsibilities

##### Overview

The AR or AP team performs netting according to the transactions being processed. The process is the same in both streams. This guide illustrates the **Accounts receivable** route; AP users open the same pages from **Accounts payable**.

| **Tasks / Business Roles** | **AR/AP team** |
|---|---|
| 1. Complete Customer and Supplier Netting | R |
| 1.1 Set Up a Netting Agreement | R |
| 1.2 Net Customer and Supplier Balances | R |
| 1.3 Print and Save Netting Advice | R |
| 2. Reverse a Netting Journal | R |

*R = Responsible

### Key concepts

##### Overview

Netting agreements link customer and supplier accounts and define how their open balances are offset.

##### Netting concepts

| Term | Description |
|---|---|
| **Customer/vendor netting** | Offsetting open AR and AP transactions for a business partner that is both a customer and a vendor. Only the net balance remains outstanding. |
| **Netting agreement** | Links customer and vendor accounts for the same partner and defines journal settings, clearing account, participating legal entities and effective dates. |
| **NTJL** | The journal name used for customer/vendor netting. |
| **110004** | The agreed clearing account for netting transactions. |
| **Netting total** | Estimated netting amounts and remaining balances calculated in accounting and reporting currency. |
| **Netting advice** | Output showing the customer and vendor details, netted transactions and netting amount. |
| **Netting history** | Lists posted and reversed netting journals. Use it to generate advice or reverse a posted journal. |

---

## Part 2: How do I do it? (Customer and Supplier Netting)

### 1. Complete Customer and Supplier Netting

##### Description

Customer and supplier netting offsets the open AR and AP transactions of a business partner that is both a customer and a supplier. A **netting agreement** links the customer and vendor accounts; the AR/AP team then selects open customer and supplier invoices under the active agreement and posts a **netting journal**, leaving only the net balance outstanding. Netting advice can be printed and saved for reference.

##### Responsibility
- AR/AP team, according to the transactions being processed.

##### Initiation
- Customer and supplier balances need to be offset under an active agreement.

##### Topic Overview

This topic includes these steps:

| Step | Description |
|---|---|
| 1.1 Set Up a Netting Agreement | On the **Netting agreements** page, click **New**, enter the agreement details (name, description, journal name **NTJL**, clearing account **110004**), add a **Parties** line with the legal entity, customer and vendor accounts and start date, then click **Save** and **Activate**.<br>**Output**: An active netting agreement for the business partner. |
| 1.2 Net Customer and Supplier Balances | On **Customer and supplier balance netting**, select the agreement, click **Create netting**, mark the customer and supplier invoices to net with **Mark selected**, check the **Netting posting date** and **Netting total**, then click **Post**.<br>**Output**: A posted netting journal, with the selected balances netted. |
| 1.3 Print and Save Netting Advice | Optional. On **Customer and supplier balance netting**, select the agreement, open **Netting history**, select the journal, click **Print netting advice**, check the destination is Docentric **Screen**, click **OK** and save a copy if required.<br>**Output**: Netting advice generated with Docentric Screen, and a copy saved if required. |

#### 1.1 Set Up a Netting Agreement

##### Procedure

Complete these steps to set up a netting agreement:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A customer and vendor representing the same business partner need a netting agreement before their balances can be netted.<br>• The customer and vendor accounts representing the same business partner are known.<br>• The **NTJL** journal name and clearing account **110004** are available for the netting agreement.<br>• Applicable financial dimensions are known before the agreement is saved.<br>Responsibility:<br>• AR/AP team, according to the transaction. |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Netting agreements** page. | From the **Navigation Pane**, select:<br>• Accounts receivable<br>• Payments<br>• Netting<br>• Netting agreements<br>**Note:** This guide uses the **Accounts receivable** route; this is the only difference in process between AR and AP. AP users select **Accounts payable**, then follow the same steps. |
| 4. *Click* **New**. | Use the command at the top of the **Netting agreement** page. A new agreement is displayed. |
| 5. *Enter* the **agreement details**. | Complete these fields:<br>***Field** │ **What to do***<br>◦ Name: *A name that clearly identifies the netting agreement.*<br>◦ Description: *Describe the subject of the netting agreement.*<br>◦ Journal name: *Select ***NTJL***, the journal name provided for netting.*<br>◦ Account: *Enter ***110004***, the agreed netting clearing account.*; *Complete applicable financial dimensions using the standard account-entry requirements.* |
| 6. *Click* **Add line**. | Add a row in the **Parties** section. |
| 7. *Enter* the **party details**. | In the **Parties** row, complete these fields:<br>***Field** │ **What to do***<br>◦ Legal entity: *Use the legal-entity fields for the netting transaction. The current deployment uses ***101A***.*<br>◦ Customer account: *The customer account for the business partner.*<br>◦ Vendor account: *The vendor account representing the same business partner.*<br>◦ Start date: *The date on which netting starts for the agreement.*<br>◦ To date: *Leave it blank.* |
| 8. *Review* the **agreement details**. | Check the name, description, journal, clearing account, parties and dates before saving. Required prerequisites and fields must be complete. |
| 9. *Click* **Save**. | Save the agreement. |
| 10. *Click* **Activate**. | Use the header command to make the saved agreement active for netting transactions. |
| *STEP COMPLETE* | • The agreement is saved and activated for netting transactions.<br>• Continue to 1.2 Net Customer and Supplier Balances |

#### 1.2 Net Customer and Supplier Balances

##### Procedure

The AR/AP team selects the transactions appropriate for the customer/vendor. Open current and prior invoices may be included. Review **Netting total** to check that the selected invoices are offset as intended. Approval is not required to post netting transactions.

Complete these steps to net customer and supplier balances:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A netting agreement has been set up and activated.<br>• Open customer and supplier invoices are available for selection.<br>Responsibility:<br>• AR/AP team, according to the transaction. |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Customer and supplier balance netting** page. | From the **Navigation Pane**, select:<br>• Accounts receivable<br>• Payments<br>• Netting<br>• Customer and supplier balance netting<br>**Note:** This guide uses the **Accounts receivable** route; this is the only difference in process between AR and AP. AP users select **Accounts payable**, then follow the same steps. |
| 4. *Select* the **Netting agreement**. | Choose the relevant active agreement from the list. |
| 5. *Click* **Create netting**. | The **Create netting** page opens with information from the selected agreement. |
| 6. *Review* the **customer invoices**. | Review open customer transactions. The AR/AP team determines which current and prior invoices are to be netted. |
| 7. *Select* a **customer invoice**. | Select an invoice intended for netting in **Open customer invoices**. This selection step applies to each customer invoice to be included. |
| 8. *Click* **Mark selected**. | Use the command above **Open customer invoices** to mark the selected customer transactions. |
| 9. *Review* the **supplier invoices**. | Review open supplier transactions and identify those to offset against the selected customer invoices. |
| 10. *Select* a **supplier invoice**. | Select an invoice intended for netting in **Open supplier invoices**. This selection step applies to each supplier invoice to be included. |
| 11. *Click* **Mark selected**. | Use the command above **Open supplier invoices** to mark the selected supplier transactions. |
| 12. *Check* the **Netting posting date**. | The system defaults to today's date. Retain this date for posting. |
| 13. *Set* **Print netting advice**. | Optional: select **Yes** to print advice, or **No** to proceed without it. Advice may be saved for reference and is not required to be sent to the customer. Use Docentric **Screen** for correctly formatted output. |
| 14. *Review* the **Netting total**. | Check that the selected invoices are offset as intended. Review estimated netting amounts and remaining customer and supplier balances in accounting and reporting currency. |
| 15. *Click* **Post**. | Post the selected netting transactions to create the netting journal. Review and resolve any system errors before proceeding. |
| *STEP COMPLETE* | • A posted netting journal is created and the selected balances are netted.<br>• Continue to 1.3 Print and Save Netting Advice |

#### 1.3 Print and Save Netting Advice

##### Procedure

Generate netting advice from **Netting history** using Docentric **Screen** to preserve the correct formatting. Save a copy for future reference if required; sending it to the customer is not required.

Complete these steps to print and save netting advice:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• Netting advice is required for a journal.<br>• The relevant agreement and netting journal are available in **Netting history**.<br>Responsibility:<br>• AR/AP team, according to the transaction. |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Customer and supplier balance netting** page. | From the **Navigation Pane**, select:<br>• Accounts receivable<br>• Payments<br>• Netting<br>• Customer and supplier balance netting<br>**Note:** This guide uses the **Accounts receivable** route; this is the only difference in process between AR and AP. AP users select **Accounts payable**, then follow the same steps. |
| 4. *Select* the **Netting agreement**. | Choose the agreement associated with the journal. |
| 5. *Click* **Netting history**. | The history lists posted and reversed netting journals. |
| 6. *Select* the **journal**. | Choose the journal for which the netting advice is required. |
| 7. *Click* **Print netting advice**. | The **Print netting advice** window is displayed. |
| 8. *Check* the **Destination**. | Use Docentric **Screen** to preserve the advice formatting.<br>***If…** │ **Then…***<br>◦ The destination is already Docentric **Screen**.: *Continue to the next step.*<br>◦ The destination is not Docentric **Screen**.: *Click ***Change***.*; *Click ***Show Docentric destinations***, when Docentric destinations are not already shown.*; *Select ***Screen***.*; *Apply the destination with the standard print settings controls; the path depends on your default setup.* |
| 9. *Click* **OK**. | Generate the report after Docentric **Screen** is selected. |
| 10. *Save* the **netting advice**. | Optional: use the standard report-viewer save or download controls to retain a copy for future reference. |
| *PROCESS COMPLETE* | Outcomes:<br>• Netting advice is generated using Docentric Screen. A copy may be saved for future reference. |

### 2. Reverse a Netting Journal

##### Description

Select a posted netting journal in **Netting history** and reverse it using **Reverse netting**. A **Reversed** status confirms completion.

##### Responsibility
- AR/AP team, according to the transactions being processed.

##### Initiation
- A posted netting transaction needs to be reversed.

> **Important:** Reversals should only occur within the same accounting period as the original posting, and only while that period remains open.

##### Procedure

Complete these steps to reverse a netting journal:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The target journal has been posted and is available in **Netting history**.<br>• The reversal falls within the original accounting period and that period remains open.<br>Responsibility:<br>• AR/AP team, according to the transaction. |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Customer and supplier balance netting** page. | From the **Navigation Pane**, select:<br>• Accounts receivable<br>• Payments<br>• Netting<br>• Customer and supplier balance netting<br>**Note:** This guide uses the **Accounts receivable** route; this is the only difference in process between AR and AP. AP users select **Accounts payable**, then follow the same steps. |
| 4. *Select* the **Netting agreement**. | Choose the agreement associated with the posted netting journal. |
| 5. *Click* **Netting history**. | The history lists posted and reversed netting journals. |
| 6. *Select* the **journal**. | Choose the posted journal that needs reversal. |
| 7. *Click* **Reverse netting**. | The **Reverse transactions** pane is displayed. |
| 8. *Set* **Use existing dates for reversal**. | Use **Yes** to retain the original dates, or **No** to enter a new date. In either case, reversal must be within the original accounting period while it remains open. |
| 9. *Enter* the **Reversal date**. | When a new date is used, enter a date within the same accounting period as the original posting. That period must remain open. |
| 10. *Click* **Reverse**. | Reverse the posted netting journal. |
| 11. *Confirm* the **Status**. | The journal status should display **Reversed** in **Netting history**. |
| *PROCESS COMPLETE* | Outcomes:<br>• The journal is now reversed and the status displays **Reversed** in **Netting history**. |

---

## Part 3: Reports (Customer and Supplier Netting)

##### Overview

There are no additional reports related to the core Customer and Supplier Netting process.

---

## Additional Resources
