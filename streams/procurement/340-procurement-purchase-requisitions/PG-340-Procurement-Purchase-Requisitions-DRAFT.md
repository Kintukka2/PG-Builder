# PG-340 Procurement (Purchase Requisitions): Markdown preview

Preview of [`CLAUDE-340-Procurement (Purchase Requisitions) PG v3.5.docx`](CLAUDE-340-Procurement%20%28Purchase%20Requisitions%29%20PG%20v3.5.docx), built from the Word file by [`build/to_md.py`](build/to_md.py). The Word file is the editable source (PG-Rules 2.2); screenshots, the cover, the Contents and Additional Resources are in the Word file only. Markers such as `[[Q01] G340-01]` show where a review comment sits; the items are in the [validation register](340-Procurement-Purchase-Requisitions-Validation.md).

---

## Part 1: What do I need to know? (Procurement)

### High-level process

##### Part Description

The **Procurement process** supports the acquisition of goods and services in D365 F&O when a business need has been identified. Within the WiseTech procurement operating model, purchases can be initiated through two primary mechanisms:
- **Purchase Requisition (PR)**: typically used for **one-off purchases** that are not covered by an existing supplier contract or purchasing arrangement. A **Reverse-logic PR** is the exception path for confirmed variable-invoice vendors: it creates a single Blanket Purchase Order that many variable-amount invoices draw down.
- **Purchase Agreement (PA)**: typically used for **ongoing vendor arrangements** where multiple Purchase Orders may be created over time against the same agreement.

Under the WiseTech procurement operating model, **Business Requestors** do not directly create **Purchase Requisitions**, **Purchase Agreements** or **Purchase Orders** in D365. Instead, requests for goods or services are submitted through internal request channels, where they are reviewed and processed by procurement support roles:
- **Dedicated Super Users (SU)** review the request and create the **PR or PA** in D365 on behalf of the **Finance**, **IS** and **P&FM** teams, or
- the **Procurement Shared Services (SS)** team reviews the request and creates the **PR or PA** in D365 on behalf of **all other departments**.

Once created, the **PR or PA is submitted into the approval workflow**, which follows a cost center-based approval hierarchy. Depending on the value of the request, approvals may include:
- **Cost Center Owner (Level 1)**
- **SLT Approver or Delegate (Level 2)**
- **Chief Financial Officer, CFO (Level 3)**

See P2P Approval Workflow Rules. Once a PR is approved, D365 automatically converts it into a **Purchase Order (PO)**. Once a PA is approved, the SU or SS representative confirms the PA, which enables POs to be generated against the agreement on the agreed terms.

When goods or services are delivered, the **Business Requestor confirms receipt with the Super User or Shared Services representative**, who records the **Goods Receipt (Product Receipt)** in D365. Recording the Goods Receipt confirms delivery and allows the Accounts Payable process to proceed with invoice matching and payment.

##### Initiation
- A business need for goods or services has been identified, and procurement approval is required before engaging a supplier.
- There is **no existing Purchase Agreement (PA)** covering the purchase, and a **Purchase Order must be generated** through the PR approval workflow.
- For a confirmed variable-invoice vendor, where a single Blanket Purchase Order must cover the total commitment across many expected invoices, a **Reverse-logic PR** is raised (2.4 Create a Reverse-Logic Purchase Requisition for a Blanket Purchase Order).

##### Stream

The **Procurement** process forms part of the **Procure-to-Pay (P2P) stream**, which governs how goods and services are requested, approved, purchased, received, and paid for within WiseTech.

| Stream | Process Area | Key Roles |
|---|---|---|
| **P2P** | Procurement | • Business Requestor<br>• D365 Requestor (SS and SU representative)<br>• L1 Approver (Cost Centre Owners)<br>• L2 Approver (SLT Approver or Delegate)<br>• L3 Approver (CFO) |

##### Process

The high-level process is as follows:

| # | Action | Who | When | Where |
|---|---|---|---|---|
| 1 | Submit Request for Goods and Services | Business Requestor | When goods or services are required and procurement support is needed. | **MS Forms / Outlook** |
| 2 | Raise Purchase Requisition for Goods and Services | Super User / Shared Services (D365 Requestor) | After the request for goods or services has been received and reviewed by the SU or SS representative. | **D365** |
| 3 | Review & Action Purchase Requisition | L1 + L2 + L3 Approvers | After the Purchase Requisition is submitted into the D365 approval workflow. | **D365** |
| 4 | Generate Purchase Order (from Purchase Requisition) | Automated | Automatically triggered once the Purchase Requisition receives final approval. | **Automated (D365)** |
| 5 | Verify Purchase Order is Confirmed | Super User / Shared Services (PO Owner) | After the Purchase Order is automatically generated from the approved Purchase Requisition. | **D365** |
| 6 | Confirm Completed Services or Goods Receipt | Business Requestor; Super User / Shared Services (PO Owner) | When the supplier delivers the goods or services and receipt needs to be recorded in the system. | **D365** |
| 7 | Reverse PO Receipt | Super User / Shared Services (PO Owner) | When a product receipt was recorded incorrectly, before Accounts Payable applies the vendor invoice. | **D365** |

> **Note:** This high-level process reflects the AU procurement operating model, which includes a hybrid Self-Service and Shared Services approach to procurement request management. Business users submit request details, while Super Users or Procurement Shared Services create and manage Purchase Requisitions and Purchase Orders in D365. This procedure guide focuses on the Purchase Requisition activities within D365 and does not cover all downstream Procure-to-Pay (P2P) operational activities.

### Roles and responsibilities

##### Overview

The Super User or Shared Services representative raises Purchase Requisitions on behalf of the business and owns the Purchase Orders they produce. The L1, L2 and L3 Approvers action requisitions and financial PO amendments. P2P Shared Services manages approvals in progress when an approver or preparer cannot. The following table lists the **Procurement (Purchase Requisitions) roles and responsibilities**:

| **Tasks / Business Roles** | **Business Requestor** | **Super User / Shared Services (D365 Requestor)** | **L1 + L2 + L3 Approvers** | **P2P Shared Services** | **Accounts Payable** | **D365 System (automated)** |
|---|---|---|---|---|---|---|
| 1. Submit Request for Goods and Services | R | I |  |  |  |  |
| 2. Raise Purchase Requisition for Goods and Services |  | R |  |  |  |  |
| 2.1 Create Purchase Requisition |  | R |  |  |  |  |
| 2.2 Attach Documentation to a Purchase Requisition |  | R |  |  |  |  |
| 2.3 Submit Purchase Requisition into Approval Workflow | I | R | I |  |  |  |
| 2.3.1 (OPTIONAL) Recall a Purchase Requisition Before Approval | I | R | I |  |  |  |
| 2.4 Create a Reverse-Logic Purchase Requisition for a Blanket Purchase Order |  | R |  |  |  |  |
| 3. Review & Action Purchase Requisition |  |  | R |  |  |  |
| 3.1 Review & Action a Purchase Requisition |  |  | R |  |  |  |
| 3.2 (OPTIONAL) Reassign a Pending Approval |  | I |  | R |  |  |
| 3.3 (OPTIONAL) Recall a Purchase Requisition for Another User | I | I |  | R |  |  |
| 4. Generate Purchase Order (from Purchase Requisition) |  |  |  |  |  | R |
| 5. Verify Purchase Order is Confirmed | I | R |  |  |  |  |
| 5.1 (OPTIONAL) Request Purchase Order Amendment | I | R | I |  |  |  |
| 5.2 Review & Action Purchase Order Amendment |  |  | R |  |  |  |
| 6. Confirm Completed Services or Goods Receipt | R | I |  |  |  |  |
| 6.1 Record Goods Receipt (Product Receipt) | I | R |  |  | I |  |
| 6.2 Record Goods Receipt for a Reverse-Logic Blanket Purchase Order | I | R |  |  | I |  |
| 7. Reverse PO Receipt |  | R |  |  | I |  |

*R = Responsible; I = Informed

> **Note:** The business roles shown above are responsible for completing D365 F&O tasks on a day-to-day basis; however, other business roles may also have access to the same functionality to complete these tasks when required.

### Key concepts

##### Overview

This section explains the **key concepts related to the Procurement (PR–PO–GR)** process, including the reverse-logic exception path.

##### Purchase Requisition Types

Within the operating model, two types of Purchase Requisitions are used, depending on the nature of the purchase:

| Type | Description |
|---|---|
| **Standard PR** | Used to request a **one-off purchase of goods or services** that is not covered by an existing supplier agreement. |
| **Reverse-logic PR** | Used to establish a Blanket Purchase Order for confirmed variable-invoice vendors using reverse Quantity / Unit price logic, allowing multiple variable-amount invoices to draw down a single agreed commitment value. See 2.4 Create a Reverse-Logic Purchase Requisition for a Blanket Purchase Order. |

> **Note:** For recurring purchases or contracted supplier arrangements, procurement should instead be managed through a Purchase Agreement (PA), which allows multiple Purchase Orders to be released from an approved agreement.

##### Reverse-Logic Purchase Requisitions

A **Reverse-logic Purchase Requisition (PR)** is an exception-path PR used to establish a single Blanket Purchase Order for vendors whose invoice amounts or frequency cannot be predetermined, for example cloud services, utilities, property, contractors, freight and consumption-based suppliers. It enters the **total commitment value** (forecast, excl. GST/VAT) in the **Quantity** field and **1.00** in the **Unit price** field. Quantity × Unit price keeps the agreed commitment value at line level, and the resulting Blanket PO can be drawn down by multiple variable-amount invoices over the agreement period. Reverse logic is used **only for confirmed variable-invoice vendors**; the standard PR remains the default for all other vendors.

| Element | Standard PR | Reverse-logic PR |
|---|---|---|
| **Quantity** field | Unit count of items or services. | Total commitment value (excl. GST/VAT). |
| **Unit price** field | Price per unit (excl. GST/VAT). | **1.00** |
| **Unit** of measure | Determined by the item or service. | **Ea**. Other units are not supported: decimal precision is configured for **Ea** only. |
| **Net amount** | Quantity × Unit price. | Equals the Quantity value, because Unit price is 1.00. |
| **Typical use** | One-off purchase. | Blanket commitment to a variable-invoice vendor. |
| **Invoices supported** | One invoice typically matches one PR / PO. | Multiple variable-amount invoices draw down a single Blanket PO over time. |
| **Entity scope** | All entities. | Validated for **AU-100A**, **AU-101A**, **NZ-111A** and **UK-209A**. |
| **Automatic PO email** | Sent to the vendor when the PO is issued. | Not sent when every line has **Site** = **RLPO**. |

##### Procurement Category Split Rule

All lines on a single Purchase Requisition or Purchase Order must share the **same matching configuration**, either **two-way matching** or **three-way matching**, as defined by each line's procurement category. **Two-way and three-way matching procurement categories cannot be combined on the same PR or PO**: combining them disrupts downstream invoice matching. Where a vendor needs both, raise a separate PR for each configuration. The rule applies to **all PRs, including Reverse-logic PRs**.

| Configuration | Goods Receipt | Notes |
|---|---|---|
| **Two-way matching** | Not required. | Invoice processing proceeds directly from OCR validation to D365 posting. |
| **Three-way matching** | Required. See 6.1 Record Goods Receipt (Product Receipt), or 6.2 Record Goods Receipt for a Reverse-Logic Blanket Purchase Order for a reverse-logic Blanket PO. | Product receipts are recorded for each portion of the commitment value as it is received. |

> **Note:** Reverse-logic lines and standard lines may be mixed on the same PR or PO, provided all lines share the same matching configuration.

##### Buffer Lines

A **buffer line** is an optional additional line on a Reverse-logic PR or Blanket PO that holds an agreed buffer value above the primary commitment, to accommodate routine variation and non-forecast spend in actual invoice amounts without a Purchase Order amendment. The buffer is a business decision for each supplier and agreement, documented in the supplier agreement, PO summary approval or business case attached to the PR. A buffer line uses the **same reverse-logic pattern** as the primary line: **Quantity** holds the buffer dollar value, **Unit price** is **1.00**, and **Unit** is **Ea**. `[[Q08] G340-08]`

| Aspect | Description |
|---|---|
| **When to add a buffer line** | When the agreed commitment value may be exceeded by routine variation in invoice amounts, and the department has agreed a buffer, noted in the PO summary approval or business case attached to the PR. |
| **How to add** | At PR creation, click **+ Add line** a second time and populate it with reverse logic. See 2.4 Create a Reverse-Logic Purchase Requisition for a Blanket Purchase Order, step 13. |
| **Matching configuration** | The buffer line shares the matching configuration (two-way or three-way) of the primary line. |
| **Goods Receipt against the buffer line** | Three-way matching only. The buffer line is independent of the primary line; product receipts are recorded against it separately. See 6.2 Record Goods Receipt for a Reverse-Logic Blanket Purchase Order. |

##### Purchase Requisition Status

A **Purchase Requisition (PR)** is assigned a status when it is created. The status updates automatically as the requisition progresses through its review, approval, and fulfilment stages.

| PR Status | Description |
|---|---|
| **Draft** | Created but not yet submitted for review; can still be modified. |
| **In review** | Submitted and currently going through approval workflow review. |
| **Approved** | All review steps are complete and the requisition is approved. |
| **Rejected** | The requisition has been rejected and can be updated and resubmitted. |
| **Cancelled** | The requisition and all lines have been cancelled. |
| **Closed** | The Purchase Order has been generated. |

##### Approval Workflow Notification Rules

D365 F&O sends notifications and reminders to ensure timely approval of procurement requests: `[[Q04] G340-04]`

| Scenario | Outcome |
|---|---|
| **PR has not been approved within 48 hours of submission** | A reminder notification is automatically sent to the assigned approver. |
| **PR remains unapproved 5 business days after the reminder** | The PR is automatically rejected by the system. This configuration resets for each approval level. |
| **PR receives no action within 5 business days of submission** | The PR is automatically rejected by the system. This configuration resets for each approval level. |
| **PR is rejected by an approver** | The requestor receives a rejection notification and may update and resubmit the request if required. |

##### P2P Correspondence

D365 F&O generates system notifications and emails during the P2P process. These may be sent internally to employees or externally to suppliers, depending on the action being performed.

| Communication Type | Description |
|---|---|
| **Internal D365 Notifications** | Workflow notifications such as **approval requests**, **reminders**, **rejections** and **auto-rejections** are sent automatically by D365 during the approval workflow process.<br>• These emails appear from **WiseTech Global Purchase Orders/Agreements**, with the email address noreplyD365FO@wisetechglobal.com. |
| **External Communications** | Emails are generated by the system and sent externally to suppliers when a **Purchase Order** is issued. These emails are sent from the **No Reply Purchase Orders** mailbox and issued under **WiseTech Global Procurement**. Suppliers are directed to their **WiseTech relationship contact** first, then to **Procurement** at SupplierSupport.mailbox@wisetechglobal.com if needed. **Invoicing and accounts queries** are directed to the appropriate **Accounts Payable** mailbox based on location, such as APANZ@wisetechglobal.com or apemea@wisetechglobal.com.<br>The PO email is not sent when every line of the requisition has **Site** = **RLPO** (2.4 Create a Reverse-Logic Purchase Requisition for a Blanket Purchase Order, step 14). |

##### P2P Approval Workflow Rules

PRs, PAs and subsequent amendments must be approved through the relevant D365 approval workflows. Approvals follow a sequential, cost center-based approval hierarchy: the **Cost Centre** on the requisition lines decides who approves. `[[Q03] G340-03]`

| Document Type | Scenario / Value (USD) | Required Approvals |
|---|---|---|
| **Purchase Requisition** | All PRs | **L1** |
|  | • $25,000 | **L1 + L2** |
|  | • $100,000 | **L1 + L2 + L3** |
| **Purchase Order Amendments** | Non-financial changes | **Auto-approved** (none) |
|  | Financial changes (≤ $100,000) | **L2** |
|  | Financial changes (> $100,000) | **L2 + L3** |
- **Standard PR approvals:** all PR approvals require value-based sequential approval: L1, Cost Centre Owner (all PRs); L2, SLT Approver or Delegate (> $25,000 USD); L3, Chief Financial Officer (> $100,000 USD). Reverse-logic PRs follow the same rules.
- **Auto-approval exceptions:** non-financial amendments to existing Purchase Orders bypass the approval workflow and are approved automatically.
- **PO amendment escalation:** unlike PR approvals, financial changes made through a PO amendment go directly to L2 approval. L3 (CFO) approval is only triggered when the amended PO value exceeds $100,000 USD.

---

## Part 2: How do I do it? (Purchase Requisitions)

### 1. Submit Request for Goods and Services

**Off-system**: this step is completed outside D365, in MS Forms or Outlook.

##### Description

This topic captures the initial **Request for Goods and Services** submitted by a Business Requestor **before a Purchase Requisition is created** in D365. The Request provides the details a Super User or Shared Services representative needs to create the Purchase Requisition in D365 on behalf of the business, in line with the WiseTech procurement operating model.

For a variable-invoice vendor, the Request also confirms that the vendor is eligible for reverse Quantity / Unit price logic and gives the forecast commitment in a summary or business case.

##### Procedure

Complete these steps to submit and review a Request for Goods and Services:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A business need for goods or services has been identified.<br>• The supporting document (quote, contract, statement of work or invoice) is available.<br>Responsibility:<br>• Business Requestor: submits the Request and answers queries.<br>• Super User / Shared Services (D365 Requestor): reviews the Request. |
| 1. *Submit* the **Request for Goods and Services**. | In MS Forms or Outlook, submit the Request with the procurement details and the supporting documentation: the supplier and document reference, what is being purchased (quantity, unit price and currency), who it is for and the business reason.<br>For a variable-invoice vendor, add the forecast commitment and the confirmation that the vendor is eligible for reverse logic. |
| 2. *Review* the **Request**. | The Super User or Shared Services representative confirms that the Request has enough detail to create the Purchase Requisition, including the supplier, the line details and the **Business Unit** and **Cost Centre** to charge. |
| 3. *Answer* the **queries**. | If the Super User or Shared Services representative needs more detail, the Business Requestor answers their queries. |
| *STEP COMPLETE* | • A reviewed Request, ready for the Purchase Requisition.<br>• Continue to 2. Raise Purchase Requisition for Goods and Services |

### 2. Raise Purchase Requisition for Goods and Services

##### Description

The **Raise Purchase Requisition for Goods and Services** topic covers how the Super User or Shared Services representative creates a Purchase Requisition in D365 on behalf of the business, attaches the supporting documentation and submits it into the approval workflow. **Business Requestors do not create Purchase Requisitions directly in D365.**

Once submitted, the PR is routed through the approval workflow based on the financial approval hierarchy. After all required approvals, D365 automatically generates the Purchase Order (PO). A Reverse-logic PR for a Blanket PO (2.4 Create a Reverse-Logic Purchase Requisition for a Blanket Purchase Order) replaces 2.1 for confirmed variable-invoice vendors, and continues with 2.2 and 2.3.

##### Responsibility
- Super User / Shared Services (D365 Requestor): reviews the request and creates the Purchase Requisition in D365 on behalf of the Business Requestor.

##### Initiation
- A Request for Goods and Services has been reviewed (1. Submit Request for Goods and Services).
- There is **no existing Purchase Agreement (PA)** covering the purchase, and a **Purchase Order must be generated** through the PR approval workflow.

##### Topic Overview

This topic includes these steps:

| Step | Description |
|---|---|
| 2.1 Create Purchase Requisition | On **Purchase requisitions prepared by me**, click **+ New**, complete the **Name**, dates and **Business justification**, then add each line with its procurement category, product, quantity, price, vendor and **Financial dimensions**, and click **Save**.<br>**Output**: A saved Purchase Requisition in **Draft** status. |
| 2.2 Attach Documentation to a Purchase Requisition | Select the first line, open **Attachments**, click **+ New**, choose the document type and upload the supporting document at line level.<br>**Output**: The supporting document attached to the requisition lines. |
| 2.3 Submit Purchase Requisition into Approval Workflow | Click **Workflow** > **Submit**, add a comment and submit; check that the **Status** shows **In review**.<br>**Output**: The PR in the approval workflow; once approved, D365 generates the PO. |
| 2.3.1 (OPTIONAL) Recall a Purchase Requisition Before Approval | Optional. Click **Workflow** > **Recall** on a PR you submitted, to return it to **Draft** so it can be corrected or deleted.<br>**Output**: The PR back in **Draft**, ready to correct and resubmit. |
| 2.4 Create a Reverse-Logic Purchase Requisition for a Blanket Purchase Order | For a confirmed variable-invoice vendor, create the PR with the total commitment in **Quantity**, **1.00** in **Unit price**, **Ea** in **Unit** and **Site** = **RLPO** on every line, then continue with 2.2 and 2.3.<br>**Output**: A saved Reverse-logic PR, ready for its documentation and submission. |

#### 2.1 Create Purchase Requisition

##### Procedure

Complete these steps to create a Purchase Requisition on behalf of the Business Requestor:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A Request for Goods and Services has been reviewed and includes enough procurement detail.<br>• The purchase is to be raised as a Purchase Requisition, not a Purchase Agreement.<br>• The vendor (supplier) account already exists in D365.<br>Responsibility:<br>• Super User / Shared Services (D365 Requestor) |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right): the WiseTech company that buys the goods or services and that the quote or invoice is addressed to. The PR is created in the selected entity.<br>**Important:** Select the correct legal entity before creating any lines. A PR raised in the wrong entity has to be cancelled and recreated in the correct one. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Purchase requisitions prepared by me** page. | From the **Navigation Pane**, *select*:<br>• Procurement and sourcing<br>• Purchase requisitions<br>• Purchase requisitions prepared by me |
| 4. *Click* **+ New**. | Click **+ New** in the action pane. The **Create purchase requisition** panel opens with the next PR number already assigned. |
| 5. *Enter* the **Name**. `[[Q02] G340-02]` | Enter a name made of the **vendor name**, the **purpose code** and the **reference**, separated by hyphens. Use the purpose code that fits:<br>***Option** │ **Meaning***<br>◦ INV: *Invoice*<br>◦ SUB: *Subscription*<br>◦ Q: *Quote*<br>◦ RLPO: *Release Purchase Order*<br>◦ SOW: *Statement of Work*<br>◦ CNTR: *Contract*<br>The reference is the invoice, quote or contract number, the subscription period or the contract dates. |
| 6. *Enter* the **Requested date**. | Enter the date the goods or services are required. It defaults to today's date. |
| 7. *Enter* the **Accounting date**. | Enter the date the transaction should be recorded in the general ledger. It defaults to today's date. |
| 8. *Click* **OK**. | Click **OK** to create the PR. It opens in **Draft** status. |
| 9. *Select* the **Reason**. | In the **Business justification** section, select the **Reason** that best fits the purchase from the drop-down list, for example **CONTRACT**, **LICENSE** or **General Supplies**. The reason does not affect anything downstream, so if none matches, choose the closest. |
| 10. *Enter* the **Details**. | Describe the **nature of the purchase**, who it is for, and the **original requester's name**. This helps the approver understand what the PR is for. |
| 11. *Select* the **View** (optional). | Use the **View** drop-down to select a view that includes the **Item description** field.<br>**Note:** The default view does not include the Item description. Create and save this view the first time you use D365; it is needed only once. |
| 12. *Click* **+ Add line**. | Click **+ Add line** in **Purchase requisition lines**. The **Requester** defaults to you and the **Buying legal entity** to the entity selected in step 1.<br>**Note:** A PR should only include lines relating to one Cost Centre. |
| 13. *Enter* the **line details**. | Complete these fields on the line:<br>***Field** │ **What to do***<br>◦ Buying legal entity: *Leave the default, the entity selected in step 1. If it is wrong, delete the line and add a new one in the correct entity (see the Important box below).*<br>◦ Procurement category: *Open the drop-down, expand the category group and select the most specific category for the goods or services. The ***Item description*** and ***Item GST group*** fill in from the category, so choose it carefully.*<br>◦ Product name: *Enter a clear description of the item or service.*; *It appears as the description on the Purchase Order.*<br>◦ Item description: *Copy the product name.*<br>◦ Quantity: *Enter the number of units.*<br>◦ Unit: *Select the unit of measure, typically ***Ea***.*<br>◦ Unit price: *Enter the price per unit excluding GST/VAT, as shown on the supporting document.*<br>◦ Net amount: *Leave the default: it is calculated automatically.*<br>◦ Vendor account: *Search for and select the supplier. The ***Vendor name*** fills in.*; *If the vendor cannot be found, it is not set up in D365: do not use another vendor; request supplier onboarding (**300 Vendor Onboarding and Maintenance**).*<br>◦ Currency: *Selecting the vendor resets it to the vendor's default. Check that it matches the currency on the supporting document.*<br>**Important:** If the Buying legal entity is changed after a line has been created, D365 may keep the tax settings of the original entity: the line can get an invalid GST/VAT code, pass approval and then fail to generate the Purchase Order. To change it, delete the line, add a new line, select the correct Buying legal entity, and enter the procurement category and the other details again. |
| 14. *Enter* the **Financial dimensions**. | With the line selected, open **Line details** > **Financial dimensions** and complete these dimensions:<br>***Field** │ **What to do***<br>◦ Activity: *Enter the project code. If the spend is not related to a project, enter ***999999*** (Activity not required).*<br>◦ BusinessUnit: *Select the business unit the spend belongs to. For example, for spend related to E2open but billed to WiseTech Global, select E2open.*<br>◦ CostCenter: *Select the cost center of the requesting team, confirmed with the requester. It decides who approves the PR.*<br>◦ MainAccount: *Leave it blank: the procurement category fills it in.*<br>◦ Product, Segment, Trading Partner: *Leave the default.*<br>**Important:** An incorrect Cost Centre sends the PR to the wrong approver, and incorrect Business Unit or Cost Centre coding charges the wrong team's budget. Confirm both with the requester; do not rely on defaults or copy the coding from a previous PR.<br>If you are unsure, check the *D365 Cost Centers, Financial Approvers and approval hierarchy*, ask AVA, or contact P2P Shared Services before submitting. `[G340-10]` |
| 15. *Repeat* steps 12 to 14 for each line. | Each line needs its own category, pricing, vendor and financial dimensions. |
| 16. *Enter* the **Attention information** (optional). | Where the quote, contract, statement of work or terms and conditions reference must appear on the PO sent to the supplier: select the line, open **Line details** > **Address**, and enter the reference in **Attention information**, for example **Quote: Q-12345**. Use at most 250 characters.<br>**Important:** Enter exactly the same value, including spacing, punctuation and capitalization, on every line. Only then is it copied to the **Attention information** on the PO header and printed on the PO sent to the supplier. |
| 17. *Click* **Save**. | Click **Save**. Then review the Buying legal entity, Procurement category, Vendor, Quantity, Price and Financial dimension values on every line before submitting the PR into workflow.<br>**Note:** Click **Summary** > **Totals** to review the PR amounts. |
| *STEP COMPLETE* | • A saved Purchase Requisition in **Draft** status.<br>• Continue to 2.2 Attach Documentation to a Purchase Requisition |

#### 2.2 Attach Documentation to a Purchase Requisition

##### Procedure

Complete these steps to attach documentation to a Purchase Requisition:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• You have created a Purchase Requisition, and it has not yet been submitted into approval workflow.<br>• The supporting documentation has been received. For a Reverse-logic PR it includes the supplier agreement or contract, or the business case evidencing the total commitment value and, if applicable, the buffer.<br>Responsibility:<br>• Super User / Shared Services (D365 Requestor) |
| 1. *Select* the first **line** on the PR. | From the PR screen, select the first line of the PR.<br>**Important:** Attachments are uploaded at line level: line-level attachments flow through to the PO and support the review by Accounts Payable. Attachments at header level may affect invoice processing and payment.<br>**Note:** Where several lines relate to the same vendor, attach the document to the first line for that vendor. For a Reverse-logic PR with a buffer line, attach the supplier agreement to the first line; buffer correspondence may go on the buffer line.<br>11**11** |
| 2. *Click* the **Attachments** icon. | Click the **Attachments** icon in the top-right corner of the screen to open the attachments pane. |
| 3. *Click* **+ New**. | Click **+ New** in the attachments pane.<br>**Note:** Multiple documents can be attached to the same PR. |
| 4. *Select* the **Document type**. | Choose the document type that fits:<br>***Option** │ **Meaning***<br>◦ File: *Upload supporting documents, for example PDF files.*<br>◦ Image: *Upload screenshots or photos.*<br>◦ Note: *Add internal comments or reference information.*<br>◦ URL: *Link to an external site or resource.*<br>◦ ITX Edge: *Do not select this option.* |
| 5. *Click* **Browse**. | In the upload panel, click **Browse** to select the file on your device. |
| 6. *Upload* the **document**. | Select and upload the relevant document. It is added to the requisition line's attachments. |
| 7. *Enter* the **Description**. | Enter a short, meaningful description so the attachment can be identified in the list, for example *Supplier Agreement - Vendor X - FY26*. |
| 8. *Enter* the **Notes**. | Add any supporting context relevant to the attachment, such as supplier references, document version details or approval notes. |
| 9. *Review* the **attachment tabs**. | Review the **Attachment**, **Preview** and **More details** tabs to confirm the file is correct, readable and complete. |
| 10. *Check* the **attachment level**. | Check the heading of the attachments pane:<br>1010**1010**<br>***If…** │ **Then…***<br>◦ It reads *Attachments for Purchase requisition*.: *The document is at header level.*; *Delete the attachment and attach it again from step 1.*<br>◦ It reads *Attachments for Purchase requisition lines*.: *The document is at line level.*; *Continue to the next step.* |
| 11. *Click* **Back**. | Click the back arrow in the top-left corner of the screen to return to the Purchase Requisition. |
| *STEP COMPLETE* | • The supporting documentation attached at line level.<br>• Continue to 2.3 Submit Purchase Requisition into Approval Workflow |

#### 2.3 Submit Purchase Requisition into Approval Workflow

##### Procedure

Complete these steps to submit the Purchase Requisition into the approval workflow:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• All required header and line details are complete; for a Reverse-logic PR, each line's **Quantity** holds the intended dollar value and **Unit price** is 1.00.<br>• Documentation has been attached at line level.<br>• The line total, currency and vendor match the supporting document.<br>Responsibility:<br>• Super User / Shared Services (D365 Requestor) |
| 1. *Click* **Workflow**. | From the PR screen, click **Workflow** in the action pane. |
| 2. *Click* **Submit**. | From the drop-down menu, click **Submit**. A pop-up window opens. |
| 3. *Enter* a **Comment** (optional). | Enter any information that helps the approver, such as supplier details, contract references or urgency. In most cases, copy the **Details** from the PR header.<br>For a Reverse-logic PR, include the supplier name, the agreed commitment period, the expected invoice cadence, and confirmation that the vendor is eligible for reverse logic. |
| 4. *Click* **Submit**. | Click **Submit** at the bottom of the pop-up window. |
| 5. *Check* the **Status**. | Check that the **Status** shows **In review**: the PR is in the approval workflow, routed to the approvers of its Cost Centre by value (see P2P Approval Workflow Rules).<br>**Note:** Once submitted, the PR cannot be edited unless it is recalled (2.3.1 (OPTIONAL) Recall a Purchase Requisition Before Approval) or returned by an approver. |
| 6. *Check* the **approval outcome**. | When the approvers have acted:<br>***If…** │ **Then…***<br>◦ The PR is approved.: *D365 updates the PR status to ***Approved*** and generates the Purchase Order.*; *D365 emails the PO to the vendor, unless every line has ***Site*** = ***RLPO***.*; *Continue to **5. Verify Purchase Order is Confirmed**.*<br>◦ The PR is rejected.: *The PR returns to you with the approver's comments, in ***Work items assigned to me***.*; *Review the comments, update the PR and submit it again from step 1.*<br>**Note:** Approvers receive a reminder if the PR has not been actioned within **48 hours**. If it remains unapproved **5 business days after the reminder**, D365 rejects it automatically. |
| *PROCESS COMPLETE* | Outcomes:<br>• The PR is approved and D365 generates the Purchase Order (4. Generate Purchase Order (from Purchase Requisition)), or it is back with you to update and resubmit. |

##### 2.3.1 (OPTIONAL) Recall a Purchase Requisition Before Approval

##### Procedure

Complete these steps to recall a Purchase Requisition before approval:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• You have found an error in a PR you submitted (for example the wrong Business Unit or Cost Centre, an incorrect commitment value or a wrong vendor), and it has not yet been approved.<br>Responsibility:<br>• Super User / Shared Services (D365 Requestor), before the PR has been actioned. |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Purchase requisitions prepared by me** page. | From the **Navigation Pane**, *select*:<br>• Procurement and sourcing<br>• Purchase requisitions<br>• Purchase requisitions prepared by me |
| 4. *Select* the **PR**. | Select the Purchase Requisition you want to recall. |
| 5. *Click* **Workflow**. | Click **Workflow** in the action pane. |
| 6. *Select* the **workflow action**. | Do what fits the case:<br>***If…** │ **Then…***<br>◦ You want to see the approval history.: *Click ***Workflow history*** to view the submission details, approval actions and timestamps.*<br>◦ You want to correct the PR.: *Click ***Recall***. The PR returns to ***Draft***.*; *Correct it, for example the financial dimensions.*; *Submit it again with **2.3 Submit Purchase Requisition into Approval Workflow**.*<br>◦ You want to delete the PR.: *Click ***Recall***.*; *Delete the PR once it is back in ***Draft***.*<br>**Note:** These actions are only available before approval. To recall a PR that another user submitted, see 3.3 (OPTIONAL) Recall a Purchase Requisition for Another User. |
| *PROCESS COMPLETE* | Outcomes:<br>• The PR is back in **Draft**, ready to correct and resubmit, or deleted. |

#### 2.4 Create a Reverse-Logic Purchase Requisition for a Blanket Purchase Order

> **Note:** Use a Reverse-logic PR only for confirmed variable-invoice vendors (see Reverse-Logic Purchase Requisitions). It replaces 2.1 Create Purchase Requisition; attach the documentation and submit the PR with 2.2 Attach Documentation to a Purchase Requisition and 2.3 Submit Purchase Requisition into Approval Workflow.

##### Procedure

Complete these steps to create a Reverse-logic Purchase Requisition for a Blanket Purchase Order on behalf of the Business Requestor:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A purchase request has been submitted, with the forecast commitment in a summary or business case.<br>• The vendor has been confirmed as eligible for reverse Quantity / Unit price logic.<br>• All intended lines share the same matching configuration, two-way or three-way.<br>• Optional: the department has agreed a buffer to add to the PR.<br>Responsibility:<br>• Super User / Shared Services (D365 Requestor) |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **Purchase requisitions prepared by me** page. | From the **Navigation Pane**, *select*:<br>• Procurement and sourcing<br>• Purchase requisitions<br>• Purchase requisitions prepared by me |
| 4. *Click* **+ New**. | Click **+ New** in the action pane. The system assigns a unique PR number. |
| 5. *Enter* the **Name**. | Enter the name, made of the vendor name, the purpose code and the reference, as in 2.1 Create Purchase Requisition, step 5. |
| 6. *Enter* the **Requested date**. | Enter the date the goods or services are required. |
| 7. *Enter* the **Accounting date**. | Enter the date the transaction should be recorded in the general ledger. |
| 8. *Click* **OK**. | Click **OK** to create the PR and open the line entry screen. |
| 9. *Select* the **Reason**. | In the **Business justification** section, select the **Reason** that explains why the requisition is required. |
| 10. *Enter* the **Details**. | Enter the supporting information, including the **original requester's name**. |
| 11. *Click* **+ Add line**. | Click **+ Add line** to enter the line details.<br>**Note:** A PR should only include lines relating to one Cost Centre. |
| 12. *Enter* the **line details** with reverse logic. | Complete these fields on the line:<br>***Field** │ **What to do***<br>◦ Buying legal entity: *Select the correct Buying legal entity, based on the business request.*<br>◦ Procurement category: *Select the relevant procurement category, and confirm whether it is configured for two-way or three-way matching: all lines on the PR must share the same configuration.*<br>◦ Product name: *Enter a clear description.*; *It appears as the description on the Purchase Order.*<br>◦ Quantity: *Enter the total commitment value, excluding GST/VAT.*; *For example, for a $275,000 commitment, enter 275000.00.*<br>◦ Unit: *Select ***Ea***.*<br>◦ Unit price: *Enter ***1.00***.*<br>◦ Net amount: *Leave the default: it is calculated automatically.*<br>◦ Vendor account: *Select the vendor from the drop-down.*<br>◦ Currency: *Leave the vendor's default, and check that it matches the supporting document.* |
| 13. *Click* **+ Add line** for a buffer (optional). | If the department has agreed a buffer, add a second line for the buffer value with the same reverse-logic pattern:<br>• **Quantity**: the buffer dollar value<br>• **Unit price**: **1.00**<br>• **Unit**: **Ea**<br>**Note:** The buffer line must share the matching configuration of the primary line. |
| 14. *Select* **RLPO** in the **Site** field. `[[Q01] G340-01]` | With the line selected, open **Line details** > **Inventory dimensions**, and in **Site** select **RLPO**. Do this for every line, including the buffer line, and for any line added or copied later.<br>**Important:** Every line must have **Site** = **RLPO**. If any line keeps a different or blank Site, the PO email to the vendor may not be suppressed. |
| 15. *Enter* the **Financial dimensions**. | For each line, open **Line details** > **Financial dimensions** and complete the dimensions as in 2.1 Create Purchase Requisition, step 14. |
| 16. *Click* **Save**. | Click **Save** to record the PR.<br>**Note:** Click **Summary** > **Totals**: the total should equal the agreed commitment value, plus the buffer if added. |
| 17. *Check* the **line values**. | Before continuing, check every line:<br>• **Quantity**: the intended dollar value (the commitment value, or the buffer value for the buffer line)<br>• **Unit price**: **1.00**<br>• **Unit**: **Ea**<br>• **Site**: **RLPO**<br>**Important:** If any of these are incorrect, the resulting Blanket PO will not match against vendor invoices and OCR processing will fail. |
| *STEP COMPLETE* | • A saved Reverse-logic PR in **Draft** status.<br>• Continue to 2.2 Attach Documentation to a Purchase Requisition |

### 3. Review & Action Purchase Requisition

##### Description

The **Review & Action Purchase Requisition** topic covers how designated approvers **action** (approve, reject, request a change or delegate) submitted Purchase Requisitions in D365 F&O, and how P2P Shared Services moves an approval in progress when the approver or the preparer cannot act.

> **Note:** Designated PR Approvers should regularly check their **Home Dashboard** > **Work items assigned to me** to review and action Purchase Requisitions awaiting approval.

##### Purchase Requisition Review Checklist

| PR Review Checklist | Description |
|---|---|
| **Check the PR attachments** | Review the supporting documentation attached at line level, such as quotes and contracts, before taking action. |
| **Validate the Purchase Requisition details** | Confirm the header and line details are accurate and match the business request: Buying legal entity, Procurement category, Vendor, Quantity, Price, Financial dimensions and other line details. |
| **Review the Financial dimensions** | Verify that the **Business Unit**, **Cost Centre** and **Activity** are correct for the purpose of the purchase. |
| **Comment on each action** | Add a **Comment** explaining the reason for each action. Comments appear in the automated emails to the original requestor. Although system-optional, this step is recommended. |

##### Responsibility
- L1, L2 and L3 Approvers: review and action the PRs routed to them by value and Cost Centre (see P2P Approval Workflow Rules).
- P2P Shared Services: reassigns a pending approval or recalls a PR for another user, when asked.

##### Initiation
- A **Purchase Requisition is submitted into the approval workflow** (2.3 Submit Purchase Requisition into Approval Workflow).

##### Topic Overview

This topic includes these steps:

| Step | Description |
|---|---|
| 3.1 Review & Action a Purchase Requisition | Open **Work items assigned to me**, open the PR, review its header, lines, financial dimensions and attachments, then click **Workflow** and select **Approve**, **Reject**, **Request change** or **Delegate**, with a comment.<br>**Output**: The PR approved, rejected or returned; an approved PR moves to the next level or becomes a PO. |
| 3.2 (OPTIONAL) Reassign a Pending Approval | Optional. Open the PR's **Workflow history**, select the pending work item, click **Reassign**, select the new approver and add a comment.<br>**Output**: The pending approval with the new approver. |
| 3.3 (OPTIONAL) Recall a Purchase Requisition for Another User | Optional. Open the PR's **Workflow history**, click **Recall**, enter the reason and confirm, then tell the preparer and requester.<br>**Output**: The workflow cancelled; the preparer corrects and resubmits the PR. |

#### 3.1 Review & Action a Purchase Requisition

##### Procedure

Complete these steps to review and action a Purchase Requisition:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A PR has been submitted into the approval workflow.<br>• You are assigned as an approver for the PR, or are acting under delegated approval.<br>Responsibility:<br>• The relevant Approver (L1, L2 or L3) |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Open* **Work items assigned to me**. | On the **Home Dashboard**, select a work item in **Work items assigned to me** to open the **Work items assigned to me** page.<br>22**22** |
| 3. *Click* the **Work item ID**. | Select the Purchase Requisition's **Work item ID** from the list.<br>33**33** |
| 4. *Review* the **Purchase Requisition**. | Review the PR before taking action:<br>• **Purchase requisition header**: PR name, Preparer, dates and Business justification (Reason and Details)<br>• **Purchase requisition lines**: Procurement category, Product name, Quantity, Unit, Unit price, Net amount, Currency, Vendor account and Vendor name<br>• **Line details**: Financial dimensions |
| 5. *Check* the **attachments**. | Select the first line (or the first line for each vendor), then click the **Attachments** icon.<br>**Note:** The Attachments icon shows how many attachments the selected line has; select each line to see its own.<br>55**55** |
| 6. *Click* **Workflow** and select an **action**. | On the action pane, click **Workflow** and select the action:<br>***Option** │ **Meaning***<br>◦ Approve: *Approve the Purchase Requisition.*<br>◦ Reject: *Reject the Purchase Requisition.*<br>◦ Request change: *Return the PR to the preparer for updates.*<br>◦ Delegate: *Assign the approval task to another approver.*<br>◦ View history: *View the approval workflow history.* |
| 7. *Enter* a **Comment**. | In the dialog box, enter a comment that explains the decision. When rejecting or requesting a change, include the reason, so the preparer can update and resubmit the PR.<br>**Note:** Although this field may be system-optional, a comment is recommended. |
| 8. *Check* the **outcome**. | After you act, the PR continues through the approval workflow:<br>***If…** │ **Then…***<br>◦ You approved it, and the PR amount is within your financial limit.: *D365 generates the PO and releases it for processing.*<br>◦ You approved it, and the PR amount is above your financial limit.: *The PR moves to the next approval level.*<br>◦ You rejected it or requested a change.: *The PR returns to the Super User or Shared Services representative who created it.* |
| *PROCESS COMPLETE* | Outcomes:<br>• The PR is actioned: approved and moved on, or returned to the preparer. |

#### 3.2 (OPTIONAL) Reassign a Pending Approval

> **Important:** Reassign only moves an approval to the right person. If the PR went to the wrong approver because its Business Unit or Cost Centre is wrong, do not reassign: recall the PR (3.3 (OPTIONAL) Recall a Purchase Requisition for Another User), correct the financial dimensions and resubmit it, so it routes through the right approval hierarchy.

##### Procedure

Complete these steps to reassign a pending Purchase Requisition approval:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The PR is **In review** and a pending approval needs to move to another user, for example because the approver is on leave, has left the business or is not the right person.<br>• The requester or cost centre owner has confirmed the new approver, and the new approver holds the approval level for the PR amount (see P2P Approval Workflow Rules).<br>• You have the PR number, the legal entity it was raised in, and the reason for the reassignment.<br>Responsibility:<br>• P2P Shared Services |
| 1. *Check* the **Entity**. | Select the legal entity the PR was raised in (top-right). A PR is only visible in its own entity. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **All purchase requisitions** page. | From the **Navigation Pane**, *select*:<br>• Procurement and sourcing<br>• Purchase requisitions<br>• All purchase requisitions |
| 4. *Open* the **PR**. | Use the **Filter** box to find the PR by its number or name, check that its **Status** is **In review**, and select the PR number to open it. |
| 5. *Click* **Workflow**. | Click **Workflow** in the action pane. The **Purchase requisition review** panel shows the latest workflow action. |
| 6. *Click* **Workflow history**. | Click **Workflow history**. The **Workflow history** page opens for the PR's workflow instance. |
| 7. *Check* the **workflow instance**. | Under **General**, check that the **Status** is **Pending** and whether it has been **Escalated**. **Tracking details** lists each action so far and which user each work item sits with. |
| 8. *Select* the **work item**. | In the **Work items** section, select the row of the approver whose work item needs to move.<br>**Note:** A PR can have several pending work items at once. Reassign moves only the one selected, and does not change any approval limit. |
| 9. *Click* **Reassign**. `[[Q07] G340-07]` | Click **Reassign** above the grid. The **Reassign work item** pane opens.<br>***If…** │ **Then…***<br>◦ **Reassign** is not shown, or is unavailable.: *Raise a D365 support ticket** with the BAU Support team.* |
| 10. *Select* the **User**. | In **User**, start typing the new approver's name or user ID and select them from the lookup. Check that **Name** shows the person you expect. Never select the PR's preparer or requester, or yourself. |
| 11. *Enter* a **Comment**. | Enter why the work item is being reassigned and who confirmed it, for example *Approver on leave until 1/12; reassigned to the delegate confirmed by the requester*. |
| 12. *Click* **Reassign**. | Click **Reassign** to complete the change, or **Cancel** to close the pane without changing anything. |
| 13. *Check* the **reassignment**. | Refresh the **Workflow history** page. Check that **Work items** shows the new approver against the work item and that **Tracking details** shows the reassignment. |
| 14. *Notify* the **new approver**. | Outside D365, let the new approver know the PR is waiting for them, and keep the confirmation of the correct approver with the request. |
| *PROCESS COMPLETE* | Outcomes:<br>• The pending approval sits with the new approver, and the **Workflow history** records who reassigned it, to whom, when and why. |

#### 3.3 (OPTIONAL) Recall a Purchase Requisition for Another User

> **Important:** Recall permanently stops the workflow and cannot be undone. The PR must be submitted again, which starts a new workflow from the first approval step. A preparer recalls their own PR with 2.3.1 (OPTIONAL) Recall a Purchase Requisition Before Approval; use this topic only when the PR was created by another user who cannot recall it, or when its workflow has stopped with an error.

##### Procedure

Complete these steps to recall a Purchase Requisition for another user:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A PR created by another user is **In review**, and it has incorrect details, has routed to the wrong approver, or its workflow has stopped with an error.<br>• The preparer or requester has asked for the recall or agreed to it.<br>Responsibility:<br>• P2P Shared Services |
| 1. *Check* the **Entity**. | Select the legal entity the PR was raised in (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **All purchase requisitions** page. | From the **Navigation Pane**, *select*:<br>• Procurement and sourcing<br>• Purchase requisitions<br>• All purchase requisitions |
| 4. *Open* the **PR**. | Use the **Filter** box to find the PR by its number or name. Check that its **Status** is **In review** and note the **Preparer**, then select the PR number to open it. |
| 5. *Click* **Workflow**. | Click **Workflow** in the action pane. |
| 6. *Click* **Workflow history**. | Click **Workflow history** to open the **Workflow history** page for the PR's workflow instance. |
| 7. *Check* the **workflow status**. | Read the workflow status summary and the **Status** under **General**.<br>***If…** │ **Then…***<br>◦ The status is **Stopped (error)**.: *The workflow failed, for example because no approver was found for an approval step.*; *Fix the cause before the PR is resubmitted, for example the Business Unit or Cost Centre, or ask for the approval hierarchy to be updated; otherwise it fails again.*<br>◦ The status is **Pending**.: *Continue to the next step.* |
| 8. *Click* **Recall**. | Click **Recall** on the action pane. The **Cancel workflow** pane asks *Do you want to permanently stop this workflow?*<br>***If…** │ **Then…***<br>◦ **Recall** is not shown, or is unavailable.: *Raise a D365 support ticket** with the BAU Support team.* |
| 9. *Enter* a **comment**. | In **Enter a comment**, type why the PR is being recalled and who asked for it, for example *Recalled at the request of the preparer to correct the cost centre*. |
| 10. *Click* **OK**. | Click **OK** to recall the PR, or **Cancel** to close the pane without changing anything. |
| 11. *Check* the **Tracking details**. | Scroll down the **Workflow history** page: **Tracking details** ends with a **Workflow Cancellation** entry, *Cancelled by* your name, and the **Work items** section is empty. |
| 12. *Notify* the **preparer and requester**. | Outside D365, tell the preparer and the requester that the PR has been recalled and why, so the preparer can correct it and submit it again (2.3 Submit Purchase Requisition into Approval Workflow). Keep the request for the recall with the record. |
| *PROCESS COMPLETE* | Outcomes:<br>• The workflow is cancelled and its pending work items removed; the preparer corrects the PR and resubmits it, which starts a new workflow. |

### 4. Generate Purchase Order (from Purchase Requisition)

> **Note:** **Automation:** this step is completed automatically by D365; no user action is required.

##### Description

The **Generate Purchase Order** process automatically creates a Purchase Order (PO) in D365 F&O once a Purchase Requisition has received all required approvals. The system converts the approved requisition into a Purchase Order using its details: procurement category, lines, quantities, pricing and vendor information. A Reverse-logic PR produces a Blanket PO that keeps the reverse Quantity / Unit price structure.
- The Purchase Order is generated from the **approved requisition details** only.
- Any later change to the Purchase Order follows 5.1 (OPTIONAL) Request Purchase Order Amendment.
- The vendor receives the PO by system-generated email, unless every line of the requisition has **Site** = **RLPO**.

Once the Purchase Order is generated, the Super User or Shared Services representative verifies it (5. Verify Purchase Order is Confirmed).

##### Responsibility
- D365 System: an automated function triggered by the completion of the PR approval workflow.

##### Initiation
- A Purchase Requisition **reaches final approval** in the approval workflow.

### 5. Verify Purchase Order is Confirmed

##### Description

The **Verify Purchase Order is Confirmed** process is a **control step** in which the PO Owner reviews the system-generated Purchase Order in D365 F&O: vendor information, lines, quantities, pricing, financial dimensions and delivery details, against the approved Purchase Requisition and its supporting documentation.

##### Responsibility
- Super User / Shared Services (PO Owner): owns the PRs they create and the POs generated from them; reviews the generated PO for accuracy and completeness.

##### Initiation
- A **Purchase Order is generated automatically** from an approved Purchase Requisition (4. Generate Purchase Order (from Purchase Requisition)).

##### Topic Overview

This topic includes these steps:

| Step | Description |
|---|---|
| 5.1 (OPTIONAL) Request Purchase Order Amendment | Optional. Open the PO, click **Purchase order** > **Request change**, then **Edit**, update the PO, click **Save**, then **Workflow** > **Submit** with a comment.<br>**Output**: The PO amendment submitted; financial changes go to approval, non-financial changes are approved automatically. |
| 5.2 Review & Action Purchase Order Amendment | Open the PO amendment from **Work items assigned to me**, review it, then click **Workflow** and select the action, with a comment.<br>**Output**: The PO amendment approved, rejected or returned. |

##### Procedure

Complete these steps to verify that a Purchase Order is confirmed:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A Purchase Order has been generated automatically from an approved Purchase Requisition.<br>Responsibility:<br>• Super User / Shared Services (PO Owner) |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **All purchase orders** page. | From the **Navigation Pane**, *select*:<br>• Procurement and sourcing<br>• Purchase orders<br>• All purchase orders |
| 4. *Open* the **Purchase Order**. | Find the PO, using **Filters** or **Search** if required (for example by Vendor account, Status or Purchase order number), and open it. |
| 5. *Review* the **Purchase Order header**. | Review the header details, as applicable:<br>• Vendor account and vendor name<br>• Delivery address and delivery date<br>• Order and requested delivery dates |
| 6. *Review* the **Purchase Order lines**. | Review each line:<br>• Product or service description<br>• Quantity and unit price<br>• Currency<br>• Procurement category<br>• Financial dimensions<br>• Supporting attachments<br>**Note:** Pricing, quantities and financial dimensions must match the approved PR. |
| 7. *Check* the **PO status**. | Check that the status on the right-hand side of the screen shows **Confirmed**. |
| *PROCESS COMPLETE* | Outcomes:<br>• The Purchase Order is verified and **Confirmed**. If something needs to change, continue to 5.1 (OPTIONAL) Request Purchase Order Amendment. |

#### 5.1 (OPTIONAL) Request Purchase Order Amendment

##### Description

The **Request Purchase Order Amendment** process allows authorized users to request changes to an existing **Purchase Order (PO)** in D365 F&O, for example when the invoice value does not match the PO, the PO was issued to the vendor but needs correcting, or quantities, pricing, delivery details or other order information change.

| Amendment Type | Description | Approval |
|---|---|---|
| **Financial amendments** | Changes that affect the value or accounting of the PO: amount, quantities, prices, procurement category or financial dimensions. | Approval through the **PO Amendment Workflow**. |
| **Non-financial amendments** | Changes that do not affect the value of the PO: delivery details, requester information, attachments or notes. | Approved automatically. |
| **Vendor account amendments** | Cancel the Purchase Order and create a new PR-PO. | Not applicable. |
| **New lines** | Cancel the Purchase Order and create a new PR-PO. | Not applicable. |

When a Purchase Order is amended, D365 creates a new version of the PO with a version suffix, for example **-02** or **-03**, to track the amendment history. From the PO, the versions are on **Purchase** > **Journals** > **Purchase order confirmations**.

> **Note:** Changes to **GST / VAT** and to the **FX Rate** can only be made when the vendor invoice is created. See 310 Vendor Invoices. `[[Q06] G340-06]`

##### Responsibility
- Super User / Shared Services (PO Owner): the representative who created the original request; updates the PO and submits the amendment into approval workflow.

##### Initiation
- An existing **Purchase Order** needs to change, for example its quantities, pricing, procurement category, financial dimensions or delivery details.

##### Procedure

Complete these steps to request a Purchase Order amendment:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A Purchase Order has been identified with errors, or needs to change.<br>Responsibility:<br>• Super User / Shared Services (PO Owner) |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **All purchase orders** page. | From the **Navigation Pane**, *select*:<br>• Procurement and sourcing<br>• Purchase orders<br>• All purchase orders |
| 4. *Open* the **Purchase Order**. | Click the **Purchase order** number link of the PO to change.<br>44**44** |
| 5. *Click* the **Purchase order** tab. | The tab shows the actions available for the order. |
| 6. *Click* **Request change**. `[[Q05] G340-05]` | Click **Request change**. The PO returns to **Draft** and **Edit** becomes available.<br>**Note:** Only the original PR requester has access to **Request change** on this page. |
| 7. *Click* **Edit**. | Click **Edit** and update the PO, in line with the approved details:<br>• **Purchase order header**: for example delivery address, order date, requested delivery date and purchaser<br>• **Purchase order lines**: for example Product name, Quantity, Unit price, Delivery date and Procurement category<br>• **Line details**: financial dimensions, inventory dimensions, discounts, charges and tax information<br>**Note:** Depending on the PO status, some fields may be locked. Lines cannot be added, because each PO line must be linked to a PR. |
| 8. *Click* **Save**. | Click **Save** to record the changes. |
| 9. *Click* **Workflow**. | Click **Workflow** to open the workflow options. |
| 10. *Click* **Submit**. | Click **Submit** to open the **Purchase order workflow - Submit** form. |
| 11. *Enter* a **Comment**. | Explain the reason for the change, to help the approvers. |
| 12. *Click* **Submit**. | Click **Submit** to send the amendment to the approvers.<br>***If…** │ **Then…***<br>◦ The amendment is non-financial.: *It is approved automatically; no approval is required.*<br>◦ It is financial, up to USD 100,000.: *L2 approval is required.*<br>◦ It is financial, above USD 100,000.: *L2 + L3 approval is required.* |
| *PROCESS COMPLETE* | Outcomes:<br>• The PO amendment is submitted: approved automatically, or with its approvers (5.2 Review & Action Purchase Order Amendment). |

#### 5.2 Review & Action Purchase Order Amendment

##### Description

The **Review & Action Purchase Order Amendment** process covers how designated approvers review and action a **Purchase Order amendment** submitted into workflow in D365: approve, reject, request a change or delegate. The steps are the same as for a Purchase Requisition (3.1 Review & Action a Purchase Requisition).

> **Note:** Approvers should regularly check their **Home Dashboard** > **Work items assigned to me** for PO amendments awaiting approval.

##### Responsibility
- L2 and L3 Approvers: review and action financial PO amendments, by value (see P2P Approval Workflow Rules).

##### Initiation
- A **Purchase Order amendment** is submitted into approval workflow and needs manual approval (5.1 (OPTIONAL) Request Purchase Order Amendment).

##### Procedure

Complete these steps to review and action a Purchase Order amendment:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A financial PO amendment has been submitted into the approval workflow, and you are assigned as its approver.<br>Responsibility:<br>• The relevant Approver (L2 or L3) |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Open* **Work items assigned to me**. | On the **Home Dashboard**, select a work item in **Work items assigned to me**. |
| 3. *Click* the **Work item ID**. | Select the PO amendment's **Work item ID** from the list. |
| 4. *Review* the **PO amendment**. | Review the changed header, lines and financial dimensions, and the attachments, against the reason given in the comment. |
| 5. *Click* **Workflow** and select an **action**. | Click **Workflow** and select the action:<br>***Option** │ **Meaning***<br>◦ Approve: *Approve the amendment.*<br>◦ Reject: *Reject the amendment.*<br>◦ Request change: *Return the amendment to the PO Owner for updates.*<br>◦ Delegate: *Assign the approval task to another approver.* |
| 6. *Enter* a **Comment**. | Enter a comment that explains the decision. |
| *PROCESS COMPLETE* | Outcomes:<br>• The PO amendment is approved, rejected or returned to the PO Owner. |

### 6. Confirm Completed Services or Goods Receipt

> **Note:** This topic applies only to **three-way matching** POs.

##### Description

This step confirms that the requested **goods or services have been received** and are satisfactory before a goods receipt is recorded in D365, so that invoice processing can proceed and suppliers are only paid for what has been delivered. It is required for **three-way matching** purchase orders, where the purchase order, goods receipt and supplier invoice must align before payment.

At WiseTech, this step may have been called a Goods Receipt (GR). In D365, the action and field name is **Product receipt**: **Goods Receipt = Product Receipt**.

##### Responsibility
- Business Requestor: confirms that the goods or services have been received and meet business requirements.
- Super User / Shared Services (PO Owner): records the product receipt in D365.

##### Initiation
- Goods are delivered, or services completed, by the supplier.
- Shared Services requests confirmation that goods or services have been received.
- An invoice has been received and a goods receipt is required before it can be processed.

##### Topic Overview

This topic includes these steps:

| Step | Description |
|---|---|
| 6.1 Record Goods Receipt (Product Receipt) | Open the PO, click **Receive** > **Product receipt**, enter the receipt identifier, check the quantities, click **OK** and check the PO status.<br>**Output**: The product receipt posted against the PO. |
| 6.2 Record Goods Receipt for a Reverse-Logic Blanket Purchase Order | For a reverse-logic Blanket PO, post a product receipt with the **dollar value** received in **Quantity**, once for each portion of the commitment received.<br>**Output**: A partial product receipt posted against the Blanket PO. |

#### 6.1 Record Goods Receipt (Product Receipt)

##### Procedure

Complete these steps to record a goods receipt (product receipt):

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A confirmed Purchase Order exists in D365 F&O.<br>• Goods or services have been received from the vendor.<br>• Supporting delivery documentation, for example an invoice, delivery note or packing slip, is available.<br>Responsibility:<br>• Super User / Shared Services (PO Owner) |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **All purchase orders** page. | From the **Navigation Pane**, *select*:<br>• Procurement and sourcing<br>• Purchase orders<br>• All purchase orders |
| 4. *Select* the **Purchase Order**. | Find and select the PO for the goods or services received. |
| 5. *Click* the **Receive** tab. | Open the **Receive** tab in the action pane. |
| 6. *Click* **Product receipt**. | In the **Generate** group, click **Product receipt**. The **Posting product receipt** form opens. |
| 7. *Enter* the **Product receipt**. | In the **Overview** section, enter the invoice number, delivery docket or other identifier in **Product receipt**. |
| 8. *Check* the **line quantities**. | D365 assumes the full quantity of every line is received; change the quantities only for a partial receipt:<br>***If…** │ **Then…***<br>◦ Goods are received in full.: *Confirm the ordered quantity matches the delivery documentation or invoice.*<br>◦ Goods are partially received.: *Enter the number of units received in ***Quantity***, less than the ordered quantity.*; *For a line not yet received, enter 0.*<br>**Note:** The quantity must match the goods actually received, to prevent invoice matching errors in Accounts Payable. |
| 9. *Click* **OK**. | Click **OK** to post the product receipt against the PO. |
| 10. *Check* the **PO status**. | Check the status in the top-right corner of the PO page:<br>99**99**<br>***If…** │ **Then…***<br>◦ Goods are received in full.: *The status is ***Received***.*<br>◦ Goods are partially received.: *The status is ***Open order***.* |
| *PROCESS COMPLETE* | Outcomes:<br>• The product receipt is recorded against the Purchase Order. |

#### 6.2 Record Goods Receipt for a Reverse-Logic Blanket Purchase Order

> **Note:** This subtopic applies only to reverse-logic Blanket POs configured for **three-way matching**. For two-way matching, no product receipt is needed: invoice processing goes from OCR validation to D365 posting. If the matching configuration is unclear, check the procurement category or ask the Procurement team.

##### Procedure

Complete these steps to record a goods receipt for a reverse-logic Blanket Purchase Order:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A confirmed reverse-logic Blanket PO exists in D365 F&O, configured for three-way matching.<br>• Goods or services have been received for a portion of the commitment value, and the dollar value of this receipt has been confirmed against the supporting documentation.<br>Responsibility:<br>• Super User / Shared Services (PO Owner) |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **All purchase orders** page. | From the **Navigation Pane**, *select*:<br>• Procurement and sourcing<br>• Purchase orders<br>• All purchase orders |
| 4. *Select* the **Blanket PO**. | Find and select the Blanket PO for the goods or services received.<br>**Note:** For a vendor with several active Blanket POs, take care to select the right one: a receipt against the wrong PO has to be reversed (7. Reverse PO Receipt). |
| 5. *Click* the **Receive** tab. | Open the **Receive** tab in the action pane. |
| 6. *Click* **Product receipt**. | In the **Generate** group, click **Product receipt**. The **Posting product receipt** form opens. |
| 7. *Enter* the **Product receipt**. | In the **Overview** section, enter the invoice number or other supporting reference in **Product receipt**. |
| 8. *Enter* the **Quantity** received. | On each line being received, enter the **dollar value** received in this receipt in **Quantity**, not a unit count:<br>***If…** │ **Then…***<br>◦ A portion of the commitment is received (the usual case).: *Enter its dollar value, for example 5000.00 for a $5,000 portion.*<br>◦ The receipt relates to the buffer line.: *Select the buffer line and enter the buffer portion received; the buffer line is independent of the commitment line.*<br>◦ The PO also has standard lines.: *For a standard line, enter the units received, as in **6.1 Record Goods Receipt (Product Receipt)**, step 8.*<br>**Important:** The value in **Quantity** must match the dollar value being invoiced; a mismatch fails the D365 matching step and needs correcting. |
| 9. *Click* **OK**. | Click **OK** to post the product receipt against the Blanket PO. |
| 10. *Check* the **PO status**. | Check the status in the top-right corner of the PO page:<br>***If…** │ **Then…***<br>◦ The product receipts have consumed the full commitment (and buffer, if any).: *The status is ***Received***: the Blanket PO is fully receipted.*<br>◦ The product receipts have consumed part of the commitment.: *The status is ***Open order***: further receipts and invoices are expected.* |
| *PROCESS COMPLETE* | Outcomes:<br>• The product receipt is recorded against the Blanket PO. Repeat this procedure for each later receipt until the commitment is fully consumed. |

### 7. Reverse PO Receipt

> **Note:** An incorrect product receipt should be corrected as soon as it is found, before Accounts Payable processes the supplier invoice.

##### Description

A PO receipt reversal corrects a product receipt that was recorded incorrectly. It must be completed before Accounts Payable applies the vendor invoice to the receipt. Depending on the error, the receipt is either **amended**, by adjusting the received quantity, or **cancelled**, which reverses the product receipt completely. Reversing an incorrect receipt keeps receipt quantities and invoice matching accurate.

##### Responsibility
- Super User / Shared Services (PO Owner): reviews the incorrect receipt and decides whether to amend or cancel it, before invoice matching.

##### Initiation
- A product receipt has been recorded with an incorrect quantity, against the wrong purchase order, or in error.
- A Business Requestor finds a discrepancy between the goods or services received and the quantity recorded, or Shared Services finds that a correction is needed before invoice processing.

##### Procedure

Complete these steps to reverse a PO receipt:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The PO has been receipted in error, confirmed with the person who completed the transaction.<br>• The vendor invoice has not yet been applied to the PO receipt.<br>Responsibility:<br>• Super User / Shared Services (PO Owner) |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **All purchase orders** page. | From the **Navigation Pane**, *select*:<br>• Procurement and sourcing<br>• Purchase orders<br>• All purchase orders |
| 4. *Select* the **Purchase Order**. | Find the PO, using **Filters** or **Search** if required (for example by Vendor account, Status or Purchase order number), and select its line or open it. |
| 5. *Navigate* to the **Product receipt journal**. | From the action pane, *select*:<br>• Receive<br>• Journals<br>• Product receipt |
| 6. *Select* the **incorrect receipt**. | Select the receipt to correct, identified by its **Product receipt** number and **Date**. |
| 7. *Correct* or *cancel* the **receipt**. | Do what fits the case:<br>***If…** │ **Then…***<br>◦ The receipt quantity needs to change (the product receipt number stays).: *Click ***Correct*** in the action pane.*; *Under ***Lines***, change the quantity received.*; *Click ***OK***.*; *On the ***Lines*** tab, check the received quantity.*<br>◦ The receipt needs to be cancelled completely.: *Click ***Cancel*** in the action pane.*; *Click ***Yes*** to confirm.*; *On the ***Lines*** tab, check the received quantity is 0.* |
| *PROCESS COMPLETE* | Outcomes:<br>• The product receipt is corrected or cancelled before the vendor invoice is applied. |

---

## Part 3: Reports (Purchase Requisitions)

##### Overview

These reports and inquiries give quick access to requisition, purchase order and spend information for the **Procurement (Purchase Requisitions)** process.

##### Purchase Requisition Statistics

| **Navigation** | **Description** |
|---|---|
| • Modules<br>• Procurement and sourcing<br>• Inquiries and reports<br>• Purchase requisition statistics<br>• Purchase requisition statistics | Header, line details and summarized totals for all purchase requisitions that are not in Draft, organized by employee. |

##### Purchase and Spend Analysis

| **Navigation** | **Description** |
|---|---|
| • Modules<br>• Procurement and sourcing<br>• Inquiries and reports<br>• Purchase performance analysis<br>• Purchase and spend analysis | A Power BI report with purchases by vendor, product, period and vendor location, and spend analysis by time and by vendor. |

##### Open Purchase Orders Report

| **Navigation** | **Description** |
|---|---|
| • Modules<br>• Procurement and sourcing<br>• Inquiries and reports<br>• Status<br>• Open purchase orders report | All open purchase orders, with their document statuses, including purchase inquiries, packing slips and purchase orders. |

##### Purchase Order Lines by Delivery Date Report

| **Navigation** | **Description** |
|---|---|
| • Modules<br>• Procurement and sourcing<br>• Inquiries and reports<br>• Status<br>• Purchase order lines by delivery date | Fully matched purchase orders, with the ordered quantities and the quantities still to be delivered. |

##### Purchase Order Lines by Item Report

| **Navigation** | **Description** |
|---|---|
| • Modules<br>• Procurement and sourcing<br>• Enquiries and reports<br>• Status<br>• Purchase order lines by item report | Open purchase order lines, including partly delivered and undelivered lines, by expense type or category and supplier, with aging amounts; it can be filtered by item number. |

##### Back-Order Report

| **Navigation** | **Description** |
|---|---|
| • Modules<br>• Procurement and sourcing<br>• Common<br>• Vendors<br>• All vendors<br>• Procurement tab<br>• Related information<br>• Purchase orders<br>• Backorder purchase lines | Outstanding purchase order lines for a vendor that have not been fulfilled within the expected timeframe. |

---

## Additional Resources
