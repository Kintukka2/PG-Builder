# Amend the Currency on a PO

QUICK REFERENCE GUIDE · Q3602 · PROCUREMENT

> Markdown preview of [`CLAUDE-Q3602-Amend the Currency on a PO QRG v0.1.docx`](CLAUDE-Q3602-Amend%20the%20Currency%20on%20a%20PO%20QRG%20v0.1.docx). The Word file is the source.

| Sidebar | |
|---|---|
| **Who** | Shared Services team members who maintain purchase orders in D365. |
| **When** | An existing PO was raised in the wrong currency, for example the supplier invoices in USD but the PO was created in AUD. |
| **Where** | Procurement and sourcing › Purchase orders › All purchase orders; then Header › Setup › Currency |
| **Need help?** | Something missing in D365, or the change is blocked? Raise a D365 support ticket. |
| **Watch out** | When you click OK on the recalculation message, D365 converts every existing price at the exchange rate. Re-enter the Unit price and any charges on every line from the supplier document, not just the line you were focused on. |
| **Links** | Procedure Guides · Raise a D365 support ticket · 360 Purchase Order Amendments and Maintenance |

**Description.** Correct the **currency** on an existing purchase order (PO) raised in the wrong currency. You **request a change**, change the currency on the PO header, **re-enter the prices** that D365 converts at the exchange rate, and **resubmit** the PO for approval. Have the supplier quote or invoice that shows the correct currency and prices to hand.

## 01 Open the PO and request a change

1. *Check* the **Entity**.
2. *Click* **Modules** › **Procurement and sourcing** › **Purchase orders** › **All purchase orders**, and *open* the PO you need to amend.
3. *Confirm* that no invoice has been posted against the PO.

   > **NOTE** If an invoice has been posted, it may need to be reversed first.
4. On the **Purchase order** tab of the action pane, *click* **Request change**. The PO status changes to **Draft**.
5. *Click* **Edit**.

## 02 Change the currency

1. *Open* the PO header (**Header** view).
2. *Open* the **Setup** FastTab.
3. In **Currency**, *select* the correct currency.
4. On the message that prices will be recalculated, *click* **OK**.

   > **WATCH OUT** D365 now converts the existing prices into the new currency at the exchange rate. The line prices no longer match the supplier’s figures until you correct them in section 03.

## 03 Correct the prices

1. *Return* to the PO lines.
2. On each line, *enter* the **Unit price** exactly as shown on the supplier quote or invoice, in the new currency.

   > **NOTE** Correct every line, not just the line you were focused on: the conversion applies to all of them.
3. *Correct* any charges the same way.
4. *Check* that each line total and the PO total match the supplier document.
5. *Click* **Save**.

## 04 Resubmit the PO for approval

1. *Click* **Workflow** › **Submit**.
2. *Enter* a **Comment** that explains the change.
3. *Click* **Submit**.

   > **NOTE** The new currency and prices take effect only once the PO change is approved through workflow.

## 05 Final check

| Check | Confirm |
|---|---|
| Currency | The PO header shows the correct **Currency**. |
| Prices | Every line’s **Unit price** and any charges match the supplier document. |
| Totals | Each line total and the PO total match the supplier document. |
| Workflow | The PO is resubmitted, and the change is approved through workflow. |

> **NEED HELP?** Something missing in D365, or the change is blocked? Raise a D365 support ticket.

---

*Q3602 · V0.1 · 2 pages*
