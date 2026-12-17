# Run the EU Sales List

QUICK REFERENCE GUIDE · Q5101 · TAX

> Markdown preview of [`CLAUDE-Q5101-Run the EU Sales List QRG v0.1.docx`](CLAUDE-Q5101-Run%20the%20EU%20Sales%20List%20QRG%20v0.1.docx). The Word file is the source.

| Sidebar | |
|---|---|
| **Who** | The Tax team, for a legal entity that reports an EU sales list. Live for the Finland legal entity, 234A. |
| **When** | Each month, after the reporting period ends. |
| **Where** | Tax › Declarations › Foreign trade › EU sales list |
| **Need help?** | A country code blank or a transaction missing? Check the two mappings in section 05. Something else wrong, or a mapping to correct? Raise a D365 support ticket with the BAU Support team. |
| **Watch out** | A transaction is picked up only if its country was mapped when the transaction was created. Adding the mapping later does not bring it into the list. |
| **Links** | Procedure Guides · Raise a D365 support ticket |

**Description.** Produce the **EU sales list** (the recapitulative statement; yhteenvetoilmoitus in Finland) for a month: **transfer** the sales transactions into the EU sales list, then generate the **Excel file** the Tax team uses. It lists sales of goods and services to customers in other EU countries, by the customer's country and VAT number. Which transactions appear, and the country code they show, depend on **two mappings** set up when the legal entity went live.

## 01 Open the EU sales list

1. *Check* the **Entity** (top-right): the legal entity that reports the list, for example **234A** for Finland.
2. *Click* **Modules** › **Tax** › **Declarations** › **Foreign trade** › **EU sales list**.

## 02 Transfer the transactions

1. *Click* **Transfer**. The **Transfer transactions for EU sales list** pane opens.
2. Under **REPORTING TYPE (SALES)**, *set* **Item** to **Yes** (sales of goods).
3. *Set* **Service** to **Yes** (sales of services).

   > **NOTE** Leave **Investment** and **Not assigned** at **No**, and leave the **Date** fields blank: all transactions of the selected types are transferred, and the reporting dates in section 03 choose the month.
4. *Click* **Transfer**. The lines appear on the **EU sales list** page.

   ![The Transfer transactions for EU sales list pane with Item and Service set to Yes](screenshots/fig2-transfer-dialog.png)

## 03 Generate the EU sales list file

1. *Click* **Reporting**. The **EU sales list reporting** pane opens.
2. *Enter* the parameters for the month.

   | Field | What to do |
   |---|---|
   | **Reporting period** | *Select* **Monthly**. |
   | **From date** | *Enter* the first day of the month, for example **11/1/2026** for November. |
   | **To date** | Leave it: D365 fills in the last day of the month. |
   | **Generate file** | *Set* to **Yes**. |
   | **File name** | *Enter* a name that includes the month. <mark>[File naming convention to be confirmed by the Tax team: item Q5101-01]</mark> |
   | **Generate report** | *Set* to **Yes**. |
   | **Report file name** | *Enter* the same name as the file. |

   > **EXAMPLE** November 2026: **Monthly**, From date **11/1/2026** (To date 11/30/2026), File name and Report file name **November-file**.

   ![The EU sales list reporting pane set for November 2026](screenshots/fig3-reporting-dialog.png)
3. *Leave* **Records to include** and **Run in the background** as they are.

   > **NOTE** For a large volume of transactions, set **Batch processing** to **Yes** under **Run in the background** so the report runs as a batch job, with a **Task description** you can find it by. Finland's volume is low, so it runs straight away.
4. *Click* **OK**. D365 generates the list and the browser downloads two files: **.txt** and **.xlsx**.

   | If… | Then… |
   |---|---|
   | **D365 says The window could not be opened** | *Click* the pop-up blocked icon in the browser's address bar, *select* **Always allow pop-ups and redirects** from the D365 address, and *click* **Done**. *Click* **OK** on the message, then **Reporting** › **OK** again: the pane keeps your values. |
   | **The files download** | Continue to the next step. |

   ![The browser prompt Pop-ups blocked, with Always allow pop-ups and redirects selected](screenshots/fig4-popup-prompt.png)
5. In the browser's downloads, *click* **Open file** under the **.xlsx** file.

   ![The browser downloads panel with November-file.txt and November-file.xlsx](screenshots/fig5-downloads.png)

   > **NOTE** Excel opens the file in **Protected View**. You can read and check it without enabling editing.

## 04 Check the EU sales list

The Excel file is the EU sales list for the month. Column C, **Country/region code**, shows the VAT country code of each customer's country.

![The EU sales list in Excel, customer details blurred](screenshots/fig6-excel-output.png)

| Check | Confirm |
|---|---|
| **Period** | The **From date** and **To date** are the month you report. Excel shows them as D/M/YYYY. |
| **Transactions** | Every transaction you expect is listed. If one is missing, check its country's classification (section 05, step 3 onwards). |
| **Country/region code** | Every line has a code. If one is blank or wrong, check the country's VAT code (section 05, steps 1 and 2). |
| **Warnings** | A yellow D365 message such as **Country/Region NOR is not established as an EU member state** means a line for a country outside the EU, with no code in column C. <mark>[What to do with that line to be confirmed: item Q5101-02]</mark> |

When the list is complete and correct, the Tax team uses the file as required.

## 05 Fix a blank code or a missing transaction

Two mappings, under **Tax** › **Setup**, drive the list. They were set up when the legal entity went live: the Tax team checks them and maintains them, or asks the BAU Support team for help.

1. Code blank or wrong: *click* **Modules** › **Tax** › **Setup** › **Sales tax** › **Country/region parameters**.
2. *Find* the customer's **Country/region** and *check* its **Sales tax** code: this is the code column C shows, for example **AUT** › **AT**, **DEU** › **DE**.

   ![Country/region parameters: Country/region mapped to a Sales tax code](screenshots/fig7-country-region-parameters.png)
3. Transaction missing: *click* **Modules** › **Tax** › **Setup** › **Foreign trade** › **Foreign trade parameters**.
4. *Click* the **Country/region properties** tab.
5. *Find* the customer's **Party country/region** and *check* that its **Country/region type** is **EU**. The legal entity's own country is **Domestic** (**FIN** for Finland), so domestic sales are left out.

   ![Foreign trade parameters, Country/region properties](screenshots/fig8-country-region-properties.png)
6. If a mapping is missing or wrong, *correct* it, or *ask* the BAU Support team: Raise a D365 support ticket.

   > **WATCH OUT** A corrected mapping applies only to transactions created after it. A transaction created before its country was mapped is not picked up by a later EU sales list.

> **NEED HELP?** Something missing in D365, or a mapping you cannot correct? Raise a D365 support ticket with the BAU Support team.
