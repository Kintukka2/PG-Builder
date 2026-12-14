# Improve Settlement Rules to Automate Receipts

QUICK REFERENCE GUIDE · Q2202 · O2C

> Markdown preview of [`CLAUDE-Q2202-Improve Settlement Rules to Automate Receipts QRG v0.1.docx`](CLAUDE-Q2202-Improve%20Settlement%20Rules%20to%20Automate%20Receipts%20QRG%20v0.1.docx). The Word file is the source; this preview is converted from it, so its tables are flattened.

| Sidebar | |
|---|---|
| **Who** | Receipting Officer |
| **When** | The customer or invoice is not recognized from the bank narrative, or payments are not matched or are applied wrongly, and the same pattern recurs. |
| **Where** | Treasury Automation Suite › Setup (rules); Treasury Automation Suite › Common › Customer eBanking details |
| **Need help?** | Something missing in D365? Raise a D365 support ticket. |
| **Watch out** | Change a parse or settlement rule only for a pattern that recurs across transactions, never for a one-off payment. |
| **Links** | Procedure Guides · Raise a D365 support ticket · 220 Customer Payments |

Quick Reference Guide · Q2202 · O2C

Improve Settlement Rules to Automate Receipts

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="odd">
<td><p><strong>Description</strong></p>
<p>D365 matches most receipts automatically when it can read the bank narrative. When it cannot, find out why, then fix the cause so the next payment matches on its own: an <strong>alternate customer name</strong> for the customer, a <strong>parse rule</strong> for the narrative, or a <strong>settlement rule</strong> for how payments are applied.</p></td>
</tr>
</tbody>
</table>

01 Find out why the receipt did not match

<table>
<colgroup>
<col style="width: 7%" />
<col style="width: 92%" />
</colgroup>
<tbody>
<tr class="odd">
<td>1</td>
<td>In <strong>Process customer settlements</strong>, <em>copy</em> the full narrative from the <strong>Notes</strong> field.</td>
</tr>
<tr class="even">
<td>2</td>
<td><p><em>Right-click</em> the D365 browser tab and <em>select</em> <strong>Duplicate</strong>.</p>
<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="odd">
<td><strong>Note</strong> The second tab keeps <strong>Process customer settlements</strong> open while you check the rules.</td>
</tr>
</tbody>
</table></td>
</tr>
<tr class="odd">
<td>3</td>
<td><em>Click</em> <strong>Modules</strong> › <strong>Treasury Automation Suite</strong> › <strong>Setup</strong> › <strong>Remittance text analysis rules</strong>.</td>
</tr>
<tr class="even">
<td>4</td>
<td><em>Select</em> <strong>Customer</strong> as the analysis type, <em>paste</em> the narrative into the <strong>Test</strong> field and <em>click</em> <strong>Analyze</strong>.</td>
</tr>
<tr class="odd">
<td>5</td>
<td><em>Open</em> <strong>Message details</strong> and <em>review</em> <strong>Substring matching</strong> for customer names, trading names or references that match a customer.</td>
</tr>
<tr class="even">
<td>6</td>
<td><p><em>Choose</em> the next step.</p>
<table>
<colgroup>
<col style="width: 28%" />
<col style="width: 71%" />
</colgroup>
<thead>
<tr class="header">
<th>If…</th>
<th>Then…</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><strong>A customer name or reference is identified</strong></td>
<td>Continue to 02 Find the customer by alternate name.</td>
</tr>
<tr class="even">
<td><strong>No customer name or reference is identified</strong></td>
<td>Continue to 03 Create or update an alternate name.</td>
</tr>
<tr class="odd">
<td><strong>No usable customer information</strong></td>
<td>Settle it as a Red transaction (220, 2.1.3).</td>
</tr>
</tbody>
</table></td>
</tr>
</tbody>
</table>

02 Find the customer by alternate name

|     |                                                                                                                             |
|-----|-----------------------------------------------------------------------------------------------------------------------------|
| 1   | *Click* **Modules** › **Treasury Automation Suite** › **Common** › **Customer eBanking details**.                           |
| 2   | *Paste* the customer name in the **Search** field, with the search option set to **Invoice account**.                       |
| 3   | *Note* the **Customer account** of the matching record, then *apply* it to the payment in **Process customer settlements**. |

03 Create or update an alternate name

<table>
<colgroup>
<col style="width: 4%" />
<col style="width: 95%" />
</colgroup>
<tbody>
<tr class="odd">
<td>1</td>
<td><p>In <strong>Customer eBanking details</strong>, <em>paste</em> the narrative value in the <strong>Search</strong> field, with the search option set to <strong>Alternate customer name</strong>.</p>
<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="odd">
<td><strong>Note</strong> An alternate name already exists? Return to <strong>Process customer settlements</strong> and continue there.</td>
</tr>
</tbody>
</table></td>
</tr>
<tr class="even">
<td>2</td>
<td><p><em>Click</em> <strong>+New</strong> and <em>enter</em> the fields.</p>
<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<thead>
<tr class="header">
<th>Field</th>
<th>What to do</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><strong>Company / Legal entity</strong></td>
<td>The relevant entity, for example 115A.</td>
</tr>
<tr class="even">
<td><strong>Customer account</strong></td>
<td>The correct customer account.</td>
</tr>
<tr class="odd">
<td><strong>Alternate customer name</strong></td>
<td>The wording exactly as it appears in the narrative or the analysis.</td>
</tr>
<tr class="even">
<td><strong>Direct debit options</strong></td>
<td>Leave unticked unless direct debit is required.</td>
</tr>
</tbody>
</table></td>
</tr>
<tr class="odd">
<td>3</td>
<td><em>Click</em> <strong>Save</strong>, then <em>return</em> to <strong>Process customer settlements</strong>.</td>
</tr>
</tbody>
</table>

04 Fix a recurring pattern

| If the same issue recurs…                                        | Then…                                                                                                       |
|------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| **The customer or invoice is not recognized from the narrative** | Change the parse rule: **Modules** › **Treasury Automation Suite** › **Setup** › **Parse rules**.           |
| **Payments go On Account, or to the wrong invoice**              | Change the settlement rule: **Modules** › **Treasury Automation Suite** › **Setup** › **Settlement Rules**. |

|     |                                                                                                                                                                       |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | *Review* the existing rules for one that covers the narrative pattern or transaction type, and how it behaves.                                                        |
| 2   | *Update* that rule, or *click* **+New** and *define* the pattern and how values are extracted (parse) or how invoices are selected and balances treated (settlement). |
| 3   | *Click* **Save**. Later payments with the same narrative can then match automatically.                                                                                |

*Footer: For internal use only · © 2026 WiseTech Global · Q2202 · V0.1 · page / pages*
