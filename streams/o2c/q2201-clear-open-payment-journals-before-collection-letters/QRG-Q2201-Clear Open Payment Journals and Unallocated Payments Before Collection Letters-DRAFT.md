# Clear Open Payment Journals and Unallocated Payments Before Collection Letters

QUICK REFERENCE GUIDE · Q2201 · O2C

> Markdown preview of [`CLAUDE-Q2201-Clear Open Payment Journals and Unallocated Payments Before Collection Letters QRG v0.1.docx`](CLAUDE-Q2201-Clear%20Open%20Payment%20Journals%20and%20Unallocated%20Payments%20Before%20Collection%20Letters%20QRG%20v0.1.docx). The Word file is the source; this preview is converted from it, so its tables are flattened.

| Sidebar | |
|---|---|
| **Who** | Receipting Officers, who post and allocate customer payments; Collections Officers, who check balances before contact. |
| **When** | Before collection letters go out: 3, 11 and 18 days after an invoice’s due date. |
| **Where** | Customer credit and collections workspace › Payment journals not posted; Open payment journals |
| **Need help?** | Payment applied to the wrong invoice or account? The Receipting team corrects it (220 Customer Payments). Something missing in D365? Raise a D365 support ticket. |
| **Watch out** | A payment that is not posted, or stays On Account, leaves the invoice open and overdue. The customer can then get a collection letter for an invoice they have paid. |
| **Links** | Procedure Guides · Raise a D365 support ticket · 220 Customer Payments · 230 Collections |

Quick Reference Guide · Q2201 · O2C

Clear Open Payment Journals and Unallocated Payments Before Collection Letters

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="odd">
<td><p><strong>Description</strong></p>
<p>Collection letters go to customers whose invoices are still open and overdue. Before they go out, make sure every customer payment is <strong>posted</strong> and <strong>allocated</strong> to the invoices it pays: post or clear the <strong>Payment journals not posted</strong>, and settle the unallocated (<strong>On Account</strong>) payments in <strong>Open payment journals</strong>.</p></td>
</tr>
</tbody>
</table>

01 Open the workspace

|     |                                                                            |
|-----|----------------------------------------------------------------------------|
| 1   | *Check* the **Entity**.                                                    |
| 2   | *Click* **Workspaces**, then *select* **Customer credit and collections**. |

02 Post or clear unposted payment journals

<table>
<colgroup>
<col style="width: 7%" />
<col style="width: 92%" />
</colgroup>
<tbody>
<tr class="odd">
<td>1</td>
<td>In the <strong>Summary</strong> section, <em>open</em> the <strong>Payment journals not posted</strong> tile. It lists the customer payment journals that have not been posted.</td>
</tr>
<tr class="even">
<td>2</td>
<td><p>For each journal, <em>decide</em> what it needs.</p>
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
<td><strong>The payment is still needed</strong></td>
<td><em>Settle</em> it so the <strong>Settlement balance</strong> is 0.00, then <em>click</em> <strong>Save</strong>, <strong>Validate</strong> › <strong>Simulate posting</strong> and <strong>Post</strong> (220, 2.2.2).</td>
</tr>
<tr class="even">
<td><strong>The journal is no longer needed</strong></td>
<td>A Receipting Officer deletes it. <mark>[Steps to be confirmed: item Q2201-01]</mark></td>
</tr>
</tbody>
</table></td>
</tr>
<tr class="odd">
<td>3</td>
<td><em>Check</em> that no journal you can post is left in the tile.</td>
</tr>
</tbody>
</table>

03 Allocate On Account payments

<table>
<colgroup>
<col style="width: 4%" />
<col style="width: 95%" />
</colgroup>
<tbody>
<tr class="odd">
<td>1</td>
<td>In the <strong>Collections</strong> section of the workspace, <em>open</em> <strong>Open payment journals</strong> and <em>note</em> each customer with an unallocated payment.</td>
</tr>
<tr class="even">
<td>2</td>
<td><em>Click</em> <strong>Modules</strong> › <strong>Accounts receivable</strong> › <strong>Customers</strong> › <strong>All customers</strong>, and <em>open</em> the customer account.</td>
</tr>
<tr class="odd">
<td>3</td>
<td>On the Main Toolbar, <em>select</em> <strong>Customer</strong> › <strong>Transactions</strong> › <strong>Transactions</strong>.</td>
</tr>
<tr class="even">
<td>4</td>
<td>In the <strong>Show</strong> field, <em>select</em> <strong>Open</strong>. Only open transactions can be settled.</td>
</tr>
<tr class="odd">
<td>5</td>
<td><em>Select</em> the payment, then <em>click</em> <strong>Settlement</strong> › <strong>Settle transactions</strong>.</td>
</tr>
<tr class="even">
<td>6</td>
<td><p>In the <strong>Mark</strong> column, <em>select</em> each invoice or credit the payment pays.</p>
<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="odd">
<td><strong>Note</strong> For a partial settlement, reduce the <strong>Amount to settle</strong> on the line.</td>
</tr>
</tbody>
</table></td>
</tr>
<tr class="odd">
<td>7</td>
<td><p><em>Check</em> that the <strong>Total settlement amount</strong> is 0.00, then <em>click</em> <strong>Post</strong>.</p>
<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="odd">
<td><strong>Note</strong> You cannot tell which invoices it pays? The payment stays On Account and the Collections team investigates; the Collections Officer may ask the customer for remittance details.</td>
</tr>
</tbody>
</table></td>
</tr>
</tbody>
</table>

04 Final check

| Check              | Confirm                                                                                                     |
|--------------------|-------------------------------------------------------------------------------------------------------------|
| **Journals**       | Every payment journal still needed is posted; none you can post is left in **Payment journals not posted**. |
| **On Account**     | Every payment you can match is settled against its invoices; the rest are with the Collections team.        |
| **Before contact** | A Collections Officer confirms the overdue balance is valid before contacting the customer (230, 4.1).      |

|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Need help?** Payment applied to the wrong invoice or account? Ask the Receipting team to correct it ([<u>220 Customer Payments</u>](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/220-Customer%20Payments%20PG.pdf)). Something missing in D365? [<u>Raise a D365 support ticket</u>](https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=hTlJi7ThlUut5pisr9vbAW3nO37qt5xOuxzkvF2Oy7BUNzZWVEhZMzBDWjFPRlNQVEFGVVpSNjJRUiQlQCN0PWcu). |

*Footer: For internal use only · © 2026 WiseTech Global · Q2201 · V0.1 · page / pages*
