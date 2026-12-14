# Amend Invoice Matching on a PO

QUICK REFERENCE GUIDE · Q3601 · PROCUREMENT

> Markdown preview of [`CLAUDE-Q3601-Amend Invoice Matching on a PO QRG v0.1.docx`](CLAUDE-Q3601-Amend%20Invoice%20Matching%20on%20a%20PO%20QRG%20v0.1.docx). The Word file is the source. Notes to the author are shown as `[…: item …]`.

| Sidebar | |
|---|---|
| **Who** | Shared Services team members who maintain purchase orders in D365. |
| **When** | The tax invoice matching setting on an existing PO line is incorrect and needs to be amended. |
| **Where** | Procurement and sourcing › Purchase orders › All purchase orders; then Line details › Setup |
| **Need help?** | Something missing in D365, or the change is blocked? Raise a D365 support ticket. |
| **Links** | Procedure Guides · Raise a D365 support ticket · 360 Purchase Order Amendments and Maintenance |

**Description.** Correct the **Tax invoice matching** setting on a line of an existing purchase order (PO). You **request a change**, which returns the PO to **Draft**, amend the setting on the line, and **resubmit** the PO for approval. The new setting takes effect only once the PO change is approved through workflow.

## 01 Open the PO and request a change

1. *Check* the **Entity**.
2. *Click* **Modules** › **Procurement and sourcing** › **Purchase orders** › **All purchase orders**, and *open* the PO you need to amend.

   > **NOTE** Before requesting a change: `[The SOP’s check is incomplete: item Q3601-02]`
3. On the **Purchase order** tab of the action pane, *click* **Request change**. The PO status changes to **Draft**.
4. *Click* **Edit**.

## 02 Amend the line

1. *Select* the line whose invoice matching you want to change.
2. *Expand* **Line details**.
3. *Click* the **Setup** tab.
4. In **Tax invoice matching**, *select* the required value. `[Values and when to use each: item Q3601-01]`
5. *Click* **Save**.

## 03 Resubmit the PO for approval

1. *Click* **Workflow** › **Submit**.
2. *Enter* a **Comment** that explains the change.
3. *Click* **Submit**.

   > **NOTE** The amended invoice matching takes effect only once the PO change is approved through workflow.

## 04 Final check

| Check | Confirm |
|---|---|
| Line | The right PO line shows the required **Tax invoice matching** value. |
| Workflow | The PO is resubmitted, and the change is approved through workflow. |

> **NEED HELP?** Something missing in D365, or the change is blocked? Raise a D365 support ticket.

---

*Q3601 · V0.1 · 2 pages*
