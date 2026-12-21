"""Part 1 to Part 3 of 399 Customer and Supplier Netting v1.1: the published v1.0 (August 2026, Robie Cochon;
Daniel Moreira, ADO 16343) moved onto master template release 2.4. Content is v1.0's; what changed and why is in the
validation register, section 2. Built with the 398 builder: ../../398-rcti-and-rci/build/build.py 399 "<out>.docx".
"""
from pgparts import *

PROCESS = 'Customer and Supplier Netting'
HISTORY = [('1.0', 'August 2026', 'Robie Cochon; Daniel Moreira', 'Christopher Clarke (O2C); Ghada Boulos (P2P)', 'First Version'),
           ('1.1', 'December 2026', 'Robie Cochon; Daniel Moreira', 'Christopher Clarke (O2C); Ghada Boulos (P2P)', 'Master template 2.4 (draft)')]
EXT_LINKS = {}

OUTLINE = [
    (3, 'Complete Customer and Supplier Netting', 'T1'),
    (4, 'Set Up a Netting Agreement', 'T1_1'),
    (4, 'Net Customer and Supplier Balances', 'T1_2'),
    (4, 'Print and Save Netting Advice', 'T1_3'),
    (3, 'Reverse a Netting Journal', 'T2'),
]
def preregister():
    c = [0, 0]
    for lvl, title, a in OUTLINE:
        if lvl == 3: c = [c[0] + 1, 0]; n = f'{c[0]}.'
        else: c[1] += 1; n = f'{c[0]}.{c[1]}'
        D.anchors[a] = f'{n} {title}'
TITLE = {a: t for _, t, a in OUTLINE}
LVL = {a: l for l, _, a in OUTLINE}
def T(a, pagebreak=True): return topic(LVL[a], TITLE[a], a, pagebreak)

RESP = ['AR/AP team, according to the transaction.']
ENTITY = ('*Check* the **Entity**.', 'Confirm you are signed into the correct **Legal Entity** (top-right).')
MODULES = ('*Click* **Modules**.', 'From the left-hand **Navigation Pane**, click **Modules**.')
def NAV(page):
    return (f'*Navigate* to the **{page}** page.',
            ['From the **Navigation Pane**, select:', '> Accounts receivable', '> Payments', '> Netting', '> ' + page,
             ('note', 'This guide uses the **Accounts receivable** route; this is the only difference in process between AR and AP. AP users select **Accounts payable**, then follow the same steps.')])

def part1():
    X = [part('Part 1: What do I need to know? (Customer and Supplier Netting)', 'P1'),
         h4plain('High-level process', 'P1_HLP', pagebreak=False), h5('Part Description')]
    X.append(body('Customer and supplier netting offsets open Accounts Receivable (AR) and Accounts Payable (AP) transactions for the same business partner. It reduces cash movements by settling matching balances and leaving the net balance outstanding.'))
    X.append(h5('Initiation'))
    X.append(bullet('Open balances for a business partner acting as both a customer and a supplier are identified for netting by the AR/AP team.'))
    X.append(h5('Stream'))
    X.append(stream_table('O2C / P2P', 'Customer and Supplier Netting', ['Accounts Receivable team', 'Accounts Payable team']))
    X.append(h5('Process'))
    X.append(body('The high-level process is as follows:'))
    X.append(process_table([
        (1, 'T1', 'AR/AP team', 'When customer and supplier balances need to be offset under an active agreement.', 'D365 F&O, Docentric'),
        (2, 'T2', 'AR/AP team', 'A posted netting transaction needs reversal.', 'D365 F&O')]))

    X.append(h4plain('Roles and responsibilities', 'P1_ROLES'))
    X.append(h5('Overview'))
    X.append(body('The AR or AP team performs netting according to the transactions being processed. The process is the same in both streams. This guide illustrates the **Accounts receivable** route; AP users open the same pages from **Accounts payable**.'))
    X.append(roles_matrix(['AR/AP team'], [('T1', 'R'), ('T1_1', 'R'), ('T1_2', 'R'), ('T1_3', 'R'), ('T2', 'R')]))
    X.append(tableinfo('*R = Responsible'))

    X.append(h4plain('Key concepts', 'P1_KC'))
    X.append(h5('Overview'))
    X.append(body('Netting agreements link customer and supplier accounts and define how their open balances are offset.'))
    X.append(h5('Netting concepts', 'KC_TERMS'))
    X.append(concept_table(['Term', 'Description'], [
        ['Customer/vendor netting', 'Offsetting open AR and AP transactions for a business partner that is both a customer and a vendor. Only the net balance remains outstanding.'],
        ['Netting agreement', 'Links customer and vendor accounts for the same partner and defines journal settings, clearing account, participating legal entities and effective dates.'],
        ['NTJL', 'The journal name used for customer/vendor netting.'],
        ['110004', 'The agreed clearing account for netting transactions.'],
        ['Netting total', 'Estimated netting amounts and remaining balances calculated in accounting and reporting currency.'],
        ['Netting advice', 'Output showing the customer and vendor details, netted transactions and netting amount.'],
        ['Netting history', 'Lists posted and reversed netting journals. Use it to generate advice or reverse a posted journal.']]))
    return X

def part2():
    X = [part('Part 2: How do I do it? (Customer and Supplier Netting)', 'P2')]
    # ---------- 1 ----------
    X.append(T('T1', pagebreak=False))
    X.append(h5('Description'))
    X.append(body('Customer and supplier netting offsets the open AR and AP transactions of a business partner that is both a customer and a supplier. A **netting agreement** links the customer and vendor accounts; '
                  'the AR/AP team then selects open customer and supplier invoices under the active agreement and posts a **netting journal**, leaving only the net balance outstanding. Netting advice can be printed and saved for reference.'))
    X.append(h5('Responsibility'))
    X.append(bullet('AR/AP team, according to the transactions being processed.'))
    X.append(h5('Initiation'))
    X.append(bullet('Customer and supplier balances need to be offset under an active agreement.'))
    X.append(h5('Topic Overview'))
    X.append(lead('This topic includes these steps:'))
    X.append(overview_table([
        ('T1_1', 'On the **Netting agreements** page, click **New**, enter the agreement details (name, description, journal name **NTJL**, clearing account **110004**), add a **Parties** line with the legal entity, customer and vendor accounts and start date, then click **Save** and **Activate**.', 'An active netting agreement for the business partner.'),
        ('T1_2', 'On **Customer and supplier balance netting**, select the agreement, click **Create netting**, mark the customer and supplier invoices to net with **Mark selected**, check the **Netting posting date** and **Netting total**, then click **Post**.', 'A posted netting journal, with the selected balances netted.'),
        ('T1_3', 'Optional. On **Customer and supplier balance netting**, select the agreement, open **Netting history**, select the journal, click **Print netting advice**, check the destination is Docentric **Screen**, click **OK** and save a copy if required.', 'Netting advice generated with Docentric Screen, and a copy saved if required.')]))

    # 1.1
    X.append(T('T1_1'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['A customer and vendor representing the same business partner need a netting agreement before their balances can be netted.', 'The customer and vendor accounts representing the same business partner are known.',
         'The **NTJL** journal name and clearing account **110004** are available for the netting agreement.', 'Applicable financial dimensions are known before the agreement is saved.'],
        RESP,
        [ENTITY, MODULES, NAV('Netting agreements'),
         ('*Click* **New**.', 'Use the command at the top of the **Netting agreement** page. A new agreement is displayed.'),
         ('*Enter* the **agreement details**.', ['Complete these fields:',
            ('nested', 'fields', [['Name', 'A name that clearly identifies the netting agreement.'], ['Description', 'Describe the subject of the netting agreement.'],
                                  ['Journal name', 'Select **NTJL**, the journal name provided for netting.'],
                                  ['Account', ['Enter **110004**, the agreed netting clearing account.', 'Complete applicable financial dimensions using the standard account-entry requirements.']]])]),
         ('*Click* **Add line**.', 'Add a row in the **Parties** section.'),
         ('*Enter* the **party details**.', ['In the **Parties** row, complete these fields:',
            ('nested', 'fields', [['Legal entity', 'Use the legal-entity fields for the netting transaction. The current deployment uses **101A**.'],
                                  ['Customer account', 'The customer account for the business partner.'], ['Vendor account', 'The vendor account representing the same business partner.'],
                                  ['Start date', 'The date on which netting starts for the agreement.'], ['To date', 'Leave it blank.']])]),
         ('*Review* the **agreement details**.', 'Check the name, description, journal, clearing account, parties and dates before saving. Required prerequisites and fields must be complete.'),
         ('*Click* **Save**.', 'Save the agreement.'),
         ('*Click* **Activate**.', 'Use the header command to make the saved agreement active for netting transactions.')],
        ('step', ['The agreement is saved and activated for netting transactions.'], 'T1_2'),
        lead_text='Complete these steps to set up a netting agreement:'))

    # 1.2
    X.append(T('T1_2'))
    X.append(h5('Procedure'))
    X.append(body('The AR/AP team selects the transactions appropriate for the customer/vendor. Open current and prior invoices may be included. Review **Netting total** to check that the selected invoices are offset as intended. Approval is not required to post netting transactions.'))
    X.append(procedure(
        ['A netting agreement has been set up and activated.', 'Open customer and supplier invoices are available for selection.'],
        RESP,
        [ENTITY, MODULES, NAV('Customer and supplier balance netting'),
         ('*Select* the **Netting agreement**.', 'Choose the relevant active agreement from the list.'),
         ('*Click* **Create netting**.', 'The **Create netting** page opens with information from the selected agreement.'),
         ('*Review* the **customer invoices**.', 'Review open customer transactions. The AR/AP team determines which current and prior invoices are to be netted.'),
         ('*Select* a **customer invoice**.', 'Select an invoice intended for netting in **Open customer invoices**. This selection step applies to each customer invoice to be included.'),
         ('*Click* **Mark selected**.', 'Use the command above **Open customer invoices** to mark the selected customer transactions.'),
         ('*Review* the **supplier invoices**.', 'Review open supplier transactions and identify those to offset against the selected customer invoices.'),
         ('*Select* a **supplier invoice**.', 'Select an invoice intended for netting in **Open supplier invoices**. This selection step applies to each supplier invoice to be included.'),
         ('*Click* **Mark selected**.', 'Use the command above **Open supplier invoices** to mark the selected supplier transactions.'),
         ('*Check* the **Netting posting date**.', 'The system defaults to today\'s date. Retain this date for posting.'),
         ('*Set* **Print netting advice**.', 'Optional: select **Yes** to print advice, or **No** to proceed without it. Advice may be saved for reference and is not required to be sent to the customer. Use Docentric **Screen** for correctly formatted output.'),
         ('*Review* the **Netting total**.', 'Check that the selected invoices are offset as intended. Review estimated netting amounts and remaining customer and supplier balances in accounting and reporting currency.'),
         ('*Click* **Post**.', 'Post the selected netting transactions to create the netting journal. Review and resolve any system errors before proceeding.')],
        ('step', ['A posted netting journal is created and the selected balances are netted.'], 'T1_3'),
        lead_text='Complete these steps to net customer and supplier balances:'))

    # 1.3
    X.append(T('T1_3'))
    X.append(h5('Procedure'))
    X.append(body('Generate netting advice from **Netting history** using Docentric **Screen** to preserve the correct formatting. Save a copy for future reference if required; sending it to the customer is not required.'))
    X.append(procedure(
        ['Netting advice is required for a journal.', 'The relevant agreement and netting journal are available in **Netting history**.'],
        RESP,
        [ENTITY, MODULES, NAV('Customer and supplier balance netting'),
         ('*Select* the **Netting agreement**.', 'Choose the agreement associated with the journal.'),
         ('*Click* **Netting history**.', 'The history lists posted and reversed netting journals.'),
         ('*Select* the **journal**.', 'Choose the journal for which the netting advice is required.'),
         ('*Click* **Print netting advice**.', 'The **Print netting advice** window is displayed.'),
         ('*Check* the **Destination**.', ['Use Docentric **Screen** to preserve the advice formatting.',
            ('nested', 'cases', [['The destination is already Docentric **Screen**.', 'Continue to the next step.'],
                                 ['The destination is not Docentric **Screen**.', ['Click **Change**.', 'Click **Show Docentric destinations**, when Docentric destinations are not already shown.', 'Select **Screen**.', 'Apply the destination with the standard print settings controls; the path depends on your default setup.']]])]),
         ('*Click* **OK**.', 'Generate the report after Docentric **Screen** is selected.'),
         ('*Save* the **netting advice**.', 'Optional: use the standard report-viewer save or download controls to retain a copy for future reference.')],
        ('complete', ['Netting advice is generated using Docentric Screen. A copy may be saved for future reference.']),
        lead_text='Complete these steps to print and save netting advice:'))

    # ---------- 2 ----------
    X.append(T('T2'))
    X.append(h5('Description'))
    X.append(body('Select a posted netting journal in **Netting history** and reverse it using **Reverse netting**. A **Reversed** status confirms completion.'))
    X.append(h5('Responsibility'))
    X.append(bullet('AR/AP team, according to the transactions being processed.'))
    X.append(h5('Initiation'))
    X.append(bullet('A posted netting transaction needs to be reversed.'))
    X.append(important('Reversals should only occur within the same accounting period as the original posting, and only while that period remains open.'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['The target journal has been posted and is available in **Netting history**.', 'The reversal falls within the original accounting period and that period remains open.'],
        RESP,
        [ENTITY, MODULES, NAV('Customer and supplier balance netting'),
         ('*Select* the **Netting agreement**.', 'Choose the agreement associated with the posted netting journal.'),
         ('*Click* **Netting history**.', 'The history lists posted and reversed netting journals.'),
         ('*Select* the **journal**.', 'Choose the posted journal that needs reversal.'),
         ('*Click* **Reverse netting**.', 'The **Reverse transactions** pane is displayed.'),
         ('*Set* **Use existing dates for reversal**.', 'Use **Yes** to retain the original dates, or **No** to enter a new date. In either case, reversal must be within the original accounting period while it remains open.'),
         ('*Enter* the **Reversal date**.', 'When a new date is used, enter a date within the same accounting period as the original posting. That period must remain open.'),
         ('*Click* **Reverse**.', 'Reverse the posted netting journal.'),
         ('*Confirm* the **Status**.', 'The journal status should display **Reversed** in **Netting history**.')],
        ('complete', ['The journal is now reversed and the status displays **Reversed** in **Netting history**.']),
        lead_text='Complete these steps to reverse a netting journal:'))
    return X

def part3():
    return [part('Part 3: Reports (Customer and Supplier Netting)', 'P3'), h5('Overview'),
            body('There are no additional reports related to the core Customer and Supplier Netting process.')]
