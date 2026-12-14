# PG-360 Purchase Order Amendments and Maintenance: Markdown preview

Preview of [`CLAUDE-360-Purchase Order Amendments and Maintenance PG v0.1.docx`](CLAUDE-360-Purchase%20Order%20Amendments%20and%20Maintenance%20PG%20v0.1.docx), built from the Word file by [`build/to_md.py`](build/to_md.py). The Word file is the editable source (PG-Rules 2.2); screenshots, the cover, the Contents and Additional Resources are in the Word file only. Markers such as `[[Q01] G360-04]` show where a review comment sits; the items are in the [validation register](360-Purchase-Order-Amendments-and-Maintenance-Validation.md).

---

## Part 1: What do I need to know? (Purchase Order Amendments and Maintenance)

### High-level process

##### Part Description

A **Purchase Order (PO)** is generated from an approved Purchase Requisition, or released from an approved Purchase Agreement. This guide covers what happens when an existing PO has to change: the PO Owner **requests a change**, edits the PO and submits the **PO amendment** into the approval workflow; financial amendments are approved by the L2 or L2 + L3 Approvers, and non-financial amendments are approved automatically.

It also covers two specific amendments, **changing the currency** of a PO and **changing tax invoice matching** on a PO line, and **closing out the remaining value** on a reverse-logic PO that will not be invoiced, so the PO no longer shows open commitment.

Raising the PO in the first place is covered by 340 Procurement (Purchase Requisitions) and 350 Procurement (Purchase Agreements).

##### Initiation
- An existing PO needs to change: the invoice value does not match the PO, the PO was issued to the vendor but needs correcting, or quantities, pricing, delivery details or other order information change.
- A PO was raised in the wrong currency, or with the wrong tax invoice matching on a line.
- A reverse-logic PO has value left on it that will not be invoiced, for example because a contract or lease ends early, the PO is replaced by a new one, or the forecast was higher than the actual spend.

##### Stream

Purchase Order amendments form part of the **Procure-to-Pay (P2P) stream**, in the **Procurement** process area.

| Stream | Process Area | Key Roles |
|---|---|---|
| **P2P** | Procurement (Purchase Orders) | • Super User / Shared Services (PO Owner)<br>• L2 Approver (SLT Approver or Delegate)<br>• L3 Approver (CFO)<br>• Requester or budget owner<br>• Procurement Operations<br>• P2P Shared Services |

##### Process

The high-level process is as follows:

| # | Action | Who | When | Where |
|---|---|---|---|---|
| 1 | Request a Purchase Order Amendment | Super User / Shared Services (PO Owner) | When an existing PO needs to change. | **D365** |
| 2 | Review & Action a Purchase Order Amendment | L2 + L3 Approvers | After a financial PO amendment is submitted into the approval workflow. | **D365** |
| 3 | Close Out Remaining Value on a Reverse-Logic Purchase Order | Procurement Operations | When a reverse-logic PO has value left that will not be invoiced, confirmed by the requester or budget owner. | **D365** |

### Roles and responsibilities

##### Overview

The PO Owner, the Super User or Shared Services representative who raised the original request, requests and submits PO amendments. The L2 and L3 Approvers approve financial amendments. Procurement Operations closes out remaining value on a reverse-logic PO at the request of the requester or budget owner, with P2P Shared Services supporting.

| **Tasks / Business Roles** | **Super User / Shared Services (PO Owner)** | **L2 + L3 Approvers** | **Requester or budget owner** | **Procurement Operations** | **P2P Shared Services** |
|---|---|---|---|---|---|
| 1. Request a Purchase Order Amendment | R | I |  |  |  |
| 1.1 Request a Purchase Order Amendment | R | I |  |  |  |
| 1.2 Change the Currency on a Purchase Order | R | I |  |  |  |
| 1.3 Change Tax Invoice Matching on a Purchase Order Line | R | I |  |  |  |
| 2. Review & Action a Purchase Order Amendment |  | R |  |  |  |
| 3. Close Out Remaining Value on a Reverse-Logic Purchase Order | I |  | I | R | I |

*R = Responsible; I = Informed

### Key concepts

##### Overview

This section explains the **key concepts for changing an existing Purchase Order**: the kinds of amendment, how they are approved, PO versions, and the remaining quantity on a PO line.

##### Amendment Types

| Amendment Type | Description | Approval |
|---|---|---|
| **Financial amendments** | Changes that affect the value or accounting of the PO: amount, quantities, prices, procurement category or financial dimensions. | Approval through the PO amendment workflow (see PO Amendment Approval). |
| **Non-financial amendments** | Changes that do not affect the value of the PO: delivery details, requester information, attachments or notes. | Approved automatically. |
| **Vendor account change** | Cancel the PO and raise a new requisition and PO. | Not applicable. |
| **New lines** | Cancel the PO and raise a new requisition and PO. | Not applicable. |

> **Note:** Changes to **GST / VAT** and to the **FX Rate** can only be made when the vendor invoice is created. See 310 Vendor Invoices.

##### PO Amendment Approval

Financial PO amendments go straight to L2 approval, and to L3 as well above USD 100,000; non-financial amendments are approved automatically. The approvers for each cost center are listed in the D365 Cost Centers, Financial Approvers and approval hierarchy.

| Scenario (USD equivalent) | Required Approvals |
|---|---|
| **Non-financial changes** | **Auto-approved** (no approvals required) |
| **Financial changes, up to USD 100,000** | **L2** |
| **Financial changes, more than USD 100,000** | **L2 + L3** |

##### PO Versions

When a PO is amended, D365 creates a new version of the PO with a version suffix, for example **-02** or **-03**, to track the amendment history. From the PO, the versions are on **Purchase** > **Journals** > **Purchase order confirmations**. `[[Q01] G360-04]`

##### Deliver Remainder

The **Deliver remainder** of a PO line is the quantity still open on it: the value that can still be received and invoiced. On a reverse-logic PO, where **Quantity** holds a dollar value, it is the dollar value still open.

| Action on a line | What it does |
|---|---|
| Update line > Deliver remainder > **Cancel quantity** | Sets the remaining quantity to zero. The line keeps its quantity and price, so the PO total does not change, but nothing more can be received or invoiced against it. |
| Update line > Deliver remainder, with a lower quantity and **OK** | Closes part of the line: the quantity entered stays open. |
| Update line > **Finalise** | Closes the line permanently; it cannot be reversed. Do not use it to close out remaining value unless P2P Shared Services asks you to. |
| **Remove** | Deletes a line. Do not use it on lines that have been received or invoiced. |

##### Tax Invoice Matching

Each PO line has a **Tax invoice matching** setting, on **Line details** > **Setup**.

<mark><mark>Values of Tax invoice matching, and when each is used: to be confirmed.</mark> `[G360-03]`</mark>

---

## Part 2: How do I do it? (Purchase Order Amendments and Maintenance)

### 1. Request a Purchase Order Amendment

##### Description

The **Request a Purchase Order Amendment** topic covers how the PO Owner changes an existing **Purchase Order** in D365 F&O: request a change, which returns the PO to **Draft**, edit it, and submit the amendment into the approval workflow. D365 then creates a new version of the PO. Financial amendments go to approval; non-financial amendments are approved automatically.

Two amendments have extra steps: changing the currency, because D365 recalculates the prices, and changing tax invoice matching on a line.

##### Responsibility
- Super User / Shared Services (PO Owner): the representative who created the original request; updates the PO and submits the amendment into the approval workflow. `[G360-01]`

##### Initiation
- An existing PO needs to change, for example its quantities, pricing, procurement category, financial dimensions, delivery details, currency or tax invoice matching.

##### Topic Overview

This topic includes these steps:

| Step | Description |
|---|---|
| 1.1 Request a Purchase Order Amendment | Open the PO, click **Purchase order** > **Request change**, then **Edit**, update the PO, click **Save**, then **Workflow** > **Submit** with a comment.<br>**Output**: The PO amendment submitted: approved automatically, or with its approvers. |
| 1.2 Change the Currency on a Purchase Order | Optional. Request a change, change the **Currency** on the header **Setup** FastTab, confirm the price recalculation, re-enter each line's **Unit price**, then save and submit.<br>**Output**: The PO in the correct currency, with the supplier's prices, submitted for approval. |
| 1.3 Change Tax Invoice Matching on a Purchase Order Line | Optional. Request a change, select the line, change **Tax invoice matching** on **Line details** > **Setup**, then save and submit.<br>**Output**: The PO line with the corrected tax invoice matching, submitted for approval. |

#### 1.1 Request a Purchase Order Amendment

##### Procedure

Complete these steps to request a Purchase Order amendment:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• A Purchase Order has been identified with errors, or needs to change.<br>Responsibility:<br>• Super User / Shared Services (PO Owner) |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **All purchase orders** page. | From the **Navigation Pane**, *select*:<br>• Procurement and sourcing<br>• Purchase orders<br>• All purchase orders |
| 4. *Open* the **Purchase Order**. | Click the **Purchase order** number link of the PO to change. |
| 5. *Click* the **Purchase order** tab. | The tab shows the actions available for the order. |
| 6. *Click* **Request change**. | Click **Request change**. The PO returns to **Draft** and **Edit** becomes available.<br>**Note:** Only the original requester has access to **Request change** on this page. |
| 7. *Click* **Edit**. `[[Q04] G360-07]` | Click **Edit** and update the PO, in line with the approved details:<br>• **Purchase order header**: for example delivery address, order date, requested delivery date and purchaser<br>• **Purchase order lines**: for example Product name, Quantity, Unit price, Delivery date and Procurement category<br>• **Line details**: financial dimensions, inventory dimensions, discounts, charges and tax information<br>**Note:** Depending on the PO status, some fields may be locked. To change the vendor account, or to add lines, cancel the PO and raise a new requisition and PO. |
| 8. *Click* **Save**. | Click **Save** to record the changes. |
| 9. *Click* **Workflow**. | Click **Workflow** to open the workflow options. |
| 10. *Click* **Submit**. | Click **Submit** to open the **Purchase order workflow - Submit** form. |
| 11. *Enter* a **Comment**. | Explain the reason for the change, to help the approvers. |
| 12. *Click* **Submit**. | Click **Submit** to send the amendment into the approval workflow. D365 creates a new version of the PO.<br>***If…** │ **Then…***<br>◦ The amendment is non-financial.: *It is approved automatically.*<br>◦ It is financial, up to USD 100,000.: *L2 approval is required.*; *Continue to **2. Review & Action a Purchase Order Amendment**.*<br>◦ It is financial, more than USD 100,000.: *L2 + L3 approval is required.*; *Continue to **2. Review & Action a Purchase Order Amendment**.* |
| *PROCESS COMPLETE* | Outcomes:<br>• The PO amendment is submitted: approved automatically, or with its approvers. |

#### 1.2 Change the Currency on a Purchase Order

> **Important:** As soon as the currency is changed, D365 converts the existing line prices into the new currency at the exchange rate, so they no longer match the supplier's figures. Re-enter every line price, and any charges, afterwards.

##### Procedure

Complete these steps to change the currency on a Purchase Order:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The PO was raised in the wrong currency, for example the supplier invoices in USD but the PO was created in AUD.<br>• The supplier quote or invoice shows the correct currency and prices.<br>• No invoice has been posted against the PO; if one has, it may need to be reversed first.<br>Responsibility:<br>• Super User / Shared Services (PO Owner) |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **All purchase orders** page. | From the **Navigation Pane**, *select*:<br>• Procurement and sourcing<br>• Purchase orders<br>• All purchase orders |
| 4. *Open* the **Purchase Order**. | Click the **Purchase order** number link of the PO to change. |
| 5. *Click* **Request change**. | On the **Purchase order** tab of the action pane, click **Request change**. The PO returns to **Draft**. |
| 6. *Click* **Edit**. | Click **Edit** so the PO can be changed. |
| 7. *Select* the correct **Currency**. `[G360-02]` | Open the PO header (**Header** view), and on the **Setup** FastTab select the correct currency in **Currency**. |
| 8. *Click* **OK**. | A message says the prices will be recalculated. Click **OK**: D365 applies the exchange rate and converts the existing prices into the new currency. |
| 9. *Enter* the **Unit price** of each line. | Return to the PO lines and enter each line's **Unit price**, and any charges, as shown on the supplier quote or invoice in the new currency. |
| 10. *Check* the **totals**. | Check that each line total and the PO total match the supplier document. |
| 11. *Click* **Save**. | Click **Save** to record the changes. |
| 12. *Click* **Workflow**. | Click **Workflow** to open the workflow options. |
| 13. *Click* **Submit**. | Click **Submit**, enter a comment explaining the change, and submit the PO for approval.<br>**Note:** The new currency and prices take effect only once the PO amendment is approved (2. Review & Action a Purchase Order Amendment). |
| *PROCESS COMPLETE* | Outcomes:<br>• The PO is in the correct currency, with the supplier's prices, and submitted for approval. |

#### 1.3 Change Tax Invoice Matching on a Purchase Order Line

##### Procedure

Complete these steps to change tax invoice matching on a Purchase Order line:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• The tax invoice matching on an existing PO line is incorrect.<br>Responsibility:<br>• Super User / Shared Services (PO Owner) |
| 1. *Check* the **Entity**. | Confirm you are signed into the correct **Legal Entity** (top-right). |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **All purchase orders** page. | From the **Navigation Pane**, *select*:<br>• Procurement and sourcing<br>• Purchase orders<br>• All purchase orders |
| 4. *Open* the **Purchase Order**. | Click the **Purchase order** number link of the PO to change. |
| 5. *Click* **Request change**. | On the **Purchase order** tab of the action pane, click **Request change**. The PO returns to **Draft**. |
| 6. *Click* **Edit**. | Click **Edit** so the PO can be changed. |
| 7. *Select* the **line**. | Select the line whose tax invoice matching needs to change. |
| 8. *Select* the **Tax invoice matching** value. | Expand **Line details**, open the **Setup** tab, and select the required value in **Tax invoice matching**.<br>For the values and when to use each, see Tax Invoice Matching. |
| 9. *Click* **Save**. | Click **Save** to record the change. |
| 10. *Click* **Workflow**. | Click **Workflow** to open the workflow options. |
| 11. *Click* **Submit**. | Click **Submit**, enter a comment explaining the change, and submit the PO for approval.<br>**Note:** The new setting takes effect only once the PO amendment is approved (2. Review & Action a Purchase Order Amendment). |
| *PROCESS COMPLETE* | Outcomes:<br>• The PO line has the corrected tax invoice matching, submitted for approval. |

### 2. Review & Action a Purchase Order Amendment

##### Description

The **Review & Action a Purchase Order Amendment** process covers how the designated approvers review and action a **PO amendment** submitted into workflow in D365: approve, reject, request a change or delegate. Approvers receive workflow notifications and assigned work items, and open the amendment from their work items.

> **Note:** Approvers should regularly check their **Home Dashboard** > **Work items assigned to me** for PO amendments awaiting approval.

##### Responsibility
- L2 and L3 Approvers: review and action financial PO amendments, by value (see PO Amendment Approval).

##### Initiation
- A financial **PO amendment** is submitted into the approval workflow (1. Request a Purchase Order Amendment).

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

### 3. Close Out Remaining Value on a Reverse-Logic Purchase Order

##### Description

This topic closes out the **remaining value** on a reverse-logic PO (RLPO) that will not be invoiced, by cancelling the **Deliver remainder** on the lines no longer needed, so the PO no longer shows open commitment that will not be spent. The lines keep their quantity and price, so the PO still shows what was ordered, but nothing more can be received or invoiced against them (see Deliver Remainder). `[[Q02] G360-05]`

> **Important:** Only close out value that will not be invoiced. Check with the requester or budget owner that no invoice for those lines is expected or waiting: an invoice that arrives after a line is closed cannot match to the PO.

##### Responsibility
- Requester or budget owner: confirms which lines or months will not be invoiced and asks for the remaining value to be closed out.
- Procurement Operations: checks the request, cancels the remaining quantity on the agreed lines and confirms the change on the PO.
- P2P Shared Services: supports D365 issues and any line that cannot be updated.

##### Initiation
- An RLPO has value left that will not be invoiced: a contract or lease ends early, the RLPO is replaced by a new PO, or the forecast was higher than the actual spend.

##### Procedure

Complete these steps to close out remaining value on a reverse-logic Purchase Order:

| **Action** | **Description** |
|---|---|
| *PROCESS START* | Pre-requisites:<br>• Written confirmation from the requester or budget owner that the remaining value is no longer needed, and a check that no invoices for those lines are pending.<br>• The RLPO number and the lines or months to close out.<br>Responsibility:<br>• Procurement Operations |
| 1. *Check* the **Entity**. | Select the legal entity the RLPO was raised in (top-right). A purchase order is only visible in its own entity. |
| 2. *Click* **Modules**. | From the left-hand **Navigation Pane**, click **Modules**. |
| 3. *Navigate* to the **All purchase orders** page. | From the **Navigation Pane**, *select*:<br>• Procurement and sourcing<br>• Purchase orders<br>• All purchase orders |
| 4. *Filter* the list by **Purchase order**. | Select the arrow on the **Purchase order** column heading, enter the PO number in the box under **contains**, and select **Apply**. |
| 5. *Open* the **RLPO**. | Check the vendor name and the purchase order status (for example **Open order**) in the filtered list, then select the PO number to open it. |
| 6. *Click* **Request change**. `[[Q03] G360-06]` | On the **Purchase order** tab of the action pane, click **Request change**. The PO returns to **Draft** so its lines can be updated; check that the approval status shows **Draft**. |
| 7. *Review* the **lines**. | On the **Lines** tab, the **Deliver remainder** column shows the quantity still open on each line. Decide which lines are no longer needed, for example months that will not be billed. |
| 8. *Select* the **line**. | Select the line to close out. |
| 9. *Click* **Deliver remainder**. | On the **Purchase order lines** toolbar, open **Update line** and select **Deliver remainder**. The **Update remaining quantity** pane opens with the line's current **Deliver remainder**. |
| 10. *Click* **Cancel quantity**. | Do what fits the case:<br>***If…** │ **Then…***<br>◦ The whole remaining quantity is to be closed.: *Click ***Cancel quantity***: the remaining quantity is set to zero and the pane closes.*<br>◦ Only part of the line is to be closed.: *Enter the quantity still needed in ***Deliver remainder***.*; *Click ***OK***.*<br>◦ You opened the wrong line.: *Click ***Cancel*** to close the pane without changing anything.* |
| 11. *Repeat* steps 8 to 10 for each line. | Close out every other line agreed with the requester or budget owner. |
| 12. *Check* the **Deliver remainder** column. | Each closed line now shows an empty Deliver remainder; lines still needed keep their remaining quantity.<br>***If…** │ **Then…***<br>◦ A line was cancelled by mistake.: *Select the line.*; *Open ***Update line*** > ***Deliver remainder***.*; *Enter the quantity that should still be open and click ***OK***.*<br>◦ **Update line** is unavailable, or the change is blocked.: *Check the PO's approval status and purchase order status.*; *Contact P2P Shared Services, or **Raise a D365 support ticket**.* |
| 13. *Click* **Workflow**. | On the purchase order action pane, click **Workflow** and select **Submit**. |
| 14. *Enter* a **Comment**. | Explain why the remaining value is being closed out, for example that the lease has ended. |
| 15. *Click* **Submit**. | Click **Submit**. The approval status changes to **In review** and the PO goes through the approval workflow again. |
| 16. *Check* the **approval status**. | Check that the approval status returns to **Approved** once the workflow is complete. Keep the requester's or budget owner's confirmation with the request, as the reason for the close-out. |
| *PROCESS COMPLETE* | Outcomes:<br>• Each closed line shows an empty Deliver remainder; the PO keeps its original quantity, price and total, and no further value can be received or invoiced against those lines. |

---

## Part 3: Reports (Purchase Order Amendments and Maintenance)

##### Overview

These reports give quick access to open purchase orders and the quantities still to be delivered, which an amendment or a close-out changes.

##### Open Purchase Orders Report

| **Navigation** | **Description** |
|---|---|
| • Modules<br>• Procurement and sourcing<br>• Inquiries and reports<br>• Status<br>• Open purchase orders report | All open purchase orders, with their document statuses, including purchase inquiries, packing slips and purchase orders. |

##### Purchase Order Lines by Delivery Date Report

| **Navigation** | **Description** |
|---|---|
| • Modules<br>• Procurement and sourcing<br>• Inquiries and reports<br>• Status<br>• Purchase order lines by delivery date | Fully matched purchase orders, with the ordered quantities and the quantities still to be delivered. |

---

## Additional Resources
