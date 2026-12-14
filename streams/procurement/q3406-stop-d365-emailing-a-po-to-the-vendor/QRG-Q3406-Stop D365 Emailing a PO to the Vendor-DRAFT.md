# Stop D365 Emailing a PO to the Vendor

QUICK REFERENCE GUIDE · Q3406 · PROCUREMENT

> Markdown preview of [`CLAUDE-Q3406-Stop D365 Emailing a PO to the Vendor QRG v0.1.docx`](CLAUDE-Q3406-Stop%20D365%20Emailing%20a%20PO%20to%20the%20Vendor%20QRG%20v0.1.docx). The Word file is the source.

| Sidebar | |
|---|---|
| **Who** | Anyone who creates or amends purchase requisitions, and Procurement Operations reviewers. |
| **When** | A PO is needed for internal processing but must not be emailed to the vendor automatically: a reverse-logic PO (RLPO) or another approved case. |
| **Where** | Procurement and sourcing › Purchase requisitions › Purchase requisitions prepared by me; then Line details › Inventory dimensions |
| **Need help?** | PO already created or sent? Contact Procurement Operations before you change anything. Something missing in D365? Raise a D365 support ticket. |
| **Watch out** | Every line needs Site = RLPO. The header or the first line is not enough: if any line keeps a different or blank Site, the PO email may still go to the vendor. |
| **Links** | Procedure Guides · Raise a D365 support ticket · 340 Procurement (Purchase Requisitions) · 361 RLPO (Reverse-Logic POs) |

**Description.** Set **Site** to **RLPO** on every **purchase requisition (PR) line** so that D365 does not email the **purchase order (PO)** to the vendor automatically. Use it only where suppressing the email is intended and approved.

## 01 Set RLPO on every line

1. *Check* the **Entity**.
2. *Click* **Modules** › **Procurement and sourcing** › **Purchase requisitions** › **Purchase requisitions prepared by me**, and *open* the draft purchase requisition.
3. *Confirm* that the PO must not be emailed to the vendor automatically.
4. In **Purchase requisition lines**, *select* the first line.
5. In **Line details**, *click* the **Inventory dimensions** tab.
6. In **Site**, *select* **RLPO**.

   ![Line details › Inventory dimensions: Site = RLPO](screenshots/fig1-inventory-dimensions-site.png)
7. *Repeat* steps 4 to 6 for each remaining line.

   > **NOTE** Selecting RLPO on one line does not set the others. A line added later, or copied from another PR, needs it too.

## 02 Check, save and submit

1. *Check* every line: **Site** shows **RLPO**. Check again after you add, copy or change a line.
2. *Click* **Save**.
3. *Submit* the PR and *continue* through the normal approval process.

## 03 Final check

| Check | Confirm |
|---|---|
| Requirement | Suppressing the automatic PO email is confirmed. |
| First line | Site = **RLPO**. |
| Every other line | Site = **RLPO**. |
| Added or copied lines | Rechecked. |
| Saved | The PR is saved after the final line-by-line check. |
| Ready | The PR is ready for normal submission and approval. |

> **NEED HELP?** PO already created or sent? Contact **Procurement Operations** before you change anything. Something missing in D365? Raise a D365 support ticket.

---

*Q3406 · V0.1 · 2 pages*
