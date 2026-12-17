# 240 Direct Debit: source findings, 17 December 2026

What the direct debit sources the PG Admin sent on 17 December establish for 240 Direct Debit and Credit Card Payments, checked against the primary sources (rule 1.2). This is a working note: it names people, as working notes may (rule 4.1). The guide itself names roles only.

**Decided the same day (D-136):** 240 is off hold (direct debit is live, April Pei, ADO 16894) and the run moves into 240, with 220 topic 6 linking to it. The guide was rebuilt from these findings; the items in section 4 are now `G240-13` to `G240-21` in the [register](../240-Direct-Debit-and-Credit-Card-Payments-Validation.md).

## 1. Sources received

| # | Source | Kind | Weight |
|---|---|---|---|
| S1 | *Direct Debit PG scope discovery*, 9 Nov 2026: transcript and AI recap | Meeting | Primary for scope and roles |
| S2 | *AR Receipting Training - Amy*, 5 Nov, and *AR Receipting -Amy*, 6 Nov: transcripts and recaps | Training (receipting) | Little on direct debit |
| S3 | *AR Direct Debits*, 12 Nov, 1h 30m: transcript, recap and 26 recording frames | Training: the end-to-end AU/NZ run | **Primary for the run** |
| S4 | *AR Receipting - Direct Debits*, 17 Nov, 1h 32m: transcript, recap and 18 screen captures | Training: monitoring, rejections, bounce-backs | **Primary for exceptions** |
| S5 | *WiseTech SKSoft Direct Debit Configuration Document* v1.0, June 2026 (BAU handover), with 33 screenshots | Configuration | Primary for setup screens and settings |
| S6 | *Direct Debit - with SKsoft v0.1* process flow (9 pages) | Process design | Roles and flow; some labels wrong ("Vendor payment journal") |
| S7 | Copilot packs: *AR Direct Debits* (82-step draft, controls) and *AR Receipting - Direct Debits* (extraction pack) | AI-generated | Starting point only (D-044 / rule 1.2); each fact used here was checked against S3/S4 |
| S8 | Copilot's mailbox and ADO search of 15 Dec (pasted) | AI-generated | Leads only: ticket numbers and document names to check |

The AI recaps are wrong in several places, for example the 5 Nov recap makes the trainee the trainer, and the 17 Nov recap points the daily check at **Imported bank transactions** instead of **Imported bank statements**. Nothing below rests on a recap alone.

Recordings: 12 Nov, *AR Direct Debits-20261112_104225-Meeting Recording.mp4* in Maria Pabalan's OneDrive (link in S7). 17 Nov: meeting recap link in S7.

## 2. The finding that changes the plan: 220 topic 6 is out of step

Published 220 Customer Payments topic 6, *Process Direct Debit Customer Payments*, holds the DD-CPJL run (D-091, `G240-10`). The 12 Nov training (S3) differs from it on points that change what the user does:

| Point | 220 topic 6 (published) | 12 Nov training (S3), on screen |
|---|---|---|
| Proposal filters | Customer account; Currency *Leave blank*; Method of payment | Method of payment on **Customers** and **Customer transactions**; **Exclude from credit management** = No on both; **Currency** NZD or AUD (blank only for Singapore); **Customer group** 1001 (core); Customer account blank |
| Advanced parameters | Not covered | **Check customer balance** set so a customer is debited once (transcript garbled at L100; screen shows the field) |
| Multiple change | Payment date or method if needed | Always: **Payment date**, **Method of payment**, **Payment specification**, **Bank account** (45 AU, 46 NZ); values often fail to populate |
| Checks before validating | None | No negative or zero lines; bank account and method on every line; merge duplicate customer lines (D365 and CargoWise transaction types split them), then clear the marks in **Settle transactions** |
| Submit | **Approval > Submit** | **Workflow > Submit**, then a message in the DD approval chat; track in **Workflow > View history** |
| Before Begin Processing | Not covered | Check rows and total in the payment details against the journal; **set the Effective date** to the debit date (next business day) |
| Effective date defect | Not mentioned | The file takes today's date, not the journal's, unless changed. A 4.79m AUD file went with that day's date (101A-0000000142, 12 Nov). SKSoft is working on it |

**Recommendation:** the run stays in one guide (rule 2.1). Either 220 topic 6 is updated from S3 in a new 220 version, or the run moves to 240 and 220 links to it. That is the PG Admin's call, with Maria Pabalan, who put it in 220. The Effective date check is the urgent part: the published steps let a user debit customers early.

## 3. Findings by 240 topic

Proposed topic list in **bold**; current v0.1 topic in brackets.

### Part 1: context

- **Agreement:** a customer is debited under a DDA (direct debit) or CCA (credit card) form, at the same time every month (S3 L27).
- **Schedule (AU/NZ):** prepare on the 12th and the 26th; the debit date is the 14th or the 1st, or the next business day, never earlier (S3 L184–185, L285, L374, L417). About 90% of volume is on the 14th. A separate Smart Freight batch falls on the 15th, debited from bank account 45 since 1 April.
- **Ad hoc:** an out-of-cycle debit, for example reprocessing a failed one. The collection officer emails the shared ANZ inbox by 12:00; later requests wait a day (S3 L31–37, L426). No proposal: enter the customer and invoice.
- **Roles:** the receiving (Receipting) officer runs the journals and files, end to end, and owns the region (S3 L181, L412; S4 L210). The collection officer maintains customers' direct debit details, sends ad hoc requests, and contacts customers whose debit failed (S1 L188–199; S3 L24, L33). Collections has no TAS access (S4 L73). Approvers approve in workflow.
- **TAS protects against double debits:** an invoice paid in one journal cannot be picked in another (S2, 6 Nov L595).
- **Methods of payment (S5 §6.1, §8):** DDWBCAU (Westpac AU, format AU-WESTPACBANK-120), DDWBCNZ (Westpac NZ, AU-WESTPACBANK-160-AR), DDHSBCHK, DDHSBCSG, DDHSBCUK, DDHSBCUS, DDREV (reversal, no file). The format names mislead: *AU 160* is New Zealand, the *UK HSBC* format serves the US (S4 L53–55).
- **Two kinds of failure (S4 L105–107; S1 L193–194):** a file or customer-data failure (rejected; the receiving officer investigates a system cause), and a bank-account failure after the debit (insufficient funds, no authority, closed account), which the bank returns days later as a reversal, and the collection officer follows up with the customer.

### Topic 1 **Maintain a Customer's Direct Debit Details** (topic 1)

Not demonstrated in a recording. S5 and S6 give it, with screen labels from S5's screenshots:

1. **All customers**, **Payment defaults**: **Method of payment**; **Payment specification** where there is more than one (S6 p3).
2. **Customer bank accounts** (General: BSB number, Bank account number, SWIFT code, IBAN, Currency) (S5 §9.2).
3. **Treasury Automation Suite > Common > Customer eBanking details**: **Direct debit settings** FastTab, **Direct debit active** = Yes; **Inactive date** only to stop direct debit (S5 §9.1).
4. **Payment specifications** button: one row per method of payment, payment specification and customer bank account; **Update customer defaults** sets the default (S5 §9.3).
5. US and Singapore customers of 101a: an address with **Purpose** = **Direct Debit** (S6 p3).
6. Disputes: **Exclude from credit management** on the customer (whole account) or the transaction (one invoice); customers who dispute in time are not debited (S3 L73–77).
7. Westpac NZ needs a pre-note 6 banking days before the first debit from a new bank account (S5 §6.2.2).

Mandates are held outside D365: a customer is added to eBanking only once the mandate is on file (S5 §5.4). Who does it: the Collections Officer lane in S6; S1 says collection officers add the direct debit details and the receiving team maintains alternate names.

### Topic 2 **Run a direct debit** (2.1 mid-month batch, 2.2 ad hoc, 3 approve)

S3 gives the full monthly run (section 2 above), the ad hoc variant and the approval steps. Placement depends on the decision in section 2. Whatever the home, three 240-level facts belong in Part 1: the schedule, the 12:00 ad hoc cut-off and the DD approval chat (S3 L37–38, L190; S1 L202–204).

### Topic 3 **Monitor the Bank's Responses** (new; part of 4.1)

From S4, on screen:

1. **Treasury Automation Suite > Periodic > Accounts receivable > Create and send direct debit**; select the file row without ticking it.
2. **Line details** (not **Select/view payments**) opens **Direct debit file details**. **Last inbound status** per line: **Customer profile accepted**, **Accepted/Released**, **Rejected**.
3. Check daily, after about 8:30 (statements load 7:30–8:30), for 3 business days after the debit date; US up to 5 (S4 L59, L97–100). A status can change after an acceptance.
4. In **Customer payment journal**, the journal keeps only the rejected lines once the accepted ones post; check the accepted customers in **All customers** (S4 L61–67).
5. S6 p9 and ADO 15079 add: **Outbound status** *Partially Accepted* or *Rejected*, a difference between **Current total** and **Original total**, and the reason in **Additional data** on Line details.

### Topic 4 **Handle a Rejected Direct Debit** (4.1, 4.2)

1. Filter **Last inbound status** = Rejected, export, email the collection officer for instructions (S4 L74–81). No reason is given beyond *Rejected*; screenshot the line.
2. Resubmit only once the collection officer confirms the customer's permission (S4 L68–69); otherwise cancel and the customer pays by EFT, or reprocess as an ad hoc (S4 L222).
3. Resubmission: regenerate, workflow approval, DD approval chat. **Not demonstrated**, and the trainer contradicts themself (S4 L70 vs L71). An item.

### Topic 5 **Check the Bank Statement for Bounce-backs** (new)

S4, on screen: **Treasury Automation Suite > Periodic > Bank > Auto-created statements > Imported bank statements**; **View** = All; one **Bank account** at a time (45 and 46 for AU/NZ direct debits); **Bank statement date**; open the statement; **Amount** less than 0; read the note for the original journal number (*101-…*), invoice or customer code. Ignore intercompany (*IC…*), bank and merchant fees. Do not trust **Import un-matched count**. A bounce-back that did not reach **Process customer settlements** is posted manually (S4 L101; steps not demonstrated). Manual card payments' bounce-backs show only here (S4 L44).

Boundary: the Bank Reconciler matches customer direct debits on the statement (410 topic 1.3, Robie Cochon, 30 Nov). This topic is AR's check for negatives, not matching.

### Topic 6 **Reverse a Direct Debit Payment** (4.3)

- **Direct debit file details** has **Reverse posted payment** (S4 image3). S5 §5.2.5: a one-click reversal into a **CPJL** journal with method **DDREV**, not posted automatically; AR reviews and posts it. Use it when the bank rejects after posting. Not demonstrated: an item.
- From the customer's transactions, **Reverse > Cancel payment** is for TAS payments; a customer payment journal is reversed instead (220 topic 3.2), with a reason *DEI - …* (S3 L438–445). A reconciled item cannot be cancelled (S3 L452, L501). 220 already holds the reversal; 240 links to it.
- A file sent in the wrong period must be reversed; in the same period, bank rec matches it (S3 L385–386).

### Topic 7 **Report a Direct Debit Defect** (new)

S4 L176–211: if the inbound status has not come back by the debit date, raise a D365 incident; first check whether a ticket exists (NZ: ADO 17617; Hong Kong: search *HKDD*). Add a full-screen capture of Create and send showing the journal number and entity, and follow it until the journal posts. Rule 4.2: the guide's route is *Raise a D365 support ticket*; it does not name the triage people.

### Topic 5 in v0.1: credit cards

Still outside D365 at 12 Nov ("hopefully in the next couple of months", S3 L14). Card payments run in Stripe, Heartland, PayWay and Worldpay; AU card requests go to a colleague who processes them at 12:00. The TAS module shows **Credit card reconciliation Active = No** (S5 §4). Placeholders stay.

## 4. Register items: what the sources do

| Item | Effect |
|---|---|
| G240-01 Title and credit cards | Open (decision). S1: one guide for now, split later if needed. |
| G240-02 BPO | The card already holds BPO Christopher Clarke and approver Maria Pabalan from the stakeholder register (D-108). Close under 7.2 unless the PG Admin says otherwise. |
| G240-03 Topics 1 and 2.1 against the recording | **Answered.** 2.1: S3 gives the run and differs from the legacy steps. 1: no recording; S5 and S6 give it. |
| G240-04 Initiation | **Answered.** S3: 12th/26th, ad hoc by 12:00; S4: the daily check after 8:30. |
| G240-05 Role names | **Answered** for receiving (Receipting Officer, as 220), Collections Officer and approvers (220 topic 6 roles). |
| G240-06 Links | Partly. Recordings known (S7). The schedule is likely the *Direct Debit Info* tab of the Daily Receipting Spreadsheet (S4 image15): confirm. The ADO user story is still missing. |
| G240-07 Topic 1 steps; who creates eBanking records | Steps now sourced (S5, S6). Still open: S5's screenshot and text disagree on whether eBanking records are created automatically. |
| G240-08 Mid-month batch | **Answered** (S3): the monthly run, 12th for the 14th. Where it lives follows section 2. |
| G240-09 Credit cards live | Open: not live at 12 Nov. |
| G240-10 DD-CPJL in 220 | Open, and wider: 220 topic 6 conflicts with S3 (section 2). |
| G240-11, G240-12 Links and names | Open until the rebuild (mechanical). |

**New items:**

1. The Effective date defect: is it fixed? If not, the guide must keep the check (S3 L373).
2. How to regenerate and resubmit a rejected file (S4 L70–71, contradictory, not shown).
3. How to post a bounce-back that did not reach Process customer settlements (S4 L101, not shown).
4. **Reverse posted payment**: steps and when to use it (S5 only).
5. The NZ company bank account (46) and the Smart Freight customer group: said but not seen.
6. Approval: two approvers in sequence (S6) or a share of the approver group (S5)? S3 shows two approvals.
7. Whether the guide mentions the DD approval chat (S1 L204, contradictory).
8. The second direct debit topic in 230 that was to move to 240 (S1 L359).
9. Status of the open defects: NZ inbound file (17617), Hong Kong (*HKDD*), South Africa (Citibank name length, source code), Canada and South Africa batch jobs on hold.

**Closed by the sources, no question needed:**

- Who sends the file. S5 (June) says Treasury; S3 and S4 (November) show the receiving officer running **Begin Processing**. The newer source covers the same case (rule 1.2).
- Validate with **Validate direct debit**, not **Simulate posting** (S3 L145).

## 5. Screenshots

None of the 44 frames can go into the guide as is. They show people's names and faces, customer names and amounts, company and customer bank details, and in one case partial card numbers (S4 image18). The least affected, usable after cropping: S4 image2 (**Imported bank statements** filters), S4 image4 and S3 58m (**Create and send direct debit** action pane), S4 image17 (**Customer payment journal** action pane). The rest go on the screenshot register for capture in a screen check (rule 3.7).

## 6. ADO leads from S8 (to check, not evidence)

15079 bank-file troubleshooting (matches S6 p9); 13567 DDCITICA and CC methods; 17617 NZ inbound; 15200 US ACH ID; 13522, 13634, 13637 configuration problems; 16787, 16778, 16701, 16282 fixes; 3146, 9096, 15625, 17788 SKSoft epics; 13907, 17089 Direct Debit ID on bank accounts. None is in the sources received; their content is not used.
