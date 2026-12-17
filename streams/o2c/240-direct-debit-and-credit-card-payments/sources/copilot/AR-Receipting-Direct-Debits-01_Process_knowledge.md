# Detailed extraction from meeting transcript

## A. Process purpose and architecture
- D365/Treasury Automation Suite (TAS) handles direct debit file submission and inbound bank responses. Accepted direct debit lines automatically post to customer accounts once the inbound file arrives; rejected lines remain in the originating customer payment journal for subsequent action.
- Distinguish two failure classes: (1) submission/validation failure from customer or file information; (2) later bank-account failure such as insufficient funds, absent authority, or closed account after initial debit. The latter may be automatically reversed when bank feedback arrives.
- The automation is not assumed 100% reliable. AR receiving officers must independently monitor statuses and bank statements and verify actual customer postings.
- Create and Send is specifically for direct debit file processing; Import bank statements covers all bank transactions, including manual card payment bounce-backs and AR refunds.

## B. Daily bank statement review: bounce-backs, refunds and missed transactions
1. In D365 navigate **Modules > Treasury Automation Suite > Import bank statements**. Favourite the correct menu item. The meeting distinguishes this from similarly named 'imported transactions' favourites.
2. Set view to **All** and filter to the relevant bank account. Bank statements are inspected account-by-account.
3. Restrict bank statement date to the day(s) under review. During the walkthrough they used the 12th through the prior day as a catch-up example, not a universal rule.
4. Expect one statement per business day; no weekend statement. For Australia, previous-day statements were said to appear around **7:30–8:30 a.m.** the following morning. Do the daily check after approximately 8:30 a.m.
5. Identify valid statement records by presence of a bank statement number; opening-balance rows may not be transaction-bearing statements.
6. Open a statement and inspect its transactions. Routing rules use import transaction type / bank transaction type to direct entries either to customer settlement or bank reconciliation. Routing can misclassify items.
7. In Amount, filter **less than zero** (or less than/equal to zero) / sort smallest-to-largest. Negative amounts represent debit/outgoing transactions. Focus on negatives for bounce-backs/refunds, not routine positive receipts.
8. Review each negative transaction's note/narrative. Seek direct debit payment journal number, invoice number, customer code, expected return amount or 'AR refund'. Compare against outstanding customer transactions if needed.
9. Do not assume every negative is a bounce-back. Possible intercompany transfers, bank charges, merchant fees and FX entries. A circa $38,000 Cargo Community Network transaction was identified as intercompany and ignored. Another entry with 'IC' narrative was also identified as intercompany.
10. Where a relevant negative has not routed to Process customer settlement, manually action/post through the appropriate payment journal workflow. Exact manual posting clicks were not demonstrated clearly enough to formalise.
11. Do not rely on zero 'unmatched' or 'unreconciled' counters as proof of no relevant transactions. Bank reconciliation may have allocated items to fees/FX; still inspect the statement.
12. Account numbers **45 and 46** were described as the two accounts relevant to direct debits in the walkthrough; elsewhere the speaker said check other bank accounts regularly for ordinary receipts. Confirm current entity-to-account mapping.
13. Prioritise A71 and ContainerChain-related bank accounts and bounce-backs. For manual credit card receipts, bank reversals may not appear automatically in D365 and must be checked on the bank statement.
14. AR refunds may originate in Accounts Payable. Narrative should ideally contain 'AR refund' and customer code; confirm negative against outstanding customer transaction where unclear.

## C. Monitoring direct debit inbound statuses
1. Open **Create and Send** (TAS) and locate the relevant submitted file/journal.
2. Use file **Format ID** to distinguish bank file configurations. Walkthrough mappings: **AU Westpac Bank 120 = Australia**, **AU 160 = New Zealand** despite confusing AU prefix. SGD was another example. HSBC UK-labelled formats could map to US/Hong Kong: do not infer country from label alone.
3. Select the row carefully, avoiding selection-checkbox/grey areas when opening row details.
4. Open **Line details**, not 'Select and view' (different functionality).
5. Inspect **Last inbound status** per line; filter for **Rejected**. Statuses can be accepted/rejected, and may initially be blank.
6. A status can change after an initial 'Accepted'. Check each processed DD for **three business days** after submission; exclude Saturday and Sunday. US feedback can take up to **five days**; ANZ/Asia typically within two days, according to the meeting. These are training guidance, not bank SLAs.
7. Bank feedback polling was described as hourly, but operators need only check daily, preferably after bank statements load (~8:30 a.m.).
8. If inbound status is missing on the processing day, investigate/escalate; without the inbound file the journal may not post automatically.
9. Open **Create a customer payment journal**, locate original journal, open **Lines** and **Review** to verify that accepted lines posted and rejected lines remain. Confirm each accepted payment in **All customers** / customer account transactions. Do not rely solely on status.
10. Example SGD file: seven lines, one rejected and six apparently posted; receiving officer checked each customer account. The rejected line remained for follow-up.

## D. Rejected payment communications and resubmission
- Collection officers do not have TAS visibility, so AR receiving must proactively notify them of rejected direct debits.
- Filter **Last inbound status = Rejected**, export the list, and email the responsible collections officer (Laura was the example) with customers and request for instruction on reprocessing.
- Collections contacts the customer to obtain permission/mandate to reprocess. Do **not** resubmit merely because a line is rejected.
- On approval, regenerate the existing file as needed, submit it for approval to **Chris and Arash**, post request in DD approval group chat, monitor both approvals and then submit/post according to actual D365 workflow. The meeting indicated some rejection scenarios require regenerating before resubmission. Exact controls need verification.
- A rejected payment may be cancelled and customer directed to EFT instead, depending on collections instruction.
- After reversal, invoice may become available again. Recreate/reselect invoice and payment journal line where the system did not preserve the line; verify rather than assume.
- Follow up approval delays; example instruction was to re-tag approvers after a couple of hours, identifying which approver is outstanding.
- SGD rejected item was pending Laura/customer mandate and bank discussion; no authorisation to resubmit was given during meeting.

## E. Missing inbound file, NZ and other defects
- New Zealand direct debit file **AU 160** had missing inbound feedback, leaving journal unposted. Meeting described a recurring routing issue: NZ inbound file landed in AU folder and was not processed due to format mismatch. This was reported as observed technical behaviour, not independently verified here.
- Existing ADO **Bug 17617: TAS - NZ DD**. Add evidence to existing bug, do not open duplicate. For genuinely new issues, create a new D365 incident.
- Screenshot Create and Send with **entity, journal number and Last inbound status** visible; attach to ADO comment, describe missing inbound file, tag **Shabnam, Brandon and the receipting/direct-debit lead** (speaker requested to be tagged; verify identity).
- Existing tickets send link to reporter and route via Shabnam for triage. Include reproducible context, entity, journal, screenshots, and expected vs actual behaviour for new tickets.
- Once missing inbound file is corrected, the approved NZ journal should automatically post. Monitor until verified; do not treat issue ownership as transferred to IT.
- Hong Kong DD had an existing issue; search ADO for **HKDD**, update ticket, even if manually processed in bank. Preference is to process within D365.
- South Africa file had missing offset accounts, a required source code, and bank name-length constraint (**Citibank max 35 characters**). Team explored turning name-length failure into a warning, but missing source code would still cause rejection. Track bounce-back, correct file and re-submit for Chris/Arash approval. Verify configuration and bank-specific rules before writing definitive PG instructions.

## F. Receipting and allocation adjacent guidance (potential separate PG)
- Unidentified OSKO instant payments may contain no useful remitter details. Search import customer number, outstanding invoice amounts, prior payment narrative, and remittance emails. Never assume payer solely because amount matches one of multiple customers; ask collections/customer to confirm.
- For group/parent payments, remittance determines invoice allocation. Without remittance, post to the known paying/parent account and leave unmatched for collections, with notes. Do not arbitrarily allocate across children.
- Customer credit and collections > **Open Payment Journals** lets collections see payments posted on account but not matched to invoices.
- If an invoice balance is unavailable despite apparent outstanding amount, it may be held in another unposted journal. This was a hypothesis during troubleshooting, not a confirmed root cause.
- If allocations do not match, leave remainder on account/unmatched; record reason in journal comments and notify relevant owner. Avoid consuming excessive time troubleshooting individual receipts without evidence.
- Daily inbox triage: categorise remittances and ad hoc DD/CC requests, forward misdirected AP items before archiving, do not delete action requests. AU/NZ DD requests handled by designated receiving officer; AU CC requests referred to Cynthia in walkthrough.
- A71 and ContainerChain were priority ledgers, adjusted for key collection dates. Calendar key-date reminders were discussed.

## G. Timing, ownership and control principles
- Daily negative-transaction bank statement check; three-business-day DD follow-up, up to five days for US.
- Accepted status is not final until observation window and actual customer account posting checks are complete.
- No reprocessing without customer/collections authorisation.
- No assumption-based matching; preserve audit trail with comments and evidence.
- Receiving officer owns end-to-end tracking including approver chasing, defect follow-up and verifying posting.
