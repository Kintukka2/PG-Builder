"""Part 1 to Part 3 of 240 Direct Debit and Credit Card Payments v0.1 (rebuilt 17 December 2026, D-136).

Sources (../sources/): the AR Direct Debits training of 12 November 2026 (S3), the AR Receipting - Direct Debits
training of 17 November (S4), the scope discovery meeting of 9 November (S1), the receipting sessions of 5 and 6
November (S2), the SKSoft Direct Debit Configuration Document v1.0 (S5) and the process flow Direct Debit - with
SKsoft v0.1 (S6). Findings: ../sources/240-Source-Findings-2026-12-17.md. Each review comment starts with its
register item ID (PG-Rules 6.3).
"""
from pgparts import *

OUTLINE = [
    (3, "Maintain a Customer's Direct Debit Details", 'T1'),
    (3, 'Run a Direct Debit', 'T2'),
    (4, 'Create the Direct Debit Journal', 'T2_1'),
    (4, 'Check and Validate the Journal', 'T2_2'),
    (4, 'Submit the Journal for Approval', 'T2_3'),
    (4, 'Send the Direct Debit File to the Bank', 'T2_4'),
    (4, 'Run an Ad Hoc Direct Debit', 'T2_5'),
    (3, 'Approve a Direct Debit Journal', 'T3'),
    (3, 'Follow Up a Direct Debit', 'T4'),
    (4, "Check the Bank's Responses", 'T4_1'),
    (4, 'Handle a Rejected Direct Debit', 'T4_2'),
    (4, 'Check the Bank Statement for Bounce-backs', 'T4_3'),
    (4, 'Reverse a Posted Direct Debit Payment', 'T4_4'),
    (4, 'Report a Missing Inbound File', 'T4_5'),
    (3, 'Credit Card Payments', 'T5'),
]
def preregister():
    c = [0, 0, 0]
    for lvl, title, a in OUTLINE:
        if lvl == 3: c = [c[0] + 1, 0, 0]; n = f'{c[0]}.'
        elif lvl == 4: c[1] += 1; c[2] = 0; n = f'{c[0]}.{c[1]}'
        else: c[2] += 1; n = f'{c[0]}.{c[1]}.{c[2]}'
        D.anchors[a] = f'{n} {title}'
TITLE = {a: t for _, t, a in OUTLINE}
LVL = {a: l for l, _, a in OUTLINE}
def T(a, pagebreak=True): return topic(LVL[a], TITLE[a], a, pagebreak)

SUPPORT = 'ext:rId16'   # the template's support form: Raise a D365 support ticket (rule 4.2)

# screenshots: key -> (file in ../screenshots, description); all redacted (17 December 2026)
SHOTS = {
    'proposal_params': ('S3-12Nov-50m-customer-payment-proposal-parameters.png', 'Customer payment proposal: Due date, To date, the Records to include filters and Advanced parameters'),
    'proposal_multi': ('S3-12Nov-38m-proposal-invoices-multiple-change.png', 'Customer payment proposal after Multiple change: Payment date, Method of payment and Payment specification'),
    'journal_list': ('S4-17Nov-img17-customer-payment-journal-list.png', 'Customer payment journal list: DD-CPJL journals, Direct debit actions and Workflow'),
    'cs_effective': ('S3-12Nov-61m-create-and-send-new-outbound-effective-date.png', 'Create and send direct debit: a new outbound file, Not processed, with its Effective date'),
    'cs_transmitted': ('S3-12Nov-68m-create-and-send-direct-debit-transmitted.png', 'Create and send direct debit: outbound files Transmitted after Begin Processing'),
    'file_details': ('S4-17Nov-img03-direct-debit-file-details-payments-sgd.png', 'Direct debit file details: Last inbound status per line, Customer profile accepted and Rejected'),
    'inbound_filter': ('S4-17Nov-img05-direct-debit-file-details-last-inbound-status-filter.png', 'Direct debit file details: the Last inbound status column filter'),
    'bank_statements': ('S4-17Nov-img02-imported-bank-statements.png', 'Imported bank statements: View, Company and Bank account filters'),
}

C = {
 'G240-01': ('G240-01: Title and scope. Credit cards stay in this guide for now (scope meeting, 9 November); confirm the title '
             'Direct Debit and Credit Card Payments, or whether credit cards move to their own guide in 240-249 once they are in D365.'),
 'G240-06': ('G240-06: Links. The direct debit schedule for every region (the Direct Debit Info tab of the Daily Receipting Spreadsheet '
             'may be it) and the latest direct debit user story in ADO. Only the AU and NZ schedule is in the sources.'),
 'G240-07': ('G240-07: eBanking record. The process flow has the Collections Officer create the Customer eBanking details record only for '
             'customers set up before direct debit was switched on; for others it is created automatically. The configuration document\'s '
             'text and screenshot disagree on when automatic creation happens. Confirm whether the Collections Officer always creates it.'),
 'G240-09': ('G240-09: Credit cards. At 12 November credit cards were still processed outside D365 ("hopefully in the next couple of '
             'months"), and Credit card reconciliation is not active in Treasury Automation Suite. Confirm when they go live and who owns each step.'),
 'G240-13': ('G240-13: Effective date. At 12 November the Create and send direct debit page did not take the date from the journal, so '
             'a file sent without changing the Effective date is debited the same day. SKSoft was working on it. Confirm whether it is fixed; '
             'until then this step stays.'),
 'G240-14': ('G240-14: Resubmitting a rejected direct debit. The 17 November session says the file is regenerated, submitted for approval '
             'and sent again, but contradicts itself and does not show it. Demonstrate the steps: where the rejected line is regenerated '
             '(Direct debit actions?), approval, and sending.'),
 'G240-15': ('G240-15: Posting a bounce-back by hand. A bounce-back that does not reach Process customer settlements is posted manually '
             '(17 November). Confirm the journal and the steps, or whether 220 Customer Payments 2.2 covers it.'),
 'G240-16': ('G240-16: Reverse posted payment. These steps come from the SKSoft configuration document (one-click reversal into a CPJL '
             'journal with method of payment DDREV, not posted automatically) and the button seen on Direct debit file details. Not '
             'demonstrated. Confirm the steps, who posts the reversal and who signs off the bank\'s return file.'),
 'G240-17': ('G240-17: Values. Confirm the D365 ID of the New Zealand direct debit bank account (account 46 in the training; AU is '
             '100045BANK) and the Smart Freight customer group (core customers are 1001).'),
 'G240-18': ('G240-18: Check customer balance. The training turns on a setting in Advanced parameters so a customer with several invoices '
             'is debited once; the transcript is unclear at that point. Confirm Check customer balance = Yes.'),
 'G240-19': ('G240-19: A second direct debit topic in 230 Collections was to move into this guide (scope meeting, 9 November), but it was '
             'not named. Confirm which topic, if any.'),
 'G240-20': ('G240-20: Reports. No report used in direct debit work is named in the sources. Confirm which reports Part 3 should list.'),
 'G240-21': ('G240-21: Ad hoc lines. The training says to enter the customer and invoice instead of running a payment proposal, but does '
             'not show it. Confirm these steps.'),
}

QMAP = {'G240-13': 'Q01', 'G240-14': 'Q02', 'G240-16': 'Q03', 'G240-15': 'Q04', 'G240-21': 'Q05', 'G240-17': 'Q06', 'G240-18': 'Q06',
        'G240-07': 'Q07', 'G240-06': 'Q08', 'G240-09': 'Q09', 'G240-20': 'Q10'}
for _k, _q in QMAP.items(): C[_k] = '[%s] %s' % (_q, C[_k])

NAV_CPJ = ['From the **Navigation Pane**, *select*:', '> Accounts receivable', '> Payments', '> Customer payment journal']
NAV_CS = ['From the **Navigation Pane**, *select*:', '> Treasury Automation Suite', '> Periodic', '> Accounts receivable', '> Create and send direct debit']
ENTITY = ('*Check* the **Entity**.', 'Confirm you are signed into the correct **Legal Entity** (top-right), for example **101A**.')
MODULES = ('*Click* **Modules**.', 'From the left-hand **Navigation Pane**, click **Modules**.')

def part1():
    X = [part('Part 1: What do I need to know? (Direct Debit and Credit Card Payments)', 'P1'),
         h4plain('High-level process', 'P1_HLP', pagebreak=False), h5('Part Description')]
    X += [body('A **direct debit** collects a customer\'s invoices from their bank account on an agreed date, under the direct debit agreement (DDA) the customer signed. '
               'This guide covers the whole cycle in D365: setting a customer up for direct debit, creating the direct debit customer payment journal (**DD-CPJL**), having it approved, '
               'sending the direct debit file to the bank through **Treasury Automation Suite**, and following up what the bank sends back: rejections, bounce-backs and reversals.', comment=C['G240-01']),
          body('Credit card payments are agreed with the customer in the same way, on a credit card agreement (CCA), but are not yet processed in D365. Their topic is a placeholder until they are.'),
          body('Recording and settling ordinary customer payments is in 220 Customer Payments. Matching direct debits on the bank statement is done by the Bank Reconciler, in 410 Bank Reconciliation.')]
    X.append(h5('Initiation'))
    X += [bullet('A customer signs a direct debit agreement, or their direct debit details change.'),
          bullet('A scheduled direct debit run is due: for Australia and New Zealand, on the 12th for the 14th and on the 26th for the 1st.'),
          bullet('A Collections Officer requests an ad hoc direct debit, by 12:00.'),
          bullet('A direct debit journal is submitted for approval.'),
          bullet('Every business day after the bank statements load: checking the bank\'s responses and the bank statement.')]
    X.append(h5('Stream'))
    X.append(body('Direct debit payments form part of the **Order to Cash (O2C) stream**, in the **Accounts Receivable** process area.'))
    X.append(stream_table('O2C', 'Accounts Receivable (Direct Debit and Credit Card Payments)',
                          ['Collections Officer', 'Receipting Officer', 'Approver (Group Billing and Credit Manager, Collections Manager, Senior Collections Specialist or Group Financial Controller)']))
    X.append(h5('Process'))
    X.append(body('The high-level process is as follows:'))
    X.append(process_table([
        (1, 'T1', 'Collections Officer', 'When a customer signs a direct debit agreement, or their details change.', 'D365'),
        (2, 'T2', 'Receipting Officer', 'On the scheduled run dates, and the same day for an ad hoc request received by 12:00.', 'D365; Teams'),
        (3, 'T3', 'Approver', 'When a direct debit journal is submitted for approval.', 'D365; Teams'),
        (4, 'T4', 'Receipting Officer; Collections Officer', 'Every business day after the bank statements load, until each file is settled.', 'D365; Outlook'),
        (5, 'T5', 'To be confirmed', 'When credit card payments are processed in D365.', 'D365')]))

    X.append(h4plain('Roles and responsibilities', 'P1_ROLES'))
    X.append(h5('Overview'))
    X.append(body('The **Collections Officer** is the customer\'s contact: they collect the direct debit agreement, maintain the customer\'s direct debit details, ask for ad hoc direct debits, and agree with the customer what happens after a rejection. '
                  'The **Receipting Officer** runs the direct debits for their ledgers from end to end: the journal, the approval follow-up, the file to the bank and every check afterwards. Collections Officers have no access to Treasury Automation Suite, so the Receipting Officer tells them about every rejection. '
                  'Two **Approvers** approve each direct debit journal in the D365 workflow.'))
    roles = ['Collections Officer', 'Receipting Officer', 'Approver']
    X.append(roles_matrix(roles, [('T1', 'R  '), ('T2', 'IRI'), ('T2_1', ' R '), ('T2_2', ' R '), ('T2_3', ' RI'), ('T2_4', ' R '), ('T2_5', 'IR '),
                                  ('T3', ' IR'), ('T4', 'RR '), ('T4_1', ' R '), ('T4_2', 'RR '), ('T4_3', ' R '), ('T4_4', ' R '), ('T4_5', ' R ')]))
    X.append(tableinfo('*R = Responsible; I = Informed'))

    X.append(h4plain('Key concepts', 'P1_KC'))
    X.append(h5('Overview'))
    X.append(body('This section explains what you need before you run a direct debit: the agreement and the schedule, the methods of payment and bank files, the statuses Treasury Automation Suite shows, and the kinds of failure.'))

    X.append(h5('Direct Debit Agreement', 'KC_DDA'))
    X.append(body('A customer is debited only under a signed **direct debit agreement (DDA)**, at the same time every month. The Collections Officer holds the agreement; a customer is set up in D365 only once it is on file. '
                  'A customer who disputes an invoice in time is not debited for it: the Collections Officer excludes the customer or the invoice with **Exclude from credit management**, as in 230 Collections.'))

    X.append(h5('Direct Debit Schedule', 'KC_SCHEDULE'))
    X.append(body('For Australia and New Zealand, the Receipting Officer prepares each run a day or two before the debit date, so there is time to fix any issue:', comment=C['G240-06']))
    X.append(concept_table(['Run', 'Prepare on', 'Debit date'], [
        ['Monthly, mid-month', 'The 12th', 'The 14th, or the next business day'],
        ['Monthly, start of month', 'The 26th', 'The 1st, or the next business day'],
        ['Smart Freight', 'With the mid-month run', 'The 15th, or the next business day'],
        ['Ad hoc', 'The day the request arrives, if it arrives by 12:00', 'The date in the request']]))
    X.append(important('Never debit a customer before the date in their agreement. When the debit date falls on a weekend or public holiday, use the next business day. Ad hoc requests that arrive after 12:00 are processed the next day.'))

    X.append(h5('Ad Hoc Direct Debits', 'KC_ADHOC'))
    X.append(body('An **ad hoc** direct debit is any debit outside the schedule, for example reprocessing a direct debit that failed once the customer has agreed. The Collections Officer emails the request to the shared Accounts Receivable inbox of the region, not to a person, by 12:00. '
                  'The Receipting Officer processes it the same day, entering the customer and invoice in the journal instead of running a payment proposal ([[T2_5|' + D.anchors['T2_5'] + ']]).'))

    X.append(h5('Methods of Payment and Bank Files', 'KC_MOP'))
    X.append(body('Each direct debit **method of payment** belongs to one bank and creates one kind of bank file, identified by its **Format ID** on the **Create and send direct debit** page. One journal holds one method of payment, and becomes one file.'))
    X.append(concept_table(['Method of payment', 'Bank and region', 'Format ID'], [
        ['DDWBCAU', 'Westpac, Australia', 'AU-WESTPACBANK-120'],
        ['DDWBCNZ', 'Westpac, New Zealand', 'AU-WESTPACBANK-160-AR'],
        ['DDHSBCHK', 'HSBC, Hong Kong', 'UK-HSBC-XML-HK-AR'],
        ['DDHSBCSG', 'HSBC, Singapore', 'UK-HSBC-XML-SG-AR'],
        ['DDHSBCUK', 'HSBC, United Kingdom', 'UK-HSBC-XML-UK-AR'],
        ['DDHSBCUS', 'HSBC, United States', 'UK-HSBC-XML-US-AR'],
        ['DDREV', 'Direct debit reversal: posting only, no file', 'None']]))
    X.append(note('The Format ID does not always name the region: **AU-WESTPACBANK-160-AR** is New Zealand, and the HSBC formats all start with **UK**. Check the method of payment, not the Format ID prefix.'))

    X.append(h5('Approval', 'KC_APPROVAL'))
    X.append(body('Every direct debit journal goes through the D365 approval workflow before its file can be sent. The Approvers are the Group Billing and Credit Manager, the Collections Manager, the Senior Collections Specialist and the Group Financial Controller; two of them approve each journal. '
                  'D365 emails them *Please approve direct debit journal*, with the journal number and description. Because the email is easy to miss, the Receipting Officer also posts each journal in the **DD approval chat** in Teams, and follows it up the same day until it is approved.'))

    X.append(h5('Statuses', 'KC_STATUS'))
    X.append(body('**Create and send direct debit** shows a status for each file, and **Direct debit file details** (opened with **Line details**) a status for each customer line:'))
    X.append(concept_table(['Status', 'Where', 'Meaning'], [
        ['**Not processed**', 'Outbound status', 'The file is ready; **Begin Processing** has not been run.'],
        ['**Transmitted**', 'Outbound status', 'The file has been sent; Bank Fabric sends it to the bank in its next hourly batch.'],
        ['**Completed**', 'Outbound status', 'The bank has acknowledged the file.'],
        ['**Partially Accepted**, **Rejected**', 'Outbound status', 'Some or all lines failed. **Current total** is lower than **Original total**.'],
        ['**Customer profile accepted**, **Accepted/Released**', 'Last inbound status', 'The bank accepted the line. It can still change to Rejected for up to three business days.'],
        ['**Rejected**', 'Last inbound status', 'The bank rejected the line. It stays in the journal, unposted, for follow-up.'],
        ['Blank', 'Last inbound status', 'No response from the bank yet. If it is still blank on the debit date, see [[T4_5|' + D.anchors['T4_5'] + ']].']]))

    X.append(h5('When a Direct Debit Fails', 'KC_FAIL'))
    X.append(concept_table(['Kind of failure', 'What you see', 'Who acts'], [
        ['The file or the customer\'s details are wrong', '**Rejected** in Last inbound status, without a reason.', 'Receipting Officer, with the Collections Officer. A system cause is the Receipting Officer\'s to investigate.'],
        ['The customer\'s account cannot pay: insufficient funds, no authority, a closed account', 'The debit is made, then the bank returns it a few days later as a reversal, a negative amount on the bank statement.', 'Collections Officer, who contacts the customer. The Receipting Officer checks the reversal reached D365.']]))
    X.append(body('A direct debit is never resubmitted only because it was rejected: the Collections Officer first confirms the customer\'s permission to reprocess it.'))

    X.append(h5('Not in This Guide', 'KC_NOT'))
    X += [bullet('Alternate names, settlement rules and ordinary customer payments: 220 Customer Payments.'),
          bullet('Reversing or transferring a customer payment posted in a manual journal: 220 Customer Payments, section 3.'),
          bullet('Excluding a disputed customer or invoice from collection: 230 Collections.', comment=C['G240-19']),
          bullet('Matching direct debits on the bank statement: 410 Bank Reconciliation.')]
    return X

def part2():
    X = [part('Part 2: How do I do it? (Direct Debit and Credit Card Payments)', 'P2')]
    # ---------- 1 ----------
    X.append(T('T1', pagebreak=False))
    X.append(h5('Description'))
    X += [body('Use this topic to set a customer up for direct debit, or change their details, once their signed direct debit agreement is on file. A customer is picked up by a direct debit run only when their **Method of payment**, **Customer bank accounts** record and '
               '**Customer eBanking details** record, with its **Payment specifications**, are complete.'),
          note('Westpac New Zealand needs a pre-notification six banking days before the first debit from a new customer bank account. Set up New Zealand customers early enough for it.')]
    X.append(h5('Responsibility'))
    X.append(bullet('Collections Officer: sets up and maintains the customer\'s direct debit details.'))
    X.append(h5('Initiation'))
    X += [bullet('A customer signs a direct debit agreement.'), bullet('A direct debit customer\'s bank details change, or they stop paying by direct debit.')]
    X.append(h5('Procedure'))
    X.append(procedure(
        ['The customer\'s signed direct debit agreement is on file.', 'The customer exists in D365.'],
        ['Collections Officer'],
        [ENTITY, MODULES,
         ('*Navigate* to the **All customers** page.', ['From the **Navigation Pane**, *select*:', '> Accounts receivable', '> Customers', '> All customers']),
         ('*Open* the **customer**.', 'Click the customer\'s **Account** link, then click **Edit**.'),
         ('*Select* the **Method of payment**.', 'On the **Payment defaults** FastTab, select the direct debit method of payment of the customer\'s bank and region, for example **DDWBCAU** (see [[KC_MOP|Methods of Payment and Bank Files]]).'),
         ('*Select* the **Payment specification**.', 'If more than one is offered, select the one for the customer\'s bank, for example **DE** for Westpac Australia.'),
         ('*Add* the customer\'s **bank account**.', ['Open **Customer bank accounts** and click **New**. Enter the details from the agreement:',
            ('nested', 'fields', [['Bank account', 'Enter a short ID for the account.'], ['BSB number', 'Enter the BSB, for Australian and New Zealand accounts.'],
                                  ['Bank account number', 'Enter the account number from the agreement.'], ['SWIFT code, IBAN', 'Enter them where the bank uses them.'],
                                  ['Currency', 'Select the currency of the account.']])]),
         ('*Add* the **Direct Debit** address purpose.', ['Only for a customer of **101A** in the United States or Singapore:',
            'On the **Addresses** FastTab, add **Direct Debit** to the **Purpose** of the customer\'s address.']),
         ('*Click* **Save**.', 'Click **Save**.'),
         ('*Navigate* to the **Customer eBanking details** page.', ['From the **Navigation Pane**, *select*:', '> Treasury Automation Suite', '> Common', '> Customer eBanking details']),
         ('*Open* the customer\'s **eBanking record**.', ['Filter the list by the customer\'s **Invoice account** and select the record.',
            ('nested', 'cases', [['The customer has a record.', 'Click **Edit**.'], ['The customer has no record.', ['Click **New**.', 'Select the customer in **Invoice account**.']]])], C['G240-07']),
         ('*Set* **Direct debit active**.', 'On the **Direct debit settings** FastTab, set **Direct debit active** to **Yes**. Leave **Inactive date** blank.'),
         ('*Click* **Payment specifications**.', 'Click **Payment specifications** on the action pane.'),
         ('*Add* the **payment specification**.', ['Click **New** and enter:', ('nested', 'fields', [
             ['Method of payment', 'Select the method set on the customer in step 5.'], ['Payment specification', 'Select the payment specification set in step 6.'],
             ['Customer bank account', 'Select the bank account added in step 7.']])]),
         ('*Click* **Update customer defaults**.', 'Click **Update customer defaults** to make this the customer\'s default, which D365 uses on the direct debit journal lines.'),
         ('*Click* **Save**.', ['Click **Save**.', ('nested', 'cases', [
             ['The customer stops paying by direct debit.', ['Set an **Inactive date** on the eBanking record instead of deleting it.', 'Change the customer\'s **Method of payment**.']],
             ['The customer\'s bank details change.', 'Add the new bank account and payment specification, then click **Update customer defaults**.']])])],
        ('complete', ['The customer is set up for direct debit and is picked up by the next run of their method of payment.']),
        lead_text='Complete these steps to maintain a customer\'s direct debit details:'))

    # ---------- 2 ----------
    X.append(T('T2'))
    X.append(h5('Description'))
    X += [body('A **direct debit run** collects the invoices due from every customer on one method of payment. The Receipting Officer creates a **DD-CPJL** journal from a payment proposal, checks and validates it, submits it for approval, and once it is approved sends its file to the bank from **Create and send direct debit**.'),
          body('Run each method of payment as its own journal: for example, New Zealand first, then Australia, then Smart Freight. You are responsible for every run in your ledgers until it is sent and followed up.')]
    X.append(h5('Responsibility'))
    X.append(bullet('Receipting Officer: creates, checks and submits the journal, follows up its approval, and sends the file.'))
    X.append(h5('Initiation'))
    X += [bullet('A scheduled run is due (see [[KC_SCHEDULE|Direct Debit Schedule]]).'), bullet('A Collections Officer requests an ad hoc direct debit by 12:00.')]
    X.append(h5('Topic Overview'))
    X.append(lead('This topic includes these steps:'))
    X.append(overview_table([
        ('T2_1', 'On **Customer payment journal**, create a **DD-CPJL** journal, run **Payment proposal** > **Create payment proposal** with the method of payment, currency and customer group filters, set the payment attributes with **Multiple change**, and click **Create payments**.', 'A DD-CPJL journal with a line for each customer due.'),
        ('T2_2', 'Remove negative and zero lines, merge duplicate customer lines and clear their marks in **Settle transactions**, then click **Validate** > **Validate direct debit** until no exceptions remain.', 'A validated journal with no exceptions.'),
        ('T2_3', 'Click **Workflow** > **Submit**, post the journal in the DD approval chat, and follow it in **Workflow** > **View history** until it is approved.', 'An approved journal, ready to send.'),
        ('T2_4', 'On **Create and send direct debit**, check the run\'s lines and total, set the **Effective date** to the debit date, then click **Begin Processing**.', 'The file Transmitted to the bank.'),
        ('T2_5', 'Optional. For an ad hoc request, create a DD-CPJL journal with the requested customer and invoice instead of a payment proposal, then check, submit and send it as above.', 'The ad hoc file Transmitted to the bank.')]))

    # 2.1
    X.append(T('T2_1'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['A scheduled run is due (see [[KC_SCHEDULE|Direct Debit Schedule]]).', 'The customers are set up for direct debit (' + link('T1') + ').'],
        ['Receipting Officer'],
        [ENTITY, MODULES,
         ('*Navigate* to the **Customer payment journal** page.', NAV_CPJ),
         ('*Click* **New**.', 'Click **New** on the action pane. D365 creates a journal batch number.'),
         ('*Select* the **Name**.', 'Select **DD-CPJL**. Direct debit journals always use this name.'),
         ('*Enter* the **Description**.', ['Enter the bank and region, *DD*, the run type and the **debit date**, not today\'s date, for example *WBC AU DD Monthly 14.11.2026*. The Approvers see this description in their approval email.',
            ('note', 'Copy the description of the previous run of the same method of payment and change the date.')]),
         ('*Click* **Lines**.', 'Click **Lines** to open the journal lines.'),
         ('*Click* **Create payment proposal**.', 'Click **Payment proposal** > **Create payment proposal**. The **Customer payment proposal** pane opens.'),
         ('*Enter* the **invoice selection**.', ['Under **Tax invoice selection criteria**:', ('nested', 'fields', [
             ['Select invoices by', 'Select **Due date**.'], ['From date', 'Leave blank.'], ['To date', 'Enter the debit date.']])]),
         ('*Click* **Filter**.', 'Under **Records to include**, click **Filter**. The query opens on the **Range** tab.'),
         ('*Enter* the **filters**.', ['Check every row; the filters keep the values of the last run, but can reset. Add a row with **Add** where one is missing:',
            ('nested', 'fields', [
                ['Customers, Method of payment', 'Select the run\'s method of payment, for example **DDWBCAU** or **DDWBCNZ**.'],
                ['Customer transactions, Method of payment', 'Select the same method of payment.'],
                ['Customers, Exclude from credit management', 'Select **No**.'],
                ['Customer transactions, Exclude from credit management', 'Select **No**.'],
                ['Customer transactions, Currency', 'Select the run\'s currency, for example **AUD** or **NZD**. Leave blank only for Singapore, where USD invoices are debited too.'],
                ['Customers, Customer group', 'Select **1001** for core customers, or the Smart Freight group for the Smart Freight run.'],
                ['Customers, Customer account', 'Leave blank.']]),
            ('img', 'proposal_params')], C['G240-17']),
         ('*Click* **OK**.', 'Click **OK** to close the query.'),
         ('*Set* **Check customer balance**.', 'Expand **Advanced parameters** and set **Check customer balance** to **Yes**, so each customer is debited once for all their invoices. Leave the other parameters as they are.', C['G240-18']),
         ('*Click* **OK**.', 'Click **OK**. The proposal lists every invoice due for the selected customers.'),
         ('*Select* all **lines**.', 'Select the check box in the header of the list to select every line.'),
         ('*Click* **Multiple change**.', 'Click **Multiple change**. Run it every time: the values do not always come through from the customer.'),
         ('*Enter* the **payment attributes**.', ['Select each check box and enter:', ('nested', 'fields', [
             ['Payment date', 'Enter the debit date.'],
             ['Method of payment', 'Select the run\'s method of payment.'],
             ['Payment specification', 'Select the payment specification offered, for example **DE** for Westpac Australia.'],
             ['Bank account', 'Select **100045BANK** for Australia, including Smart Freight, or account **46** for New Zealand.'],
             ['Payment ID', 'Leave blank.']])]),
         ('*Click* **OK**.', ['Click **OK**. D365 shows *Multiple change Operation completed*.', ('img', 'proposal_multi')]),
         ('*Click* **Create payments**.', 'Click **Create payments**. D365 creates a journal line for each customer.')],
        ('step', ['The DD-CPJL journal has a line for each customer due, with the method of payment, payment date and bank account.'], 'T2_2'),
        lead_text='Complete these steps to create the direct debit journal:'))

    # 2.2
    X.append(T('T2_2'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['The DD-CPJL journal lines are created (' + link('T2_1') + ').'],
        ['Receipting Officer'],
        [('*Review* the **Credit** column.', ['Look for negative and zero amounts: they stop the journal from posting.', ('nested', 'cases', [
             ['A line is negative.', ['Look for a debit for the same customer that it can be matched against.', 'If there is none, delete the line.']],
             ['A line is zero.', 'Delete the line.']])]),
         ('*Check* the **bank account** and **method of payment**.', 'Check that every line has the method of payment, **Offset account type** **Bank** and the run\'s bank account in **Offset account**.'),
         ('*Sort* the **Account** column.', 'Sort **Account** from A to Z, so lines for the same customer sit together.'),
         ('*Merge* each **duplicate customer**.', ['A customer can appear twice when their invoices were created in different systems (D365 and CargoWise). For each one:',
            '- Select both lines; the footer shows their total.', '- Enter the total in **Credit** on the first line.', '- Delete the second line.']),
         ('*Click* **Settle transactions**.', 'With the merged line selected, click **Settle transactions**.'),
         ('*Click* **Unmark all**.', ['Click **Unmark all**, so no invoice stays marked against the line, and close the page.', ('note', 'Check that the line\'s amount has not changed. If it has, enter the total again.')]),
         ('*Check* the **number of lines**.', 'Compare the number of customers with the previous run of the same method of payment. A difference can be a customer who opted out or was excluded; ask the Collections Officer when it is not expected.'),
         ('*Click* **Validate direct debit**.', ['Click **Validate** > **Validate direct debit**.', ('important', 'Use **Validate direct debit**, not **Simulate posting**. Simulate posting checks the journal as an ordinary payment journal and gives different errors.')]),
         ('*Review* the **result**.', ['Check the message:', ('nested', 'cases', [
             ['No errors.', 'Continue to ' + link('T2_3') + '.'],
             ['*Exception found in journal batch number*', ['Click **Exception list** on the action pane.', 'Correct each line it shows, for example clear the marks in **Settle transactions** where they do not match the line amount.', 'Close the exception list.', 'Repeat this step.']]])])],
        ('step', ['The journal is validated with no exceptions.'], 'T2_3'),
        lead_text='Complete these steps to check and validate the journal:'))

    # 2.3
    X.append(T('T2_3'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['The journal is validated with no exceptions (' + link('T2_2') + ').'],
        ['Receipting Officer'],
        [('*Return* to the **Customer payment journal** page.', 'Click the back arrow to return to the list of journals.'),
         ('*Select* the **journal**.', ['Select the journal\'s row, so it is highlighted.', ('img', 'journal_list')]),
         ('*Click* **Workflow**.', 'Click **Workflow** > **Submit**. The submit dialog opens.'),
         ('*Click* **Submit**.', 'Add a comment only for a resubmission or an issue the Approvers should know about, then click **Submit**.'),
         ('*Post* the journal in the **DD approval chat**.', 'In Teams, post the entity, the bank account and the debit date, for example *WBC AU DD Monthly 14.11.2026, bank account 45, please approve*. The Approvers act on the chat message.', None, 'offsys'),
         ('*Click* **View history**.', ['Click **Workflow** > **View history** to see who has approved.', ('nested', 'cases', [
             ['Both approvals are in.', 'Continue to ' + link('T2_4') + '.'],
             ['An approval is still missing after a couple of hours.', 'Tag the Approver who has not approved in the DD approval chat.'],
             ['The journal is rejected or returned.', ['Read the comment in the history.', 'Correct the journal (' + link('T2_2') + ').', 'Submit it again, with a comment.']]])])],
        ('step', ['The journal is approved the same day.'], 'T2_4'),
        lead_text='Complete these steps to submit the journal for approval:'))

    # 2.4
    X.append(T('T2_4'))
    X.append(important('Set the **Effective date** before you click **Begin Processing**. The file is debited on its Effective date, which does not come from the journal: a file sent with today\'s date debits customers today.', C['G240-13']))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['The journal is approved (' + link('T2_3') + ').'],
        ['Receipting Officer'],
        [ENTITY, MODULES,
         ('*Navigate* to the **Create and send direct debit** page.', NAV_CS),
         ('*Find* the **approved journal**.', 'An approved journal takes a few minutes to appear as a new **Outbound id** with **Outbound status** **Not processed**. Refresh the page until it does.'),
         ('*Select* the **row**.', 'Click the row so it is highlighted. Do not tick it yet.'),
         ('*Click* **Select/view payments**.', 'Click **Select/view payments** and check it is the run you expect: the method of payment and the number of lines.'),
         ('*Check* the **payment details**.', ['Open the payment details and add the footer with the **Sum** of the amount, then check:',
            '- The number of rows equals the number of customers in the journal.', '- The total equals the journal\'s total, in the transaction currency.',
            '- Every line has the bank account, currency, method of payment and payment date.',
            ('note', 'Do not compare the value on the previous page: it is in the accounting currency, not the transaction currency.')]),
         ('*Return* to **Create and send direct debit**.', 'Click the back arrow.'),
         ('*Enter* the **Effective date**.', ['On the row, enter the debit date in **Effective date**: the next business day when the debit date falls on a weekend.', ('img', 'cs_effective')]),
         ('*Select* the **row**.', 'Tick the row. **Next Action** shows **Create & Send**.'),
         ('*Click* **Begin Processing**.', ['Click **Begin Processing**. When D365 shows *Process complete*, **Outbound status** changes to **Transmitted**.', ('img', 'cs_transmitted')]),
         ('*Repeat* for each **file**.', 'Send one file at a time, checking each as above.')],
        ('complete', ['The direct debit file is Transmitted. Bank Fabric sends it to the bank in its next hourly batch, and the bank debits the customers on the Effective date.',
                      'Follow the file in ' + link('T4_1') + '.']),
        lead_text='Complete these steps to send the direct debit file to the bank:'))

    # 2.5
    X.append(T('T2_5'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['A Collections Officer\'s ad hoc request, received in the shared Accounts Receivable inbox by 12:00, naming the customer, the invoice and the date.'],
        ['Receipting Officer'],
        [('*Check* the **request**.', 'In the shared Accounts Receivable inbox, check the request names the customer, the invoice and the debit date, and arrived by 12:00. A later request is processed the next day.', None, 'offsys'),
         ENTITY, MODULES,
         ('*Navigate* to the **Customer payment journal** page.', NAV_CPJ),
         ('*Click* **New**.', 'Click **New**, select **DD-CPJL** in **Name**, and enter a description with *Ad hoc*, for example *WBC NZ DD Ad hoc 06.11.2026*.'),
         ('*Click* **Lines**.', 'Click **Lines** to open the journal lines.'),
         ('*Enter* the **customer** and **invoice**.', 'Add a line for the customer, select the requested invoice, and check the line\'s method of payment, payment date and bank account, as in ' + link('T2_1') + ', steps 15 to 18. Do not run a payment proposal.', C['G240-21']),
         ('*Validate* and **submit** the journal.', 'Validate the journal (' + link('T2_2') + '), then submit it and post it in the DD approval chat as an ad hoc request (' + link('T2_3') + ').'),
         ('*Send* the **file**.', 'Once it is approved, send the file with the requested date as its **Effective date** (' + link('T2_4') + ').')],
        ('complete', ['The ad hoc direct debit file is Transmitted to the bank, for the requested date.']),
        lead_text='Complete these steps to run an ad hoc direct debit:'))

    # ---------- 3 ----------
    X.append(T('T3'))
    X.append(h5('Description'))
    X.append(body('Each direct debit journal must be approved in the D365 workflow before its file can be sent. Two Approvers approve each journal. Approve it the same day it is submitted: a run approved late misses its bank batch.'))
    X.append(h5('Responsibility'))
    X.append(bullet('Approver (Group Billing and Credit Manager, Collections Manager, Senior Collections Specialist or Group Financial Controller): reviews and approves direct debit journals.'))
    X.append(h5('Initiation'))
    X.append(bullet('The email *Please approve direct debit journal*, or a request in the DD approval chat.'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['A direct debit journal is submitted and assigned to you.'],
        ['Approver'],
        [ENTITY,
         ('*Open* your **work items**.', ['On the dashboard, open **Work items assigned to me**, or *select*:', '> Common', '> Common', '> Work items']),
         ('*Click* the **work item ID**.', 'Click the ID of the direct debit journal approval to open the journal.'),
         ('*Review* the **journal**.', 'Check the description (entity, bank account and debit date), the lines and the total.'),
         ('*Select* the **action**.', ['Click **Workflow** and select:', ('nested', 'options', [
             ['Approve', 'The journal is correct.'], ['Request change', 'Return it to the Receipting Officer to correct.'], ['Reject', 'Stop the run.']])]),
         ('*Enter* a **Comment**.', 'Explain a Request change or Reject, then confirm.'),
         ('*Confirm* in the **DD approval chat**.', 'Reply in the DD approval chat once you have acted, so the Receipting Officer knows.', None, 'offsys')],
        ('complete', ['The journal is approved, or returned to the Receipting Officer with a comment.']),
        lead_text='Complete these steps to approve a direct debit journal:'))

    # ---------- 4 ----------
    X.append(T('T4'))
    X.append(h5('Description'))
    X += [body('A file is not finished when it is sent. The bank responds line by line over the following days; accepted lines post to the customers automatically and rejected lines stay in the journal. '
               'Customers\' banks can also return a debit later, as a reversal on the bank statement. The automation does not catch everything, so the Receipting Officer checks each file and the bank statement every business day, and tells the Collections Officer about every failure.')]
    X.append(h5('Responsibility'))
    X += [bullet('Receipting Officer: checks the responses and the bank statement, reverses and reports what needs it, and tells the Collections Officer about failures.'),
          bullet('Collections Officer: contacts the customer about a failed direct debit and says whether to reprocess it.')]
    X.append(h5('Initiation'))
    X += [bullet('Every business day after the bank statements load, about 8:30 for Australia, for three business days after each debit date (five for the United States).')]
    X.append(h5('Topic Overview'))
    X.append(lead('This topic includes these steps:'))
    X.append(overview_table([
        ('T4_1', 'On **Create and send direct debit**, open each recent file\'s **Line details** and check **Last inbound status**, then check the accepted customers are posted in the journal and **All customers**.', 'Every line of the file accepted and posted, or its rejected lines known.'),
        ('T4_2', 'Filter **Last inbound status** for **Rejected**, export the lines and email the Collections Officer, then reprocess or cancel each line as they say.', 'Each rejected line reprocessed or cancelled, with the Collections Officer\'s instruction.'),
        ('T4_3', 'On **Imported bank statements**, filter each direct debit bank account and statement date, and check the negative amounts for bounce-backs that did not reach D365.', 'Every bounce-back found and posted.'),
        ('T4_4', 'Optional. On **Direct debit file details**, select a posted line the bank returned and click **Reverse posted payment**, then post the reversal journal.', 'The customer\'s invoice open again.'),
        ('T4_5', 'Optional. When **Last inbound status** is still blank on the debit date, raise a D365 support ticket, or add to the existing one, with a screenshot of the file.', 'The missing response reported and followed until the journal posts.')]))

    # 4.1
    X.append(T('T4_1'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['A direct debit file was sent in the last three business days (five for the United States).', 'The day\'s bank statements have loaded, about 8:30 for Australia.'],
        ['Receipting Officer'],
        [ENTITY, MODULES,
         ('*Navigate* to the **Create and send direct debit** page.', NAV_CS),
         ('*Select* the **file**.', 'Click a white area of the file\'s row so it is highlighted, with nothing ticked. Use the method of payment and **Format ID** to find your files (see [[KC_MOP|Methods of Payment and Bank Files]]).'),
         ('*Click* **Line details**.', ['Click **Line details**, not **Select/view payments**. **Direct debit file details** shows each customer line with its **Last inbound status**.', ('img', 'file_details')]),
         ('*Review* **Last inbound status**.', ['Check each line:', ('nested', 'cases', [
             ['Every line is accepted.', 'Continue with step 7.'],
             ['A line is **Rejected**.', 'Go to ' + link('T4_2') + '.'],
             ['The status is blank on the debit date.', 'Go to ' + link('T4_5') + '.']]),
            ('note', 'An accepted line can still change to Rejected: check each file for three business days after the debit date, not counting weekends; five for the United States.')]),
         ('*Open* the **journal**.', ['In a second browser tab, open **Customer payment journal**, open the run\'s journal and click **Lines**.',
            'Once the bank has responded, only rejected lines stay in the journal; the accepted lines are posted.']),
         ('*Check* the **customers\' accounts**.', 'For the accepted customers, check the payment is posted in **All customers** > **Transactions**. Do not rely on the status alone.')],
        ('complete', ['Every line of the file is accepted and posted to the customer, or its rejected lines are known and followed up.']),
        lead_text='Complete these steps to check the bank\'s responses:'))

    # 4.2
    X.append(T('T4_2'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['A line of a direct debit file shows **Rejected** (' + link('T4_1') + ').'],
        ['Receipting Officer', 'Collections Officer'],
        [('*Filter* **Last inbound status**.', ['On **Direct debit file details**, click the **Last inbound status** column, filter for **Rejected** and click **Apply**.', ('img', 'inbound_filter')]),
         ('*Export* the **rejected lines**.', 'Export the filtered lines to Excel.'),
         ('*Email* the **Collections Officer**.', 'Send the rejected customers to the Collections Officer and ask how to proceed. The bank gives no reason: include a screenshot of each line.', None, 'offsys'),
         ('*Follow* the **instruction**.', ['Wait for the Collections Officer, who contacts the customer. Do not reprocess a direct debit only because it was rejected.', ('nested', 'cases', [
             ['The customer agrees to be debited again.', ['Resubmit the rejected line for approval and send it.', 'Or process it as an ad hoc direct debit (' + link('T2_5') + ').']],
             ['The customer will pay by EFT instead.', 'Cancel the rejected line, so the invoice is open for the customer\'s payment.'],
             ['The rejection has a system cause.', ['Investigate it.', 'Report it (' + link('T4_5') + ').']]]),
            ('action', '{{Steps to resubmit or cancel a rejected line: to be confirmed.}}', C['G240-14'])])],
        ('complete', ['Each rejected line is reprocessed or cancelled, on the Collections Officer\'s instruction.']),
        lead_text='Complete these steps to handle a rejected direct debit:'))

    # 4.3
    X.append(T('T4_3'))
    X.append(body('Bounce-backs and refunds arrive as negative amounts on the bank statement. Most reach **Process customer settlements** and reverse automatically, but not all. Check the statement of each direct debit bank account every business day, especially in the days after a run. Matching the direct debits themselves is the Bank Reconciler\'s (410 Bank Reconciliation).'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['The day\'s bank statements have loaded, about 8:30 for Australia. There is no statement for a weekend.'],
        ['Receipting Officer'],
        [ENTITY, MODULES,
         ('*Navigate* to the **Imported bank statements** page.', ['From the **Navigation Pane**, *select*:', '> Treasury Automation Suite', '> Periodic', '> Bank', '> Auto-created statements', '> Imported bank statements',
            ('note', 'Not **Imported bank transactions**, which lists the files imported.')]),
         ('*Filter* the **bank account**.', ['Set **View** to **All**, and select one direct debit bank account in **Bank account**, for example **100045BANK** for Australia. Check each account in turn.', ('img', 'bank_statements')]),
         ('*Filter* the **Bank statement date**.', 'Filter **Bank statement date** to the days you have not yet checked. A row without a **Bank statement** number, such as the opening balance, is not a statement.'),
         ('*Open* the **statement**.', ['Open the statement to see its transactions.', ('note', 'Check the statement even when **Import un-matched count** shows zero.')]),
         ('*Filter* the **Amount**.', 'Filter **Amount** to less than zero. Only negative amounts, money leaving the account, can be bounce-backs or refunds.'),
         ('*Review* each **negative amount**.', ['Read the transaction note:', ('nested', 'cases', [
             ['It names a direct debit journal (*101-* and the journal number), an invoice or a customer.', 'It is a bounce-back. Check it reached **Process customer settlements**; if not, post it (step 9).'],
             ['It says *AR refund*, with a customer code.', 'It is a refund paid by Accounts Payable. Check it against the customer\'s open transactions.'],
             ['It is intercompany (*IC*), a bank fee or a merchant fee.', 'Leave it: it is not a customer payment.'],
             ['You cannot tell.', 'Check the customer\'s open transactions for the same amount, or ask in the team chat.']])]),
         ('*Post* the **bounce-back**.', ['Post a bounce-back that did not reach Process customer settlements, and tell the Collections Officer.', ('action', '{{How to post a bounce-back by hand: to be confirmed.}}', C['G240-15'])])],
        ('complete', ['Every bounce-back and refund on the direct debit bank accounts is in D365, and the Collections Officer knows about each failed direct debit.']),
        lead_text='Complete these steps to check the bank statement for bounce-backs:'))

    # 4.4
    X.append(T('T4_4'))
    X.append(body('Use this topic when the bank returns a direct debit after it was posted to the customer. **Reverse posted payment** creates a reversal in a **CPJL** journal with method of payment **DDREV**; it is not posted automatically, so you review and post it. '
                  'A payment posted in a manual customer payment journal is reversed as in 220 Customer Payments, section 3.2.'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['A posted direct debit payment was returned by the bank, and the return is confirmed.'],
        ['Receipting Officer'],
        [ENTITY, MODULES,
         ('*Navigate* to the **Create and send direct debit** page.', NAV_CS),
         ('*Click* **Line details**.', 'Select the file that holds the payment and click **Line details**.'),
         ('*Select* the **line**.', 'Select the customer line the bank returned.'),
         ('*Click* **Reverse posted payment**.', ['Click **Reverse posted payment**. D365 creates the reversal in a **CPJL** journal, with method of payment **DDREV**.', ('action', '{{Reverse posted payment: steps from the configuration document, to be confirmed.}}', C['G240-16'])]),
         ('*Open* the **reversal journal**.', ['Open the reversal journal from the **Customer payment journal** page:'] + NAV_CPJ[1:]),
         ('*Review* the **lines**.', 'Check the customer, invoice and amount of each reversal line.'),
         ('*Click* **Post**.', 'Click **Post**. The customer\'s invoice is open again, and the Collections Officer can follow it up.')],
        ('complete', ['The returned direct debit is reversed, and the customer\'s invoice is open again.']),
        lead_text='Complete these steps to reverse a posted direct debit payment:'))

    # 4.5
    X.append(T('T4_5'))
    X.append(body('Without the bank\'s inbound file, a journal never posts. When **Last inbound status** is still blank on the debit date, report it: do not wait, and do not process the file again.'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['A direct debit file has no **Last inbound status** on its debit date (' + link('T4_1') + ').'],
        ['Receipting Officer'],
        [('*Take* a **screenshot**.', 'On **Create and send direct debit**, take a screenshot of the whole screen, showing the entity, the journal and the blank **Last inbound status**.'),
         ('*Check* for an existing **ticket**.', ['Check whether the issue is already reported, for example by asking in the team chat.', ('nested', 'cases', [
             ['A ticket exists.', ['Add a comment with the screenshot, for example *The NZD file has not come back with the inbound file*.', 'Do not raise a new ticket.']],
             ['There is no ticket.', ['[[' + SUPPORT + '|Raise a D365 support ticket]].', 'Give the entity, the journal, how you reached the page, what you expected and the screenshot.']]])], None, 'offsys'),
         ('*Follow* the **ticket**.', 'Check the file each day until the inbound file arrives and the journal posts. The issue stays yours until then.')],
        ('complete', ['The missing response is reported, and followed until the journal posts.']),
        lead_text='Complete these steps to report a missing inbound file:'))

    # ---------- 5 ----------
    X.append(T('T5'))
    X.append(h5('Description'))
    X.append(body('Customers agree to pay by credit card on a credit card agreement (CCA). Credit card payments are not yet processed in D365: they are taken in the card payment platforms, and ad hoc credit card requests follow the same 12:00 cut-off as direct debits. '
                  'This topic is a placeholder until credit cards are processed in D365.'))
    X.append(action_note('{{Credit card payments in D365: being worked on.}}', comment=C['G240-09']))
    return X

def part3():
    X = [part('Part 3: Reports (Direct Debit and Credit Card Payments)', 'P3'), h5('Overview'),
         body('This page lists the reports that give quick access to direct debit information.')]
    X.append(action_note('{{Reports used in direct debit work: to be confirmed.}}', comment=C['G240-20']))
    return X
