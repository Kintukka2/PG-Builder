"""Part 1 to Part 3 of 510 EU Sales List v0.1.

Sources: the walkthrough with the SME on 17 December 2026 (Teams recording, transcript and AI recap in ../sources/), user
story 15371 and PG ticket 17871. Screen labels are as spoken in the walkthrough, to be checked against the recording
(G510-08). Each review comment starts with its register item ID (PG-Rules 6.3), and its question number once asked.
"""
from pgparts import *

OUTLINE = [
    (3, 'Prepare the EU Sales List', 'T1'),
    (4, 'Transfer Transactions to the EU Sales List', 'T1_1'),
    (4, 'Generate the EU Sales List File', 'T1_2'),
    (3, 'Troubleshoot the EU Sales List', 'T2'),
    (4, 'Check the VAT Country Code of a Country', 'T2_1'),
    (4, 'Check the EU Classification of a Country', 'T2_2'),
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

SUPPORT = '[[ext:rId16|Raise a D365 support ticket]]'

C = {
 'G510-01': ('G510-01: Reporting types on Transfer. In the walkthrough only Item and Service were set to Yes, with "no harm in just taking everything". '
             'Confirm which reporting types the user selects, and whether triangulation, listed in user story 15371, needs another type.'),
 'G510-02': ('G510-02: Transfer and earlier periods. The date is left blank, so Transfer takes all transactions. Confirm what happens to transactions '
             'already transferred or reported in an earlier month: are they transferred again, and does the user need to do anything about them?'),
 'G510-03': ('G510-03: Transactions created before their country was mapped are not picked up, even after the mapping is added. Confirm what the user '
             'does about such a transaction so it is reported.'),
 'G510-04': ('G510-04: Correcting a mapping. The walkthrough says the Tax team can maintain the mappings or ask the BAU team. Confirm whether the Tax '
             'team user corrects the mapping in D365 (then the steps are needed) or raises a D365 support ticket.'),
 'G510-05': ('G510-05: Reporting period. Monthly was selected for November. Confirm the EU sales list for Finland is always monthly.'),
 'G510-06': ('G510-06: Responsibility and timing. Confirm the role that runs the EU sales list (named here as the Tax team), and when: '
             'user story 15371 says review, approval and submission by the 20th of the following month.'),
 'G510-07': ('G510-07: File naming convention. The walkthrough named the file "November EU sales"; the convention is for the Tax team to set.'),
 'G510-08': ('G510-08: Screen labels are as spoken in the walkthrough: the navigation path, the Transfer and Reporting fields, Country region parameter, '
             'Foreign trade parameters > Country region properties. Check each against the 17 December recording and add the screenshots.'),
}
QMAP = {'G510-01': 'Q01', 'G510-02': 'Q02', 'G510-03': 'Q03', 'G510-04': 'Q04', 'G510-05': 'Q05', 'G510-06': 'Q06'}
for _k, _q in QMAP.items(): C[_k] = '[%s] %s' % (_q, C[_k])

NAV_ESL = ['From the **Navigation Pane**, *select*:', '> Tax', '> Declarations', '> Sales tax', '> Foreign trade', '> EU sales list']
ENTITY = ('*Check* the **Entity**.', 'Confirm you are signed into the Finland legal entity, **348** (top-right). The EU sales list is run in the legal entity that reports it.')
MODULES = ('*Click* **Modules**.', 'From the left-hand **Navigation Pane**, click **Modules**.')
RESP = ['Tax team']

def part1():
    X = [part('Part 1: What do I need to know? (EU Sales List)', 'P1'),
         h4plain('High-level process', 'P1_HLP', pagebreak=False), h5('Part Description')]
    X += [body('The **EU sales list** (the recapitulative statement; *yhteenvetoilmoitus* in Finland) reports a legal entity\'s sales of goods and services to customers in other EU countries, by the customer\'s country and VAT number. '
               'It supports the review, approval and submission of the statement, and reconciliation to the VAT return.'),
          body('In D365 the Tax team **transfers** the period\'s transactions into the EU sales list, then generates the **EU sales list file** for the reporting period. The Tax team then uses the file as required; what it does with the file outside D365 is not part of this guide.'),
          body('Which transactions appear, and the country code they show, depend on two **mappings** set up when the legal entity went live. This guide also shows how to check them when a transaction is missing or a code is blank or wrong.'),
          note('The EU sales list is live for the Finland legal entity (348) only. When other European legal entities go live, the EU sales list is in the same place in D365; any differences for those countries will be added to this guide.')]
    X.append(h5('Initiation'))
    X += [bullet('A monthly reporting period has ended, and the EU sales list for that month is due.', comment=C['G510-05'])]
    X.append(h5('Stream'))
    X.append(body('The EU sales list forms part of the **Tax stream**, in the **Indirect Tax** process area.'))
    X.append(stream_table('Tax', 'Indirect Tax (EU Sales List)', ['Tax team', 'BAU Support team']))
    X.append(h5('Process'))
    X.append(body('The high-level process is as follows:'))
    X.append(process_table([
        (1, 'T1', 'Tax team', 'Each month, after the reporting period ends.', 'D365'),
        (2, 'T2', 'Tax team', 'When an expected transaction is missing from the EU sales list, or a country code is blank or wrong.', 'D365')]))

    X.append(h4plain('Roles and responsibilities', 'P1_ROLES'))
    X.append(h5('Overview'))
    X.append(body('The Tax team transfers the transactions, generates the EU sales list file and uses it. When a transaction is missing or a code is wrong, the Tax team checks the mappings, and can ask the BAU Support team for help.', comment=C['G510-06']))
    roles = ['Tax team', 'BAU Support team']
    X.append(roles_matrix(roles, [('T1', 'R '), ('T1_1', 'R '), ('T1_2', 'R '), ('T2', 'RI'), ('T2_1', 'RI'), ('T2_2', 'RI')]))
    X.append(tableinfo('*R = Responsible; I = Informed'))

    X.append(h4plain('Key concepts', 'P1_KC'))
    X.append(h5('Overview'))
    X.append(body('This section explains the **key concepts for the EU sales list**: what the transfer does, the two mappings that decide what the list shows, and why a mapping must be in place before a transaction is created.'))
    X.append(h5('Transfer and Reporting', 'KC_TRANSFER'))
    X.append(body('The EU sales list is prepared in two actions on the **EU sales list** page:'))
    X.append(concept_table(['Action', 'What it does'], [
        ['**Transfer**', 'Brings the transactions of the selected reporting types (for Finland, **Item** for goods and **Service** for services) into the EU sales list.'],
        ['**Reporting**', 'Generates the EU sales list for a reporting period, as an Excel file and a report.']]))
    X.append(h5('The Two Mappings', 'KC_MAPPINGS'))
    X.append(body('Two mappings, both under **Tax** > **Setup**, drive the EU sales list. They are set up when a legal entity goes live and are not changed for each run; most problems with the list are traced to one of them.'))
    X.append(concept_table(['Mapping', 'Where', 'What it decides'], [
        ['EU classification', '**Foreign trade parameters** > **Country region properties**', ['Whether each country is **EU** or **domestic** for the legal entity. Only transactions with a country classified as EU appear in the list.',
                                                                                            'Finland is domestic for the Finland legal entity, so domestic sales are left out.']],
        ['VAT country code', '**Sales tax** > **Country region parameter**', ['The VAT country code shown in column C of the EU sales list file, from the customer\'s country.',
                                                                                'For example, a customer in Austria (**AUT**) shows **AT**, and a customer in Germany shows **DE**.']]],
        widths=[1900, 2900, 4267]))
    X.append(important('A transaction is picked up only if its country was mapped **when the transaction was created**. Adding the mapping afterwards does not bring that transaction into a later EU sales list.', comment=C['G510-03']))
    X.append(h5('The EU Sales List File', 'KC_FILE'))
    X.append(body('Reporting produces an **Excel file**, which is the EU sales list for the period. Column C shows the VAT country code of each customer\'s country. Once the file is produced, the EU sales list in D365 is complete, and the Tax team uses the file as required.'))
    return X

def part2():
    X = [part('Part 2: How do I do it? (EU Sales List)', 'P2')]
    # ---------- 1 ----------
    X.append(T('T1', pagebreak=False))
    X.append(h5('Description'))
    X += [body('The **Prepare the EU Sales List** topic covers how the Tax team produces the EU sales list for a month in D365 F&O: transfer the transactions into the EU sales list, then generate the EU sales list file for the reporting period.')]
    X.append(h5('Responsibility'))
    X.append(bullet('Tax team: transfers the transactions, generates the EU sales list file and checks it.'))
    X.append(h5('Initiation'))
    X.append(bullet('A monthly reporting period has ended, and the EU sales list for that month is due.'))
    X.append(h5('Topic Overview'))
    X.append(lead('This topic includes these steps:'))
    X.append(overview_table([
        ('T1_1', 'On the **EU sales list** page, click **Transfer**, set **Item** and **Service** to **Yes**, leave the date blank and click **Transfer**.', 'The transactions transferred into the EU sales list, ready to report.'),
        ('T1_2', 'Click **Reporting**, select the month and **Monthly**, set **Generate file** and **Generate report** to **Yes** with a file name, click **OK**, then open the Excel file and check it.', 'The EU sales list file for the month, for the Tax team to use.')]))
    # 1.1
    X.append(T('T1_1'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['The reporting period has ended.', 'Access to the **Tax** module in D365. Your manager requests your D365 profile, which gives you the access you need.'],
        RESP,
        [ENTITY, MODULES,
         ('*Navigate* to the **EU sales list** page.', NAV_ESL, C['G510-08']),
         ('*Click* **Transfer**.', 'Click **Transfer** to bring the transactions into the EU sales list.'),
         ('*Set* **Item** to **Yes**.', 'Includes sales of goods.', C['G510-01']),
         ('*Set* **Service** to **Yes**.', 'Includes sales of services.'),
         ('*Leave* the date blank.', 'With no date, all transactions of the selected reporting types are transferred.', C['G510-02']),
         ('*Click* **Transfer**.', 'Click **Transfer** to run the transfer.')],
        ('step', ['The transactions are transferred into the EU sales list, ready to report.'], 'T1_2'),
        lead_text='Complete these steps to transfer transactions to the EU sales list:'))
    # 1.2
    X.append(T('T1_2'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['The transactions for the period are transferred ([[T1_1|' + D.anchors['T1_1'] + ']]).'],
        RESP,
        [('*Click* **Reporting**.', 'On the **EU sales list** page, click **Reporting**.'),
         ('*Enter* the reporting **parameters**.', ['Enter the parameters for the month:',
            ('nested', 'fields', [['Reporting period', 'Select the month to report, for example **November**.'],
                                  ['Period type', 'Select **Monthly**.'],
                                  ['From date and To date', 'Leave the default: the first to the last day of the month, for example 1 November to 30 November.'],
                                  ['Generate file', 'Select **Yes**.'],
                                  ['File name', ['Enter a name for the file that includes the month, for example *November EU sales*.', '{{File naming convention to be confirmed by the Tax team.}}']],
                                  ['Generate report', 'Select **Yes**, and enter a name for the report.']])], C['G510-07']),
         ('*Leave* **Records to include** and **Run in the background**.', ['Leave both sections as they are: the Finland legal entity has a low volume of transactions, so the report runs straight away.',
            ('note', 'For a large volume of transactions, use **Run in the background** to run the report as a batch job: give it a name so you can find it, and schedule it.')]),
         ('*Click* **OK**.', ['Click **OK** to generate the EU sales list.',
            ('nested', 'cases', [['The browser blocks a pop-up window and nothing is generated.', ['Allow pop-ups for D365 in the browser.', 'Click **OK** again: the parameters are kept.']],
                                 ['The Excel file is produced.', 'Continue to the next step.']])]),
         ('*Open* the **Excel file**.', 'Open the Excel file D365 produced. It is the EU sales list for the month.'),
         ('*Check* the **EU sales list**.', ['Check that the transactions you expect are listed, and that column C shows a VAT country code for each.',
            ('nested', 'cases', [['A code in column C is blank or wrong.', 'Continue to ' + link('T2_1') + '.'],
                                 ['An expected transaction is missing.', 'Continue to ' + link('T2_2') + '.'],
                                 ['The list is complete and correct.', 'The EU sales list is ready for the Tax team to use.']])])],
        ('complete', ['The EU sales list file for the month is produced and checked, for the Tax team to use as required.']),
        lead_text='Complete these steps to generate the EU sales list file:'))
    # ---------- 2 ----------
    X.append(T('T2'))
    X.append(h5('Description'))
    X += [body('The **Troubleshoot the EU Sales List** topic covers how the Tax team checks the two mappings behind the EU sales list (see [[KC_MAPPINGS|The Two Mappings]]) when a country code in the file is blank or wrong, or an expected transaction is missing. '
               'The mappings were set up when the legal entity went live; they are checked, not set up again, for each run.')]
    X.append(h5('Responsibility'))
    X += [bullet('Tax team: checks the mappings and maintains them.'),
          bullet('BAU Support team: helps the Tax team when a mapping needs to be corrected.')]
    X.append(h5('Initiation'))
    X.append(bullet('A country code in column C of the EU sales list file is blank or wrong, or an expected transaction is missing ([[T1_2|' + D.anchors['T1_2'] + ']]).'))
    X.append(h5('Topic Overview'))
    X.append(lead('This topic includes these steps:'))
    X.append(overview_table([
        ('T2_1', 'Optional. On **Tax** > **Setup** > **Sales tax** > **Country region parameter**, find the customer\'s country and check the VAT country code mapped to it.', 'The customer\'s country confirmed as mapped to the right VAT country code, or the mapping to correct.'),
        ('T2_2', 'Optional. On **Tax** > **Setup** > **Foreign trade** > **Foreign trade parameters**, open **Country region properties**, find the country and check it is classified as EU.', 'The country confirmed as EU, or the classification to correct.')]))
    # 2.1
    X.append(T('T2_1'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['A country code in column C of the EU sales list file is blank or wrong.', 'The customer\'s country.'],
        RESP,
        [ENTITY, MODULES,
         ('*Navigate* to the **Country region parameter** page.', ['From the **Navigation Pane**, *select*:', '> Tax', '> Setup', '> Sales tax', '> Country region parameter']),
         ('*Find* the customer\'s **country**.', 'Find the row for the customer\'s country, for example **AUT** for Austria.'),
         ('*Check* the **VAT country code**.', ['Check the code mapped to the country, for example **AT** for **AUT**. This is the code column C shows.',
            ('nested', 'cases', [['The country has no code, or the wrong one.', ['Correct the mapping, or ask the BAU Support team for help: ' + SUPPORT + '.', '{{Who corrects the mapping, and how, to be confirmed.}}']],
                                 ['The country has the right code.', 'Check the customer\'s country and VAT ID on the customer record.']])], C['G510-04'])],
        ('complete', ['The customer\'s country is mapped to the right VAT country code, or the correction is raised.']),
        lead_text='Complete these steps to check the VAT country code of a country:'))
    # 2.2
    X.append(T('T2_2'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['An expected transaction is missing from the EU sales list file.', 'The country of the transaction\'s customer.'],
        RESP,
        [ENTITY, MODULES,
         ('*Navigate* to the **Foreign trade parameters** page.', ['From the **Navigation Pane**, *select*:', '> Tax', '> Setup', '> Foreign trade', '> Foreign trade parameters']),
         ('*Open* **Country region properties**.', 'Open **Country region properties**, which lists each country and its classification for the legal entity.'),
         ('*Find* the **country**.', 'Find the row for the customer\'s country.'),
         ('*Check* the **classification**.', ['Check that the country is classified as **EU**. Finland is classified as domestic for the Finland legal entity.',
            ('nested', 'cases', [['The country is not classified as EU.', ['Correct the classification, or ask the BAU Support team for help: ' + SUPPORT + '.', 'Transactions created before the correction are not picked up (see [[KC_MAPPINGS|The Two Mappings]]).']],
                                 ['The country is classified as EU.', ['Check that the transaction was created after the country was classified as EU.', 'Check that it has a reporting type you transferred (' + link('T1_1') + ').']]])])],
        ('complete', ['The country is confirmed as EU, or the correction is raised.']),
        lead_text='Complete these steps to check the EU classification of a country:'))
    return X

def part3():
    X = [part('Part 3: Reports (EU Sales List)', 'P3'), h5('Overview'),
         body('This report gives quick access to the EU sales list, which this guide prepares.')]
    X += [h5('EU Sales List'), report_table(['Modules', 'Tax', 'Declarations', 'Sales tax', 'Foreign trade', 'EU sales list'],
                                            'The EU sales list for a reporting period, generated as an Excel file and a report (see ' + link('T1_2') + ').')]
    return X
