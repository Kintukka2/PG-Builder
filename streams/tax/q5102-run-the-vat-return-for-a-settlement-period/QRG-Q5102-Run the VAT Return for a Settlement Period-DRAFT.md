# Run the VAT Return for a Settlement Period

QUICK REFERENCE GUIDE · Q5102 · TAX

> Markdown preview of [`CLAUDE-Q5102-Run the VAT Return for a Settlement Period QRG v0.1.docx`](CLAUDE-Q5102-Run%20the%20VAT%20Return%20for%20a%20Settlement%20Period%20QRG%20v0.1.docx). The Word file is the source. Built while the card is Blocked (item Q5102-01).

| Sidebar | |
|---|---|
| **Who** | The Tax team, for the Finland legal entity, 234A. |
| **When** | Each month, after the settlement period ends, to prepare the VAT return. |
| **Where** | Tax › Declarations › Sales tax › Report sales tax for settlement period |
| **Need help?** | The run fails or a label is missing? Raise a D365 support ticket with the BAU Support team. |
| **Watch out** | The report is a pilot. Until the VAT logic is fixed, its sales figures use calculated VAT, not the actual VAT from Ntrax: do not use them for the return. |
| **Links** | Procedure Guides · Raise a D365 support ticket |

**Description.** Run the **VAT return** for a monthly **settlement period**, with **reverse charges** included, and open it in Excel. The return lists the tax on sales and purchases by **GST code** (301 to 320), for the Tax team to check and split purchases into goods and services before reporting to the tax authority. <mark>[Pilot report, not yet in use: item Q5102-01]</mark>

## 01 Open the report

1. *Check* the **Entity** (top-right): **234A** for Finland.
2. *Click* **Modules** › **Tax** › **Declarations** › **Sales tax** › **Report sales tax for settlement period**. <mark>[Labels to confirm: Sales tax in UAT, GST in SIT: item Q5102-02]</mark>

## 02 Choose the settlement period

1. In **Sales tax settlement incl. corrections**, *select* **MONTHLY** in **Settlement period**.
2. *Enter* the first day of the month in **From date**.

   > **EXAMPLE** November 2026: **From date** **11/1/2026**.

   ![Sales tax settlement incl. corrections: Settlement period MONTHLY, From date 11/1/2026](screenshots/fig1-settlement-period-dialog.png)
3. *Click* **OK**. The **Electronic report parameters** pane opens.

## 03 Run the report

1. *Set* **Include reverse** to **Yes**.

   > **NOTE** Leave the other fields as they are: **Bank account**, **Contact person** and **Signatory person** blank, **VAT relief - sales amount** and **VAT relief - tax amount** at **0.00**, and **Records to include** and **Run in the background** unchanged.

   ![Electronic report parameters with Include reverse set to Yes](screenshots/fig2-electronic-report-parameters.png)
2. *Click* **OK**. The browser downloads the return, for example **VAT Declaration Excel (FI).xlsx**.

   | If… | Then… |
   |---|---|
   | **Nothing downloads** | *Click* the bell icon (top-right) to open the **Action center**, and *click* **Message details**. |
   | **It shows An error occurred during the 'Format mapping' run** | The report did not run. Raise a D365 support ticket with the message details. |
   | **The file downloads** | Continue to section 04. |

   ![Message details: An error occurred during the Format mapping run](screenshots/fig3-message-details.png)

## 04 Open and check the return

1. In the browser's downloads, *open* the **.xlsx** file.

   ![The browser downloads panel with VAT Declaration Excel (FI).xlsx](screenshots/fig4-downloads.png)

   > **NOTE** Excel opens the file in **Protected View** on the **VAT return** sheet. You can read and check it without enabling editing.
2. *Check* the return.

   ![The VAT return in Excel, amounts blurred](screenshots/fig5-vat-return.png)

   | Check | Confirm |
   |---|---|
   | **Period** | **Tax period** is **MONTHLY**, and **Date from** and **Date to** are the month you report. |
   | **Lines** | GST codes **301** to **320** are listed, with an **Amount (Euro)** for each. **308** is the tax payable, or the negative tax that qualifies for a refund. |
   | **Goods and services** | The report cannot tell goods from services. Purchases, such as lines **304** to **306**, are split into goods and services by hand before reporting. <mark>[How, and whether it belongs here: item Q5102-03]</mark> |

> **WATCH OUT** Pilot report: until the VAT logic is fixed, the sales lines use calculated VAT, not the actual VAT from Ntrax. Do not use the figures for the return.

> **NEED HELP?** The run fails, or a label is not what this guide shows? Raise a D365 support ticket with the BAU Support team.
