# Add a Document Reference to a Purchase Order

QUICK REFERENCE GUIDE · Q3401 · PROCUREMENT

> Markdown preview of [`CLAUDE-Q3401-Add a Document Reference to a Purchase Order QRG v0.1.docx`](CLAUDE-Q3401-Add%20a%20Document%20Reference%20to%20a%20Purchase%20Order%20QRG%20v0.1.docx). The Word file is the source.

| Sidebar | |
|---|---|
| **Who** | Anyone who creates or changes requisition lines, and Procurement Operations reviewers. |
| **When** | The supplier-facing PO must show a quote, contract, SOW or T&Cs reference. |
| **Where** | Procurement and sourcing › Purchase requisitions › Purchase requisitions prepared by me; then Line details › Address |
| **Need help?** | PO already created and the reference is missing or wrong? Contact Procurement Operations: they decide whether to amend and reissue it. Something missing in D365? Raise a D365 support ticket. |
| **Watch out** | Every line needs exactly the same reference: same wording, spacing, punctuation and capitalization. If one line differs, nothing copies to the PO header. |
| **Links** | Procedure Guides · Raise a D365 support ticket · 340 Procurement (Purchase Requisitions) |

**Description.** Record a **quote**, **contract**, **statement of work (SOW)** or **terms and conditions (T&Cs)** reference on each purchase requisition line. When every line holds the same value, D365 copies it to the purchase order (PO) header and prints it on the PO PDF the supplier receives.

## 01 Enter the reference on every line

1. *Check* the **Entity**.
2. *Click* **Modules** › **Procurement and sourcing** › **Purchase requisitions** › **Purchase requisitions prepared by me**, and *open* the purchase requisition.
3. In **Purchase requisition lines**, *select* the first line that needs the reference.
4. In **Line details**, *click* the **Address** tab.
5. *Enter* the reference in **Attention information**, 250 characters at most.
   > **EXAMPLE** Quote: Q-12345 | Contract: CON-6789 | SOW: SOW-2026-04
   >
   > **NOTE** References or short notes only, never full clauses, T&Cs or instructions.

   ![Line details: the Address tab and the Attention information field](screenshots/fig1-pr-line-address.png)
6. *Repeat* steps 3 to 5 for each remaining line, entering **exactly the same value**.
   > **NOTE** Lines that need different references cannot share one PO header value with this method.
7. *Check* every line: the reference is there, correct, 250 characters or fewer, and the same on each line.
8. *Submit* the requisition, or *continue* processing it as usual.

---

*Page 2: QUICK REFERENCE GUIDE · Q3401 · Add a Document Reference to a Purchase Order*

## 02 Where the reference ends up

When every line holds the same value, the **Attention information** copies to the PO header, then prints on the PO PDF.

![PO header: Header tab › Address › Attention information](screenshots/fig2-po-header-address.png)

![PO PDF: the reference the supplier sees](screenshots/fig3-po-pdf-attention.png)

## 03 Final check

| Check | Confirm |
|---|---|
| **Reference** | The correct quote, contract, SOW or T&Cs reference is entered. |
| **Length** | 250 characters or fewer. |
| **Every line** | Every requisition line holds the reference. |
| **Identical** | The value is identical on every line. |
| **PO header** | Shows the **Attention** reference you entered. |
| **PO PDF** | Shows the **Attention** reference you entered. |

> **NEED HELP?** PO already created and the reference is missing or wrong? Contact **Procurement Operations**: they decide whether to amend and reissue it. Something missing in D365? Raise a D365 support ticket.

*Footer: For internal use only · © 2026 WiseTech Global · Q3401 · V0.1 · page / pages*
