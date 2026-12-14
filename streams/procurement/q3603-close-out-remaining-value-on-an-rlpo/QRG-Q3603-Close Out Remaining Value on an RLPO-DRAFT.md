# Close Out Remaining Value on an RLPO

QUICK REFERENCE GUIDE · Q3603 · PROCUREMENT

> Markdown preview of [`CLAUDE-Q3603-Close Out Remaining Value on an RLPO QRG v0.1.docx`](CLAUDE-Q3603-Close%20Out%20Remaining%20Value%20on%20an%20RLPO%20QRG%20v0.1.docx). The Word file is the source.

| Sidebar | |
|---|---|
| **Who** | Procurement Operations and P2P Shared Services, who maintain purchase orders, including reverse-logic POs (RLPOs). |
| **When** | An RLPO has value left that will not be invoiced: a contract or lease ends early, a new PO replaces the RLPO, or the forecast was higher than the actual spend. |
| **Where** | Procurement and sourcing › Purchase orders › All purchase orders; then Update line › Deliver remainder |
| **Need help?** | Update line unavailable, or the change blocked? Check the PO's approval status and purchase order status, then contact P2P Shared Services or Raise a D365 support ticket. |
| **Watch out** | Close out only value that will not be invoiced: an invoice that arrives after a line is closed cannot match to the PO. Never use Finalise unless P2P Shared Services asks you to: it cannot be reversed. |
| **Links** | Procedure Guides · Raise a D365 support ticket · 360 Purchase Order Amendments and Maintenance · 361 RLPO (Reverse-Logic POs) |

**Description.** Cancel the **Deliver remainder** on the lines of a **reverse-logic purchase order (RLPO)** that will not be invoiced, so the PO no longer shows open commitment that will not be spent. The lines keep their quantity and price, so the PO total does not change, but nothing more can be received or invoiced against them.

## 01 Open the RLPO and request a change

1. *Confirm* in writing with the requester or budget owner which lines will not be invoiced, and that no invoice for them is expected or waiting.
2. *Check* the **Entity**: the legal entity the RLPO was raised in. A PO is visible only in its own entity.
3. *Click* **Modules** › **Procurement and sourcing** › **Purchase orders** › **All purchase orders**.
4. *Click* the arrow on the **Purchase order** column heading.
5. *Enter* the PO number in the box under **contains**, and *click* **Apply**.

   ![The Purchase order column filter](screenshots/fig1-po-filter.png)
6. *Check* the vendor name and the purchase order status (for example **Open order**), then *click* the PO number to open it.
7. On the **Purchase order** tab of the action pane, *click* **Request change**.

   > **NOTE** Lines cannot be changed while the PO is approved. *Check* that the approval status shows **Draft** before you go on.

## 02 Cancel the remaining quantity

1. On the **Lines** tab, *check* the **Deliver remainder** column: the quantity still open on each line, which can still be received and invoiced.

   > **EXAMPLE** PO 115A-PO-000388 in entity 115A, a monthly office rent RLPO: the December 2026 and January 2027 lines are closed out; the later months stay open.
2. *Select* a line to close out.
3. On the **Purchase order lines** toolbar, *click* **Update line** › **Deliver remainder**.

   ![The Update line menu](screenshots/fig2-update-line-menu.png)

   > **WATCH OUT** Never use **Finalise** to close out remaining value unless P2P Shared Services asks you to: it closes the line permanently and cannot be reversed.
4. In the **Update remaining quantity** pane, *choose* what fits the case.

   ![The Update remaining quantity pane](screenshots/fig3-update-pane.png)
   ![OK, Cancel quantity and Cancel](screenshots/fig4-cancel-quantity.png)

   | If… | Then… |
   |---|---|
   | The whole line closes | *Click* **Cancel quantity**. The remaining quantity is set to zero and the pane closes. |
   | Part of the line closes | *Enter* the quantity still needed in **Deliver remainder**, then *click* **OK**. |
   | You opened the wrong line | *Click* **Cancel**. Nothing changes. |
5. *Repeat* steps 2 to 4 for each other line to close out.
6. *Check* the **Deliver remainder** column: each closed line is empty, and the lines still needed keep their remaining quantity.

   ![Lines 1 and 2 closed out; line 3 still open](screenshots/fig5-lines-after.png)

   | If… | Then… |
   |---|---|
   | A line was cancelled by mistake | *Select* the line, *click* **Update line** › **Deliver remainder**, *enter* the quantity that should still be open, and *click* **OK**. |

   > **NOTE** Closing out does not delete lines or change the PO total. Never use **Remove** on lines that have been received or invoiced.

## 03 Resubmit the PO to workflow

1. On the purchase order action pane, *click* **Workflow** › **Submit**.
2. *Enter* a comment that says why the remaining value is closed out, for example that the lease has ended.
3. *Click* **Submit**. The approval status changes to **In review** and the PO goes through the approval workflow again.
4. *Check* that the approval status returns to **Approved** once the workflow is complete.

## 04 Final check

| Check | Confirm |
|---|---|
| Confirmation | The requester or budget owner confirmed in writing that the value is not needed and no invoice is expected. Keep it as the reason for the close-out. |
| Closed lines | **Deliver remainder** is empty, or shows only the quantity still needed. |
| Other lines | Keep their remaining quantity. |
| PO | No line removed; quantity, price and PO total unchanged. |
| Approval | The approval status is **Approved**. |

> **NEED HELP?** **Update line** unavailable, or the change blocked? Check the PO's approval status and purchase order status, then contact P2P Shared Services or Raise a D365 support ticket.

---

*Q3603 · V0.1 · 3 pages*
