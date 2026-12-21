# PG-398 RCTI and RCI: Markdown preview

Preview of [`CLAUDE-398-RCTI and RCI PG v1.1.docx`](CLAUDE-398-RCTI%20and%20RCI%20PG%20v1.1.docx), built from the Word file by [`to_md.py`](build/to_md.py). The Word file is the editable source (PG-Rules 2.2); the cover, the Contents and Additional Resources are in the Word file only. Markers such as `[G398-01]` show where a review comment sits; the items are in the [validation register](398-RCTI%20and%20RCI-Validation.md).

---

## Part 1: What do I need to know? (RCTI and RCI)

### High-level process

##### Part Description

Raise recipient-created invoices for self-billing arrangements using the **VIJR** tax invoice journal. AR prepares the workbook, AP uploads it, AR approves the journal and AP posts it. **Customs Pilot** invoices are sent from D365; **Data Service Agreement (DSA)** invoices are issued in CW1 and require AR customer/supplier netting (399 Customer and Supplier Netting).

##### Initiation
- A self-billing arrangement requires an RCTI or RCI transaction to be raised through D365.

##### Stream

| Stream | Process Area | Key Roles |
|---|---|---|
| **O2C / P2P** | RCTI / RCI self-billing | • Accounts Receivable team<br>• Accounts Payable team |

##### Process

The high-level process is as follows:

| # | Action | Who | When | Where |
|---|---|---|---|---|
| 1 | RCTI / RCI Core Process | Accounts Receivable, Accounts Payable | A self-billing arrangement requires an RCTI or RCI transaction. | **D365, Excel** |
| 1.1 | Prepare and Hand Off the VIJR Workbook | Accounts Receivable | A self-billing transaction is required. | **Excel, SharePoint, email** |
| 1.2 | Upload and Submit the VIJR Journal | Accounts Payable | The workbook is received. | **D365** |
| 1.3 | Approve the VIJR Journal | Accounts Receivable | The approval request is received. | **D365, email** |
| 1.4 | Post the Approved VIJR Journal | Accounts Payable | AR approval is received. | **D365** |
| 1.5 | Review and Send Customs Pilot Invoices | Accounts Payable | A Customs Pilot invoice is posted (Customs Pilot only). | **D365** |
| 2 | Reverse a Posted VIJR Journal | Users with journal access; no additional reversal approval | A posted error is identified. | **D365** |

### Roles and responsibilities

##### Overview

AR prepares the workbook and approves the VIJR journal. AP uploads, submits and posts it. Approval and rejection notifications are manual; tax invoice journals do not use an approval workflow.

| **Tasks / Business Roles** | **Accounts Receivable team** | **Accounts Payable team** |
|---|---|---|
| 1. RCTI / RCI Core Process | R | R |
| 1.1 Prepare and Hand Off the VIJR Workbook | R |  |
| 1.2 Upload and Submit the VIJR Journal |  | R |
| 1.3 Approve the VIJR Journal | R |  |
| 1.4 Post the Approved VIJR Journal |  | R |
| 1.5 Review and Send Customs Pilot Invoices |  | R |
| 2. Reverse a Posted VIJR Journal |  | R |

*R = Responsible

### Key concepts

##### Overview

**RCTI** applies to GST-registered vendors; **RCI** applies to vendors not registered for GST. The following concepts and prerequisites apply to this self-billing process.

##### Journal and invoice concepts

| Term | Description |
|---|---|
| **RCTI** | Recipient Created Tax Invoice. The buyer creates the invoice on behalf of the vendor under the self-billing arrangement. |
| **RCI** | Recipient Created Invoice. Used for vendors not registered for GST. |
| **VIJR** | The tax invoice journal name used for this process. Access and approval controls assign preparation, upload and posting, and approval, to the relevant teams. |
| **AMCS template** | The workbook supports single and bulk VIJR transactions. Its sheets are **Template Guide** and **Vendor Invoice RCTI**. |
| **Customs Pilot (Type 1)** | Vendor group **97**. No netting function in this process. The invoice is sent from D365. |
| **Data Service Agreement (DSA) (Type 2)** | Vendor group **96**. AR issues the invoice in CW1. Skip D365 invoice sending and perform customer/supplier netting under 399 Customer and Supplier Netting. |

##### Vendor master prerequisites

Business process owners: the O2C business process owner and the P2P business process owner. Refer to 300 Vendor Onboarding and Maintenance for vendor setup and 399 Customer and Supplier Netting for DSA netting.

| Condition | Required configuration |
|---|---|
| **Vendor group** | **97** for Customs Pilot; **96** for DSA. |
| **GST registration flag** | **Yes** for a GST-registered vendor: RCTI. **No** for a vendor not registered for GST: RCI. Apply this distinction to both Customs Pilot (group 97) and DSA (group 96). |
| **Government country code** | **Australia** for both RCTI and RCI, for both vendor types. |
| **Vendor number** | Aligned with the CW1 vendor code. |

##### VIJR workbook

Download the VIJR template, D365 AMCS VIJR Journal RCTI RCI, from the D365 Templates location. Follow **Template Guide** for mandatory and conditional fields, company applicability, accounts, dimensions, tax codes, invoice numbering and grouping, and dates. Populate **Vendor Invoice RCTI** with the transaction data. Use the revised template with sample transaction rows removed. Excel or CSV is accepted for import.

---

## Part 2: How do I do it? (RCTI and RCI)

### 1. RCTI / RCI Core Process

##### Description

The core process raises a recipient-created invoice through the **VIJR** tax invoice journal. AR prepares the workbook and hands it to AP; AP uploads it through AMCS, validates the journal and submits it for approval; AR approves it; AP posts it. For **Customs Pilot** vendors, AP then reviews the generated invoice and sends it from D365. **DSA** invoices are issued in CW1 by AR and skip the D365 sending step.

##### Responsibility
- Accounts Receivable team: prepares and hands off the VIJR workbook, and approves the VIJR journal.
- Accounts Payable team: uploads, submits and posts the journal, and sends Customs Pilot invoices.

##### Initiation
- A self-billing arrangement requires an RCTI or RCI transaction to be raised through D365.

##### Topic Overview

This topic includes these steps:

| Step | Description |
|---|---|
| 1.1 Prepare and Hand Off the VIJR Workbook | AR opens the VIJR template, populates **Vendor Invoice RCTI** following **Template Guide**, reviews the data against the supporting documents, saves the file as Excel or CSV and emails it with the supporting information to AP.<br>**Output**: The completed workbook with AP, ready for upload. |
| 1.2 Upload and Submit the VIJR Journal | AP imports the workbook through **Avantiico Multi Company Solution** > **Import GL file**, transfers it from **Ledger journal imports**, opens the journal in **Tax invoice journal**, runs **Validate** > **Simulate posting**, adds the supporting files in **Attachments**, clicks **Ready to submit** and emails the AR approver.<br>**Output**: The journal locked and ready for AR approval; the AR approver has the journal batch number. |
| 1.3 Approve the VIJR Journal | AR opens the journal in **Tax invoice journal**, reviews amounts, vendor, accounts, dimensions and description, then under **Approval** selects **Approve**, **Request change** or **Reject**, and notifies AP.<br>**Output**: The journal approved and AP notified to post, or returned to AP for amendment or resubmission. |
| 1.4 Post the Approved VIJR Journal | AP opens the approved journal in **Tax invoice journal**, clicks **Post**, checks the result and reviews the details in **Voucher**.<br>**Output**: The VIJR journal posted, with voucher details available. |
| 1.5 Review and Send Customs Pilot Invoices | Customs Pilot only. AP opens the posted journal from the **Vendor tax invoice entry** workspace, reviews the **Original preview** of the invoice, then sends it through **Preview/Print** to the vendor recipient and checks the email banner.<br>**Output**: The invoice sent to the configured vendor recipient. |

#### 1.1 Prepare and Hand Off the VIJR Workbook

**Off-system**: this step is completed outside D365, in the VIJR template, in Excel or CSV, and email.

##### Description

Prepare the RCTI/RCI journal data and provide AP with the completed workbook and supporting information for D365 upload.

##### Procedure

Complete these steps to prepare and hand off the VIJR workbook:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The self-billing transaction information and supporting documents are available.<br>• Vendor master configuration meets the Vendor master prerequisites in Part 1.<br>Responsibility:<br>• Accounts Receivable team |
| 1. *Open* the **VIJR template**. `[G398-01]` | Download D365 AMCS VIJR Journal RCTI RCI and follow its guidance (**Template Guide**). |
| 2. *Populate* the **transaction data**. | Enter the transactions in **Vendor Invoice RCTI**, using the revised template with sample transaction rows removed. Do not treat example values as transaction defaults. |
| 3. *Review* the **data**. | Check the workbook before saving it:<br>• Legal-entity assignments.<br>• Vendor accounts.<br>• Amounts against supporting documents.<br>• Relevant dates against supporting documents.<br>• All required fields are complete. |
| 4. *Save* the **workbook**. | Save the completed file as Excel or CSV and close it. |
| 5. *Email* the **workbook** to AP. | Email the completed file and supporting information to AP. |
| *STEP COMPLETE* | • AP receives the completed workbook and uploads it.<br>• Continue to 1.2 Upload and Submit the VIJR Journal |

#### 1.2 Upload and Submit the VIJR Journal

##### Procedure

Use the configured AMCS import settings. For upload or validation errors, review the system message, troubleshoot and resolve the issue, then retry or revalidate as appropriate. If you need help, Raise a D365 support ticket with the BAU Support team.

Complete these steps to upload and submit the VIJR journal:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The completed VIJR AMCS workbook and supporting information have been received from AR.<br>• The workbook uses the current VIJR AMCS template and the required fields are complete.<br>• Supporting files are available for attachment to the journal.<br>Responsibility:<br>• Accounts Payable team with VIJR upload access. The Accounts Receivable team approves the journal before AP posts it. |
| 1. *Check* the **Entity**. | AMCS upload can be initiated from any signed-in entity. Use the configured import process. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to **Import GL file**. | From the **Navigation Pane**, select:<br>• Avantiico Multi Company Solution<br>• Ledger journal<br>• Import<br>• Import GL file |
| 4. *Select* the **Name**. | Select **VIJR** in the **Import GL file** pane. |
| 5. *Enter* the **Description**. | Use a description identifying the journal being uploaded. |
| 6. *Click* **Select file**. | This control is beside **Select file for upload**. |
| 7. *Select* the completed **workbook**. | Use the completed Excel or CSV file received from AR. Retain the configured import settings. |
| 8. *Click* **OK**. | The system processes the upload and performs initial validation. |
| 9. *Check* the **upload result**. | Review the success or error message. Use the **Notification** bell for system messages. Troubleshoot and resolve errors before retrying the upload; do not transfer an unsuccessful upload. If you need help, Raise a D365 support ticket with the BAU Support team. |
| 10. *Navigate* to the **Ledger journal imports** page. | From the **Navigation Pane**, select:<br>• Modules<br>• Avantiico Multi Company Solution<br>• Ledger journal<br>• Inquiries<br>• Ledger journal imports |
| 11. *Select* the uploaded **journal**. | Identify the intended import using its **Created by** value or the newest transaction. Check that the upload has completed successfully and the status is **Lines Checked**. |
| 12. *Click* **Functions**. | Use the command on the main toolbar. |
| 13. *Click* **Transfer**. | The **Transfer** pane opens. |
| 14. *Click* **Yes to all**. | Select the entries in the transfer list for the intended upload. |
| 15. *Click* **OK**. | The transfer creates journal entries in D365. |
| 16. *Confirm* the **transfer result**. | Confirm that **Operation completed** is displayed. |
| 17. *Navigate* to the **Tax invoice journal** page. | From the **Navigation Pane**, select:<br>• Modules<br>• Accounts payable<br>• Invoices<br>• Tax invoice journal |
| 18. *Click* the **Journal batch number**. | Identify the created VIJR journal, using **Show user-created only** or the journal name as optional filters, and open it. |
| 19. *Review* the populated **journal fields**. | Compare transferred fields with the completed file and **Template Guide** requirements, including company, account, dimension, tax, date and amount information. |
| 20. *Click* **Validate**. | Use the main toolbar. |
| 21. *Click* **Simulate posting**. | The system validates the journal. |
| 22. *Check* the **validation result**. | Check for validation errors. Troubleshoot and resolve any issues, then repeat validation before submitting for approval. If you need help, Raise a D365 support ticket with the BAU Support team. AR approval remains required before AP posts. |
| 23. *Click* **Attachments**. | Use the standard attachment functionality to add supporting Excel, CSV or PDF files to the journal. |
| 24. *Click* **New**. | Open the attachment type choices. |
| 25. *Select* **File**. | Use **File** for supporting Excel, CSV or PDF documents. |
| 26. *Click* **Browse**. | Find the supporting document in the **Upload document** page. |
| 27. *Select* the supporting **file**. | The selected document uploads and appears in the attachments pane. |
| 28. *Review* the **attachment preview**. | Confirm that the correct supporting document was added to the journal. The paperclip displays a count when attachments exist. |
| 29. *Click* **Ready to submit**. | On the journal toolbar. The journal becomes locked for editing while awaiting approval. |
| 30. *Email* the **AR approver**. | Include the **Journal batch number** and advise that the journal is ready for approval. Tax invoice journals do not use an approval workflow; notification is manual. |
| *STEP COMPLETE* | • The journal is ready for AR approval and locked for editing.<br>• The AR approver has been notified with the journal batch number.<br>• AR team: continue to 1.3 Approve the VIJR Journal |

#### 1.3 Approve the VIJR Journal

##### Procedure

Review the journal and approve valid entries before AP posts them. Use **Request change** when the journal is generally valid but requires amendment before approval. Use **Reject** when the journal should not proceed and requires complete resubmission or recreation. Either choice unlocks the journal for correction and resubmission. The Accounts Payable team retains responsibility for posting.

Complete these steps to approve the VIJR journal:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• AP has submitted the VIJR journal and manually provided the journal batch number to AR.<br>• The journal is locked for editing and ready for AR review.<br>• Supporting contract and transaction information is available for review.<br>• The approver knows whether to approve, request change or reject based on the review outcome.<br>Responsibility:<br>• Accounts Receivable team with VIJR approval access. |
| 1. *Check* the **Entity**. | The signed-in legal entity must be the entity containing the required journal. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Tax invoice journal** page. | From the **Navigation Pane**, select:<br>• Accounts payable<br>• Invoices<br>• Tax invoice journal |
| 4. *Click* the **Journal batch number**. | Find the journal with the **Journal batch number** supplied by AP, or with the available filters, and open the journal voucher page. |
| 5. *Review* the **Debit Amounts**. | Compare with the supporting information. |
| 6. *Review* the **Credit Amounts**. | Compare with the supporting information. |
| 7. *Review* the **Vendor Details**. | Check alignment with the contract. |
| 8. *Review* the **Accounts**. | Check that the correct accounts are used. |
| 9. *Review* the **Financial Dimensions**. | Check that the correct dimensions are used. |
| 10. *Review* the **Description**. | Check that the description clearly explains the transaction. |
| 11. *Review* compliance with **approval rules**. | Use the company policies and approval rules applicable to this journal. |
| 12. *Click* **Approval**. | Do what fits the review outcome:<br>***If…** │ **Then…***<br>◦ The journal passes the review checks.: *Click ***Approve***.*; *Manually advise the AP preparer that the journal is approved and ready to post.*; *Continue to **1.4 Post the Approved VIJR Journal**.*<br>◦ The journal is generally valid but needs amendment.: *Select ***Request change*** and confirm the selection.*; *Confirm the journal is unlocked.*; *Notify the AP preparer, with detailed feedback and the required amendments.*<br>◦ The journal should not proceed.: *Select ***Reject*** and confirm the selection.*; *Confirm the journal is unlocked.*; *Notify the AP preparer, with the reason for rejection.*<br>AP corrects or recreates a returned journal as appropriate, then repeats 1.2 Upload and Submit the VIJR Journal from the applicable stage for AR approval. |
| *STEP COMPLETE* | • AR has either approved the journal and notified AP to post, or returned the journal for amendment or resubmission. Journals returned through **Request change** or **Reject** must be resubmitted and approved before posting.<br>• AP team: continue to 1.4 Post the Approved VIJR Journal |

#### 1.4 Post the Approved VIJR Journal

##### Procedure

Complete these steps to post the approved VIJR journal:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• AR approval has been obtained and communicated to AP.<br>• The approved journal batch number is available.<br>• The journal remains approved and ready for posting.<br>Responsibility:<br>• Accounts Payable team users authorized to post VIJR journals. |
| 1. *Check* the **Entity**. | The signed-in legal entity must be the entity containing the required journal. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Tax invoice journal** page. | From the **Navigation Pane**, select:<br>• Accounts payable<br>• Invoices<br>• Tax invoice journal |
| 4. *Click* the **Journal batch number**. | Find the journal with the batch number in AR's approval notification, and open it. |
| 5. *Click* **Post**. | Post only after AR approval and notification. |
| 6. *Review* the **posting result**. | Confirm successful processing. Review and resolve any system errors before proceeding. If you need help, Raise a D365 support ticket with the BAU Support team. |
| 7. *Click* **Voucher**. | Open the posted journal details. |
| 8. *Review* the **voucher details**. | Inspect the posted voucher. **Transaction origin** and **Audit trail** are optional further inquiry options. |
| *STEP COMPLETE* | • The VIJR journal is posted and voucher details are available.<br>• For Customs Pilot vendors, continue with invoice review and sending. For DSA vendors, D365 invoice sending is not required; AR handles customer/supplier netting under 399 Customer and Supplier Netting.<br>• AP team, Customs Pilot vendors: continue to 1.5 Review and Send Customs Pilot Invoices |

#### 1.5 Review and Send Customs Pilot Invoices

##### Procedure

For Type 1 **Customs Pilot** vendors only. Type 2 **DSA** invoices are already issued in CW1 by AR and skip this D365 sending activity. Invoices are emailed to the vendor using the recipient configured in standard vendor setup.

Complete these steps to review and send a Customs Pilot invoice:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The VIJR invoice journal has been posted successfully.<br>• The posted invoice is for a Type 1 Customs Pilot vendor.<br>• The vendor recipient is configured in vendor setup for print management email delivery.<br>Responsibility:<br>• Accounts Payable team: the AP preparer sends the invoice after approval and posting. |
| 1. *Check* the **Entity**. | The signed-in legal entity must be the entity containing the required journal. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Tax invoice journal** page. | From the **Navigation Pane**, select:<br>• Accounts payable<br>• Workspaces<br>• Vendor tax invoice entry<br>• Tax invoice journal |
| 4. *Select* the posted **invoice journal**. | Find it with the available filters, such as **Voucher** containing VIJR, posting date, or the **Created** field to identify the preparer, and select its transaction line. |
| 5. *Click* **Preview/Print**. | Open the invoice output options. |
| 6. *Select* **Original preview**. | The generated invoice opens in PDF format. |
| 7. *Review* the **Invoice Type**. | Confirm **RCTI** for a GST-registered vendor or **RCI** for a vendor not registered for GST. |
| 8. *Review* the **Vendor Details**. | Check that the invoice identifies the correct vendor. |
| 9. *Review* the **Invoice Amounts**. | Check that the amounts are correct. |
| 10. *Review* the **GST Treatment**. | Check GST treatment against the vendor's registration and supporting information.<br>**Important:** Do not send an incorrect invoice. Use 2. Reverse a Posted VIJR Journal where applicable, then correct and resubmit the journal for approval and posting. Escalate unresolved issues: Raise a D365 support ticket. |
| 11. *Click* **Preview/Print**. | Use the posted invoice journal's output options after reviewing the preview. |
| 12. *Send* the **Invoice**. | Use configured print management to email the invoice to the vendor recipient maintained in vendor setup. |
| 13. *Confirm* the **Email Notification**. | The blue banner indicates whether the email was sent successfully. For a failed send, Raise a D365 support ticket. |
| *PROCESS COMPLETE* | Outcomes:<br>• The success banner confirms that the invoice was sent to the configured vendor recipient. |

### 2. Reverse a Posted VIJR Journal

> **Note:** This topic is an exception process. Use it only when a posted VIJR journal contains an error that must be corrected through reversal before the corrected journal is recreated, approved and posted.

##### Description

Reverse a posted journal containing incorrect accounts, dimensions, amounts, currency or invoice details. Reversal creates an equal and opposite entry while preserving the original posting and audit trail.

##### Responsibility
- Users with access to the journal. No additional user restriction or approval requirement applies to journal reversal. The original posting and reversal remain in the audit trail. `[G398-02]`

##### Initiation
- A user identifies an error in a posted VIJR journal.

> **Important:** Reverse only within the same accounting period as the original posting, and only while that period remains open. Do not use a date outside that period.

##### Procedure

Complete these steps to reverse a posted VIJR journal:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The relevant posted VIJR journal has been identified.<br>• The original accounting period remains open.<br>• The reversal date is within the same accounting period as the original posting.<br>• The reversal reason is known and can be documented in the reason comment.<br>Responsibility:<br>• Accounts Payable team |
| 1. *Check* the **Entity**. | The signed-in legal entity must be the entity containing the required journal. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Tax invoice journal** page. | From the **Navigation Pane**, select:<br>• Accounts payable<br>• Invoices<br>• Tax invoice journal |
| 4. *Click* the **Journal batch number**. | Open the posted journal requiring reversal. |
| 5. *Click* **Reverse entire journal**. | The **Reverse transactions** pane opens. |
| 6. *Review* the **reversal details**. | Check that the reversal details relate to the intended posted journal. |
| 7. *Set* **Use existing dates for reversal**. | **Yes** retains the existing dates. **No** allows a new reversal date. The reversal must remain within the original accounting period, which must still be open. |
| 8. *Enter* the **Reversal date**. | Only when **Use existing dates for reversal** is **No**. Enter a date within the same accounting period as the original posting; that period must remain open. |
| 9. *Enter* the **Reason comment**. | Explain why the journal is being reversed. |
| 10. *Click* **Reverse**. | The system processes the reversal. |
| 11. *Confirm* the **reversal message**. | Check that the system displays successful reversal confirmation. |
| 12. *Click* **Voucher**. | Open the **Voucher transactions** page. |
| 13. *Review* the **original entry**. | Identify the original transaction in **Voucher transactions**. |
| 14. *Review* the **reversal entry**. | Check the reversing transaction. **Transactions** and **Reversal tracing** are available for optional further detail. |
| *PROCESS COMPLETE* | Outcomes:<br>• The system confirms reversal.<br>• The original and reversal entries can be reviewed in **Voucher transactions**. |

---

## Part 3: Reports (RCTI and RCI)

##### Overview

There are no additional reports related to the core RCTI and RCI process.

---

## Additional Resources
