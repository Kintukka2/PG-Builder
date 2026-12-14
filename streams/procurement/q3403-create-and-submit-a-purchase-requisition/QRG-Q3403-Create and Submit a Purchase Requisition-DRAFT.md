# Create and Submit a Purchase Requisition

QUICK REFERENCE GUIDE · Q3403 · PROCUREMENT

> Markdown preview of [`CLAUDE-Q3403-Create and Submit a Purchase Requisition QRG v0.1.docx`](CLAUDE-Q3403-Create%20and%20Submit%20a%20Purchase%20Requisition%20QRG%20v0.1.docx). The Word file is the source.

| Sidebar | |
|---|---|
| **Who** | Anyone who prepares purchase requisitions in D365, and Procurement Operations reviewers. |
| **When** | Goods or services must be bought from a supplier through D365: a quote, contract, SOW or invoice needs a PR and PO. |
| **Where** | Procurement and sourcing › Purchase requisitions › All purchase requisitions (or Purchase requisitions prepared by me) |
| **Need help?** | Not sure which Business Unit or Cost Centre to use? Contact P2P Shared Services before you submit. Something missing in D365? Raise a D365 support ticket. |
| **Watch out** | The Entity and the Cost Centre are hard to fix later. A PR in the wrong entity is cancelled and recreated; a wrong Cost Centre sends it to the wrong approver. |
| **Links** | Procedure Guides · Raise a D365 support ticket · 340 Procurement (Purchase Requisitions) |

**Description.** Create a **purchase requisition (PR)** with its header, lines and **financial dimensions**, attach the supporting document and submit it into the **approval workflow**. Once approved, a **purchase order (PO)** is raised with the supplier.

## 01 Create the requisition

1. *Check* the **Entity**, top right: the WiseTech company that buys and that the quote or invoice is addressed to.
2. *Click* **Modules** › **Procurement and sourcing** › **Purchase requisitions** › **All purchase requisitions** (or **Purchase requisitions prepared by me**).
3. *Click* **+ New**. The **Create purchase requisition** panel opens with the next PR number.
4. *Enter* the **Name**: the supplier and the document reference, with the invoice or contract number if you have one.

   > **EXAMPLE** Dell Quote 3865628474
5. *Click* **OK**. **Requested date** and **Accounting date** default to today; the PR opens in **Draft**.

   ![The Create purchase requisition panel](screenshots/fig1-create-panel.png)
6. In **Business justification**, *select* the **Reason** that best fits. It affects nothing downstream: if none matches, choose the closest.
7. *Enter* the **Details**: what is being bought, who it is for and who requested it.

   > **EXAMPLE** Dell laptop for facilities team member. Requester: (the requester's name)

## 02 Add each line

1. In **Purchase requisition lines**, *click* **+ Add line**. **Requester** and **Buying legal entity** default to you and your entity.
2. *Select* the **Procurement category**: expand the group and choose the most specific category, then **OK**.

   > **NOTE** **Item description** and **Item GST group** fill in from the category, so choose it carefully. Check the D365 Procurement categories taxonomy `[Link to be added: item Q3403-01]`.

   ![Procurement category: expand a group (here IT hardware - Global) and select the most specific category](screenshots/fig2-category-list.png)
3. *Enter* the product and pricing details.

   | Field | What to do |
   |---|---|
   | Product name | A description of the item or service, for example **Dell laptop**. |
   | Quantity | The number of units. |
   | Unit | The unit of measure, for example **Ea**. |
   | Unit price | The price per unit excluding GST, as on the supporting document. **Net amount** calculates. |
4. *Select* the supplier in **Vendor account**. **Vendor name**, **Currency** and **GST group** fill in from the vendor.
5. *Check* that the **Currency** matches the supporting document: selecting the vendor resets it.
6. In **Line details**, *click* the **Financial dimensions** tab.
7. *Enter* the financial dimensions.

   | Field | What to do |
   |---|---|
   | Activity | The project code. Not a project: **999999** (Activity not required). |
   | BusinessUnit | The business unit the spend belongs to. For example, spend related to E2open but billed to WiseTech Global: **E2open**. |
   | CostCenter | The cost center of the requesting team. It decides who approves the PR and which team the spend is reported against. |
   | MainAccount | Leave blank: the procurement category fills it in. |

   > **NOTE** Confirm the Business Unit and Cost Centre with the requester; never rely on defaults or copy a previous PR. D365 routes the PR to the Cost Centre's approvers by value: L1 up to USD 25,000, L2 USD 25,000 to 100,000, L3 over USD 100,000. Check the D365 Cost Centers, Financial Approvers and approval hierarchy `[Link to be added: item Q3403-02]`.
8. *Repeat* steps 1 to 7 for each other item or service on the supporting document.
9. Optional. Where the quote, contract or SOW number must appear on the PO, *enter* it in **Attention information** on each line, as **Q3401 Add a Document Reference to a Purchase Order** shows `[Link to be added: item Q3403-03]`.

## 03 Attach, save and submit

1. *Attach* the quote, contract or invoice with **Attachments**.
2. *Click* **Save**.
3. *Check* that the line total, currency and vendor match the supporting document.

   > **NOTE** Once submitted, the PR cannot be edited unless it is recalled (**Workflow** › **Recall**) or returned by an approver.
4. *Click* **Workflow** › **Submit**.
5. *Click* **Submit**, with a comment if required. The **Status** changes from **Draft** to **In review**.

## 04 If something is wrong

| If… | Then… |
|---|---|
| Vendor not in Vendor account | The supplier is not set up in D365. Do not use another vendor: request supplier onboarding before you continue. |
| GST group looks wrong | Check the **Procurement category** first: it sets the **Item GST group**. |
| PR rejected or returned | An approver rejected or returned it: correct what the workflow comments say, and submit it again. |
| Wrong coding or approver | Wrong Business Unit or Cost Centre, or the PR went to the wrong approver: recall it (**Workflow** › **Recall**), correct the financial dimensions, and submit it again. |

## 05 Final check

| Check | Confirm |
|---|---|
| Name | Includes the supplier and the document reference. |
| Justification | Reason and Details completed, including the requester. |
| Category | The correct procurement category on every line. |
| Amounts | Quantity, unit price and net amount match the supporting document. |
| Vendor | The correct vendor, and the currency confirmed. |
| Dimensions | Complete on every line; Business Unit and Cost Centre confirmed with the requester. |
| Attached | The supporting document is attached and the PR saved. |
| Submitted | The status shows **In review**. A PR left in **Draft** goes no further. |

> **NEED HELP?** Not sure which Business Unit or Cost Centre to use? Contact P2P Shared Services before you submit. Something missing in D365? Raise a D365 support ticket.

---

*Q3403 · V0.1 · 3 pages*
