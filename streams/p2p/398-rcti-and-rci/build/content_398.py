"""Part 1 to Part 3 of 398 RCTI and RCI v1.1: the published v1.0 (July 2026, Robie Cochon; Daniel Moreira, ADO 15690)
moved onto master template release 2.4. Content is v1.0's; what changed and why is in the validation register,
section 2. Each review comment starts with its register item ID (PG-Rules 6.3).
"""
from pgparts import *

PROCESS = 'RCTI and RCI'
HISTORY = [('1.0', 'July 2026', 'Robie Cochon; Daniel Moreira', 'Christopher Clarke (O2C); Ghada Boulos (P2P)', 'First Version'),
           ('1.1', 'December 2026', 'Robie Cochon; Daniel Moreira', 'Christopher Clarke (O2C); Ghada Boulos (P2P)', 'Master template 2.4 (draft)')]
EXT_LINKS = {'rIdVIJR1': 'https://wisetechglobal.sharepoint.com/:x:/r/sites/Atlas/Training/D365%20Templates/D365%20AMCS%20VIJR%20Journal%20RCTI%20RCI%20v2.xlsx?d=wbff3d56caa3541659c821611729c57c6&csf=1&web=1&e=JASQOb'}
VIJR = 'ext:rIdVIJR1'
SUPPORT = '[[ext:rId16|Raise a D365 support ticket]]'
HELP = 'If you need help, ' + SUPPORT + ' with the BAU Support team.'

OUTLINE = [
    (3, 'RCTI / RCI Core Process', 'T1'),
    (4, 'Prepare and Hand Off the VIJR Workbook', 'T1_1'),
    (4, 'Upload and Submit the VIJR Journal', 'T1_2'),
    (4, 'Approve the VIJR Journal', 'T1_3'),
    (4, 'Post the Approved VIJR Journal', 'T1_4'),
    (4, 'Review and Send Customs Pilot Invoices', 'T1_5'),
    (3, 'Reverse a Posted VIJR Journal', 'T2'),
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

C = {
 'G398-01': ('G398-01: Two VIJR templates are in the D365 Templates library (Robie Cochon, 28 September 2026). This link opens '
             'D365 AMCS VIJR Journal RCTI RCI v2.xlsx. Confirm it is the current template, and whether the other is retired.'),
 'G398-02': ('G398-02: Who reverses a posted VIJR journal. v1.0 says any user with access to the journal (Responsibility and the '
             'Process table) and, in PROCESS START, the Accounts Payable team. Confirm which applies.'),
}

ENTITY = ('*Check* the **Entity**.', 'The signed-in legal entity must be the entity containing the required journal.')
MODULES = ('*Click* **Modules**.', 'From the left-hand **Navigation Pane**, click **Modules**.')
NAV = lambda *path: ['From the **Navigation Pane**, select:'] + ['> ' + x for x in path]
TAXJ = ('*Navigate* to the **Tax invoice journal** page.', NAV('Accounts payable', 'Invoices', 'Tax invoice journal'))

def part1():
    X = [part('Part 1: What do I need to know? (RCTI and RCI)', 'P1'),
         h4plain('High-level process', 'P1_HLP', pagebreak=False), h5('Part Description')]
    X.append(body('Raise recipient-created invoices for self-billing arrangements using the **VIJR** tax invoice journal. AR prepares the workbook, AP uploads it, AR approves the journal and AP posts it. '
                  '**Customs Pilot** invoices are sent from D365; **Data Service Agreement (DSA)** invoices are issued in CW1 and require AR customer/supplier netting (399 Customer and Supplier Netting).'))
    X.append(h5('Initiation'))
    X.append(bullet('A self-billing arrangement requires an RCTI or RCI transaction to be raised through D365.'))
    X.append(h5('Stream'))
    X.append(stream_table('O2C / P2P', 'RCTI / RCI self-billing', ['Accounts Receivable team', 'Accounts Payable team']))
    X.append(h5('Process'))
    X.append(body('The high-level process is as follows:'))
    X.append(process_table([
        ('1', 'T1', 'Accounts Receivable, Accounts Payable', 'A self-billing arrangement requires an RCTI or RCI transaction.', 'D365, Excel'),
        ('1.1', 'T1_1', 'Accounts Receivable', 'A self-billing transaction is required.', 'Excel, SharePoint, email'),
        ('1.2', 'T1_2', 'Accounts Payable', 'The workbook is received.', 'D365'),
        ('1.3', 'T1_3', 'Accounts Receivable', 'The approval request is received.', 'D365, email'),
        ('1.4', 'T1_4', 'Accounts Payable', 'AR approval is received.', 'D365'),
        ('1.5', 'T1_5', 'Accounts Payable', 'A Customs Pilot invoice is posted (Customs Pilot only).', 'D365'),
        ('2', 'T2', 'Users with journal access; no additional reversal approval', 'A posted error is identified.', 'D365')]))

    X.append(h4plain('Roles and responsibilities', 'P1_ROLES'))
    X.append(h5('Overview'))
    X.append(body('AR prepares the workbook and approves the VIJR journal. AP uploads, submits and posts it. Approval and rejection notifications are manual; tax invoice journals do not use an approval workflow.'))
    X.append(roles_matrix(['Accounts Receivable team', 'Accounts Payable team'],
                          [('T1', 'RR'), ('T1_1', 'R '), ('T1_2', ' R'), ('T1_3', 'R '), ('T1_4', ' R'), ('T1_5', ' R'), ('T2', ' R')]))
    X.append(tableinfo('*R = Responsible'))

    X.append(h4plain('Key concepts', 'P1_KC'))
    X.append(h5('Overview'))
    X.append(body('**RCTI** applies to GST-registered vendors; **RCI** applies to vendors not registered for GST. The following concepts and prerequisites apply to this self-billing process.'))
    X.append(h5('Journal and invoice concepts', 'KC_TERMS'))
    X.append(concept_table(['Term', 'Description'], [
        ['RCTI', 'Recipient Created Tax Invoice. The buyer creates the invoice on behalf of the vendor under the self-billing arrangement.'],
        ['RCI', 'Recipient Created Invoice. Used for vendors not registered for GST.'],
        ['VIJR', 'The tax invoice journal name used for this process. Access and approval controls assign preparation, upload and posting, and approval, to the relevant teams.'],
        ['AMCS template', 'The workbook supports single and bulk VIJR transactions. Its sheets are **Template Guide** and **Vendor Invoice RCTI**.'],
        ['Customs Pilot (Type 1)', 'Vendor group **97**. No netting function in this process. The invoice is sent from D365.'],
        ['Data Service Agreement (DSA) (Type 2)', 'Vendor group **96**. AR issues the invoice in CW1. Skip D365 invoice sending and perform customer/supplier netting under 399 Customer and Supplier Netting.']]))
    X.append(h5('Vendor master prerequisites', 'KC_VENDOR'))
    X.append(body('Business process owners: the O2C business process owner and the P2P business process owner. Refer to 300 Vendor Onboarding and Maintenance for vendor setup and 399 Customer and Supplier Netting for DSA netting.'))
    X.append(concept_table(['Condition', 'Required configuration'], [
        ['Vendor group', '**97** for Customs Pilot; **96** for DSA.'],
        ['GST registration flag', '**Yes** for a GST-registered vendor: RCTI. **No** for a vendor not registered for GST: RCI. Apply this distinction to both Customs Pilot (group 97) and DSA (group 96).'],
        ['Government country code', '**Australia** for both RCTI and RCI, for both vendor types.'],
        ['Vendor number', 'Aligned with the CW1 vendor code.']]))
    X.append(h5('VIJR workbook', 'KC_WORKBOOK'))
    X.append(body('Download the VIJR template, [[' + VIJR + '|D365 AMCS VIJR Journal RCTI RCI]], from the D365 Templates location. Follow **Template Guide** for mandatory and conditional fields, company applicability, accounts, dimensions, tax codes, invoice numbering and grouping, and dates. '
                  'Populate **Vendor Invoice RCTI** with the transaction data. Use the revised template with sample transaction rows removed. Excel or CSV is accepted for import.'))
    return X

def part2():
    X = [part('Part 2: How do I do it? (RCTI and RCI)', 'P2')]
    # ---------- 1 ----------
    X.append(T('T1', pagebreak=False))
    X.append(h5('Description'))
    X.append(body('The core process raises a recipient-created invoice through the **VIJR** tax invoice journal. AR prepares the workbook and hands it to AP; AP uploads it through AMCS, validates the journal and submits it for approval; '
                  'AR approves it; AP posts it. For **Customs Pilot** vendors, AP then reviews the generated invoice and sends it from D365. **DSA** invoices are issued in CW1 by AR and skip the D365 sending step.'))
    X.append(h5('Responsibility'))
    X += [bullet('Accounts Receivable team: prepares and hands off the VIJR workbook, and approves the VIJR journal.'),
          bullet('Accounts Payable team: uploads, submits and posts the journal, and sends Customs Pilot invoices.')]
    X.append(h5('Initiation'))
    X.append(bullet('A self-billing arrangement requires an RCTI or RCI transaction to be raised through D365.'))
    X.append(h5('Topic Overview'))
    X.append(lead('This topic includes these steps:'))
    X.append(overview_table([
        ('T1_1', 'AR opens the VIJR template, populates **Vendor Invoice RCTI** following **Template Guide**, reviews the data against the supporting documents, saves the file as Excel or CSV and emails it with the supporting information to AP.', 'The completed workbook with AP, ready for upload.'),
        ('T1_2', 'AP imports the workbook through **Avantiico Multi Company Solution** > **Import GL file**, transfers it from **Ledger journal imports**, opens the journal in **Tax invoice journal**, runs **Validate** > **Simulate posting**, adds the supporting files in **Attachments**, clicks **Ready to submit** and emails the AR approver.', 'The journal locked and ready for AR approval; the AR approver has the journal batch number.'),
        ('T1_3', 'AR opens the journal in **Tax invoice journal**, reviews amounts, vendor, accounts, dimensions and description, then under **Approval** selects **Approve**, **Request change** or **Reject**, and notifies AP.', 'The journal approved and AP notified to post, or returned to AP for amendment or resubmission.'),
        ('T1_4', 'AP opens the approved journal in **Tax invoice journal**, clicks **Post**, checks the result and reviews the details in **Voucher**.', 'The VIJR journal posted, with voucher details available.'),
        ('T1_5', 'Customs Pilot only. AP opens the posted journal from the **Vendor tax invoice entry** workspace, reviews the **Original preview** of the invoice, then sends it through **Preview/Print** to the vendor recipient and checks the email banner.', 'The invoice sent to the configured vendor recipient.')]))

    # 1.1 off-system
    X.append(T('T1_1'))
    X.append(offsys('the VIJR template, in Excel or CSV, and email'))
    X.append(h5('Description'))
    X.append(body('Prepare the RCTI/RCI journal data and provide AP with the completed workbook and supporting information for D365 upload.'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['The self-billing transaction information and supporting documents are available.', 'Vendor master configuration meets the [[KC_VENDOR|Vendor master prerequisites]] in Part 1.'],
        ['Accounts Receivable team'],
        [('*Open* the **VIJR template**.', 'Download [[' + VIJR + '|D365 AMCS VIJR Journal RCTI RCI]] and follow its guidance (**Template Guide**).', C['G398-01']),
         ('*Populate* the **transaction data**.', 'Enter the transactions in **Vendor Invoice RCTI**, using the revised template with sample transaction rows removed. Do not treat example values as transaction defaults.'),
         ('*Review* the **data**.', ['Check the workbook before saving it:', '- Legal-entity assignments.', '- Vendor accounts.', '- Amounts against supporting documents.', '- Relevant dates against supporting documents.', '- All required fields are complete.']),
         ('*Save* the **workbook**.', 'Save the completed file as Excel or CSV and close it.'),
         ('*Email* the **workbook** to AP.', 'Email the completed file and supporting information to AP.')],
        ('step', ['AP receives the completed workbook and uploads it.'], 'T1_2'),
        lead_text='Complete these steps to prepare and hand off the VIJR workbook:'))

    # 1.2
    X.append(T('T1_2'))
    X.append(h5('Procedure'))
    X.append(body('Use the configured AMCS import settings. For upload or validation errors, review the system message, troubleshoot and resolve the issue, then retry or revalidate as appropriate. ' + HELP))
    X.append(procedure(
        ['The completed VIJR AMCS workbook and supporting information have been received from AR.', 'The workbook uses the current VIJR AMCS template and the required fields are complete.', 'Supporting files are available for attachment to the journal.'],
        ['Accounts Payable team with VIJR upload access. The Accounts Receivable team approves the journal before AP posts it.'],
        [('*Check* the **Entity**.', 'AMCS upload can be initiated from any signed-in entity. Use the configured import process.'),
         MODULES,
         ('*Navigate* to **Import GL file**.', NAV('Avantiico Multi Company Solution', 'Ledger journal', 'Import', 'Import GL file')),
         ('*Select* the **Name**.', 'Select **VIJR** in the **Import GL file** pane.'),
         ('*Enter* the **Description**.', 'Use a description identifying the journal being uploaded.'),
         ('*Click* **Select file**.', 'This control is beside **Select file for upload**.'),
         ('*Select* the completed **workbook**.', 'Use the completed Excel or CSV file received from AR. Retain the configured import settings.'),
         ('*Click* **OK**.', 'The system processes the upload and performs initial validation.'),
         ('*Check* the **upload result**.', 'Review the success or error message. Use the **Notification** bell for system messages. Troubleshoot and resolve errors before retrying the upload; do not transfer an unsuccessful upload. ' + HELP),
         ('*Navigate* to the **Ledger journal imports** page.', NAV('Modules', 'Avantiico Multi Company Solution', 'Ledger journal', 'Inquiries', 'Ledger journal imports')),
         ('*Select* the uploaded **journal**.', 'Identify the intended import using its **Created by** value or the newest transaction. Check that the upload has completed successfully and the status is **Lines Checked**.'),
         ('*Click* **Functions**.', 'Use the command on the main toolbar.'),
         ('*Click* **Transfer**.', 'The **Transfer** pane opens.'),
         ('*Click* **Yes to all**.', 'Select the entries in the transfer list for the intended upload.'),
         ('*Click* **OK**.', 'The transfer creates journal entries in D365.'),
         ('*Confirm* the **transfer result**.', 'Confirm that **Operation completed** is displayed.'),
         ('*Navigate* to the **Tax invoice journal** page.', NAV('Modules', 'Accounts payable', 'Invoices', 'Tax invoice journal')),
         ('*Click* the **Journal batch number**.', 'Identify the created VIJR journal, using **Show user-created only** or the journal name as optional filters, and open it.'),
         ('*Review* the populated **journal fields**.', 'Compare transferred fields with the completed file and **Template Guide** requirements, including company, account, dimension, tax, date and amount information.'),
         ('*Click* **Validate**.', 'Use the main toolbar.'),
         ('*Click* **Simulate posting**.', 'The system validates the journal.'),
         ('*Check* the **validation result**.', 'Check for validation errors. Troubleshoot and resolve any issues, then repeat validation before submitting for approval. ' + HELP + ' AR approval remains required before AP posts.'),
         ('*Click* **Attachments**.', 'Use the standard attachment functionality to add supporting Excel, CSV or PDF files to the journal.'),
         ('*Click* **New**.', 'Open the attachment type choices.'),
         ('*Select* **File**.', 'Use **File** for supporting Excel, CSV or PDF documents.'),
         ('*Click* **Browse**.', 'Find the supporting document in the **Upload document** page.'),
         ('*Select* the supporting **file**.', 'The selected document uploads and appears in the attachments pane.'),
         ('*Review* the **attachment preview**.', 'Confirm that the correct supporting document was added to the journal. The paperclip displays a count when attachments exist.'),
         ('*Click* **Ready to submit**.', 'On the journal toolbar. The journal becomes locked for editing while awaiting approval.'),
         ('*Email* the **AR approver**.', 'Include the **Journal batch number** and advise that the journal is ready for approval. Tax invoice journals do not use an approval workflow; notification is manual.', None, 'offsys')],
        ('step', ['The journal is ready for AR approval and locked for editing.', 'The AR approver has been notified with the journal batch number.', 'AR team:'], 'T1_3'),
        lead_text='Complete these steps to upload and submit the VIJR journal:'))

    # 1.3
    X.append(T('T1_3'))
    X.append(h5('Procedure'))
    X.append(body('Review the journal and approve valid entries before AP posts them. Use **Request change** when the journal is generally valid but requires amendment before approval. Use **Reject** when the journal should not proceed and requires complete resubmission or recreation. Either choice unlocks the journal for correction and resubmission. The Accounts Payable team retains responsibility for posting.'))
    X.append(procedure(
        ['AP has submitted the VIJR journal and manually provided the journal batch number to AR.', 'The journal is locked for editing and ready for AR review.', 'Supporting contract and transaction information is available for review.',
         'The approver knows whether to approve, request change or reject based on the review outcome.'],
        ['Accounts Receivable team with VIJR approval access.'],
        [ENTITY, MODULES, TAXJ,
         ('*Click* the **Journal batch number**.', 'Find the journal with the **Journal batch number** supplied by AP, or with the available filters, and open the journal voucher page.'),
         ('*Review* the **Debit Amounts**.', 'Compare with the supporting information.'),
         ('*Review* the **Credit Amounts**.', 'Compare with the supporting information.'),
         ('*Review* the **Vendor Details**.', 'Check alignment with the contract.'),
         ('*Review* the **Accounts**.', 'Check that the correct accounts are used.'),
         ('*Review* the **Financial Dimensions**.', 'Check that the correct dimensions are used.'),
         ('*Review* the **Description**.', 'Check that the description clearly explains the transaction.'),
         ('*Review* compliance with **approval rules**.', 'Use the company policies and approval rules applicable to this journal.'),
         ('*Click* **Approval**.', ['Do what fits the review outcome:',
            ('nested', 'cases', [['The journal passes the review checks.', ['Click **Approve**.', 'Manually advise the AP preparer that the journal is approved and ready to post.', 'Continue to ' + link('T1_4') + '.']],
                                 ['The journal is generally valid but needs amendment.', ['Select **Request change** and confirm the selection.', 'Confirm the journal is unlocked.', 'Notify the AP preparer, with detailed feedback and the required amendments.']],
                                 ['The journal should not proceed.', ['Select **Reject** and confirm the selection.', 'Confirm the journal is unlocked.', 'Notify the AP preparer, with the reason for rejection.']]]),
            'AP corrects or recreates a returned journal as appropriate, then repeats ' + link('T1_2') + ' from the applicable stage for AR approval.'])],
        ('step', ['AR has either approved the journal and notified AP to post, or returned the journal for amendment or resubmission. Journals returned through **Request change** or **Reject** must be resubmitted and approved before posting.', 'AP team:'], 'T1_4'),
        lead_text='Complete these steps to approve the VIJR journal:'))

    # 1.4
    X.append(T('T1_4'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['AR approval has been obtained and communicated to AP.', 'The approved journal batch number is available.', 'The journal remains approved and ready for posting.'],
        ['Accounts Payable team users authorized to post VIJR journals.'],
        [ENTITY, MODULES, TAXJ,
         ('*Click* the **Journal batch number**.', 'Find the journal with the batch number in AR\'s approval notification, and open it.'),
         ('*Click* **Post**.', 'Post only after AR approval and notification.'),
         ('*Review* the **posting result**.', 'Confirm successful processing. Review and resolve any system errors before proceeding. ' + HELP),
         ('*Click* **Voucher**.', 'Open the posted journal details.'),
         ('*Review* the **voucher details**.', 'Inspect the posted voucher. **Transaction origin** and **Audit trail** are optional further inquiry options.')],
        ('step', ['The VIJR journal is posted and voucher details are available.',
                  'For Customs Pilot vendors, continue with invoice review and sending. For DSA vendors, D365 invoice sending is not required; AR handles customer/supplier netting under 399 Customer and Supplier Netting.', 'AP team, Customs Pilot vendors:'], 'T1_5'),
        lead_text='Complete these steps to post the approved VIJR journal:'))

    # 1.5
    X.append(T('T1_5'))
    X.append(h5('Procedure'))
    X.append(body('For Type 1 **Customs Pilot** vendors only. Type 2 **DSA** invoices are already issued in CW1 by AR and skip this D365 sending activity. Invoices are emailed to the vendor using the recipient configured in standard vendor setup.'))
    X.append(procedure(
        ['The VIJR invoice journal has been posted successfully.', 'The posted invoice is for a Type 1 Customs Pilot vendor.', 'The vendor recipient is configured in vendor setup for print management email delivery.'],
        ['Accounts Payable team: the AP preparer sends the invoice after approval and posting.'],
        [ENTITY, MODULES,
         ('*Navigate* to the **Tax invoice journal** page.', NAV('Accounts payable', 'Workspaces', 'Vendor tax invoice entry', 'Tax invoice journal')),
         ('*Select* the posted **invoice journal**.', 'Find it with the available filters, such as **Voucher** containing VIJR, posting date, or the **Created** field to identify the preparer, and select its transaction line.'),
         ('*Click* **Preview/Print**.', 'Open the invoice output options.'),
         ('*Select* **Original preview**.', 'The generated invoice opens in PDF format.'),
         ('*Review* the **Invoice Type**.', 'Confirm **RCTI** for a GST-registered vendor or **RCI** for a vendor not registered for GST.'),
         ('*Review* the **Vendor Details**.', 'Check that the invoice identifies the correct vendor.'),
         ('*Review* the **Invoice Amounts**.', 'Check that the amounts are correct.'),
         ('*Review* the **GST Treatment**.', ['Check GST treatment against the vendor\'s registration and supporting information.',
            ('important', 'Do not send an incorrect invoice. Use ' + link('T2') + ' where applicable, then correct and resubmit the journal for approval and posting. Escalate unresolved issues: ' + SUPPORT + '.')]),
         ('*Click* **Preview/Print**.', 'Use the posted invoice journal\'s output options after reviewing the preview.'),
         ('*Send* the **Invoice**.', 'Use configured print management to email the invoice to the vendor recipient maintained in vendor setup.'),
         ('*Confirm* the **Email Notification**.', 'The blue banner indicates whether the email was sent successfully. For a failed send, ' + SUPPORT + '.')],
        ('complete', ['The success banner confirms that the invoice was sent to the configured vendor recipient.']),
        lead_text='Complete these steps to review and send a Customs Pilot invoice:'))

    # ---------- 2 ----------
    X.append(T('T2'))
    X.append(note('This topic is an exception process. Use it only when a posted VIJR journal contains an error that must be corrected through reversal before the corrected journal is recreated, approved and posted.'))
    X.append(h5('Description'))
    X.append(body('Reverse a posted journal containing incorrect accounts, dimensions, amounts, currency or invoice details. Reversal creates an equal and opposite entry while preserving the original posting and audit trail.'))
    X.append(h5('Responsibility'))
    X.append(bullet('Users with access to the journal. No additional user restriction or approval requirement applies to journal reversal. The original posting and reversal remain in the audit trail.', comment=C['G398-02']))
    X.append(h5('Initiation'))
    X.append(bullet('A user identifies an error in a posted VIJR journal.'))
    X.append(important('Reverse only within the same accounting period as the original posting, and only while that period remains open. Do not use a date outside that period.'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['The relevant posted VIJR journal has been identified.', 'The original accounting period remains open.', 'The reversal date is within the same accounting period as the original posting.', 'The reversal reason is known and can be documented in the reason comment.'],
        ['Accounts Payable team'],
        [ENTITY, MODULES, TAXJ,
         ('*Click* the **Journal batch number**.', 'Open the posted journal requiring reversal.'),
         ('*Click* **Reverse entire journal**.', 'The **Reverse transactions** pane opens.'),
         ('*Review* the **reversal details**.', 'Check that the reversal details relate to the intended posted journal.'),
         ('*Set* **Use existing dates for reversal**.', '**Yes** retains the existing dates. **No** allows a new reversal date. The reversal must remain within the original accounting period, which must still be open.'),
         ('*Enter* the **Reversal date**.', 'Only when **Use existing dates for reversal** is **No**. Enter a date within the same accounting period as the original posting; that period must remain open.'),
         ('*Enter* the **Reason comment**.', 'Explain why the journal is being reversed.'),
         ('*Click* **Reverse**.', 'The system processes the reversal.'),
         ('*Confirm* the **reversal message**.', 'Check that the system displays successful reversal confirmation.'),
         ('*Click* **Voucher**.', 'Open the **Voucher transactions** page.'),
         ('*Review* the **original entry**.', 'Identify the original transaction in **Voucher transactions**.'),
         ('*Review* the **reversal entry**.', 'Check the reversing transaction. **Transactions** and **Reversal tracing** are available for optional further detail.')],
        ('complete', ['The system confirms reversal.', 'The original and reversal entries can be reviewed in **Voucher transactions**.']),
        lead_text='Complete these steps to reverse a posted VIJR journal:'))
    return X

def part3():
    return [part('Part 3: Reports (RCTI and RCI)', 'P3'), h5('Overview'),
            body('There are no additional reports related to the core RCTI and RCI process.')]
