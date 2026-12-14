"""Part 1 to Part 3 of 340 Procurement (Purchase Requisitions) v3.5, with 361 RLPO (Reverse-Logic POs) folded in.

Sources: the published 340 v2.4 (stored as v3.5), the published 361 v1.0, and the Procurement Operations SOPs in ../sources/
and ../../361-rlpo-reverse-logic-pos/sources/. Each review comment starts with its register item ID (PG-Rules 6.3).
"""
from pgparts import *

# ---------- outline: numbers and titles for links built before their headings ----------
OUTLINE = [
    (3, 'Submit Request for Goods and Services', 'T1'),
    (3, 'Raise Purchase Requisition for Goods and Services', 'T2'),
    (4, 'Create Purchase Requisition', 'T2_1'),
    (4, 'Attach Documentation to a Purchase Requisition', 'T2_2'),
    (4, 'Submit Purchase Requisition into Approval Workflow', 'T2_3'),
    ('f', '(OPTIONAL) Recall a Purchase Requisition Before Approval', 'T2_3_1'),
    (4, 'Create a Reverse-Logic Purchase Requisition for a Blanket Purchase Order', 'T2_4'),
    (3, 'Review & Action Purchase Requisition', 'T3'),
    (4, 'Review & Action a Purchase Requisition', 'T3_1'),
    (4, '(OPTIONAL) Reassign a Pending Approval', 'T3_2'),
    (4, '(OPTIONAL) Recall a Purchase Requisition for Another User', 'T3_3'),
    (3, 'Generate Purchase Order (from Purchase Requisition)', 'T4'),
    (3, 'Verify Purchase Order is Confirmed', 'T5'),
    (4, '(OPTIONAL) Request Purchase Order Amendment', 'T5_1'),
    (4, 'Review & Action Purchase Order Amendment', 'T5_2'),
    (3, 'Confirm Completed Services or Goods Receipt', 'T6'),
    (4, 'Record Goods Receipt (Product Receipt)', 'T6_1'),
    (4, 'Record Goods Receipt for a Reverse-Logic Blanket Purchase Order', 'T6_2'),
    (3, 'Reverse PO Receipt', 'T7'),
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

# ---------- review comments: one per open item that needs an answer, at its main place ----------
C = {
 'G340-01': ('G340-01: Site = RLPO and the automatic PO email. The SOP *Suppressing the automatic PO email to a vendor* says Site = RLPO on every '
             'requisition line stops D365 emailing the PO to the vendor, for an RLPO "or another approved scenario". The published 340 and 361 '
             'said the approved PO is always emailed (2.3), and 361 recorded a workaround (removing the supplier email, CR 13510). Confirm when '
             'Site = RLPO is used, and that the guide can say the PO is emailed unless every line has Site = RLPO.'),
 'G340-02': ('G340-02: Requisition name. The published guide gives vendor name, purpose code and reference, with the codes below, and RLPO '
             'stands for "Release Purchase Order". The SOP *Creating and submitting a Purchase Requisition* (step 3) gives supplier and document '
             'reference, for example "Dell Quote 3865628474", with no code list. Confirm the current format and what the RLPO code stands for.'),
 'G340-03': ('G340-03: Approval levels. The guide makes approval cumulative: L1 for every PR, L1 + L2 above USD 25,000, L1 + L2 + L3 above '
             'USD 100,000. The SOP *Creating and submitting a Purchase Requisition* (step 9) reads "L1 up to USD 25,000, L2 from USD 25,000 to '
             '100,000, and L3 over USD 100,000". Confirm whether a PR over USD 25,000 still needs L1, and whether the limits are "above" or "from".'),
 'G340-04': ('G340-04: Rejection and auto-rejection. The table gives two auto-rejection rules (5 business days after the reminder, and 5 business '
             'days after submission). 2.3 says a rejected PR returns to Draft, while the status table lists Rejected. Confirm when D365 '
             'auto-rejects a PR, and the status a rejected PR shows.'),
 'G340-05': ('G340-05: Who can request a PO change. The note here says only the original PR requester can use Request change. The SOPs '
             '*Amending the Currency on a PO* and *Amending Invoice Matching on a PO* have the Shared Services team request changes on POs. '
             'Confirm who can request a change on a PO.'),
 'G340-06': ('G340-06: Currency and FX. This note says GST/VAT and FX rate changes are made only when the vendor invoice is created. The SOP '
             '*Amending the Currency on a PO* changes the PO currency through Request change, and D365 recalculates the prices at the exchange '
             'rate. Confirm how the two fit: is a currency change on the PO allowed, and is only the FX rate left to the invoice?'),
 'G340-07': ('G340-07: Reassigning and recalling another user\'s PR (3.2, 3.3). The SOPs say the access was deployed to UAT on 23/11/2026, to be '
             'confirmed in Production, and the reassignment recording ends before the result (step 13). Confirm the access is live in '
             'Production, that P2P Shared Services (the SOPs\' term) is the Procurement Shared Services (SS) team of this guide, and that a '
             'recalled PR returns to Draft.'),
 'G340-08': ('G340-08: Buffer value. The published 361 describes a separate buffer line, and also says the buffer "has so far been added into '
             'the overall RLPO value in the same line item". Confirm which the Super User or Shared Services representative does: add a '
             'buffer line, or include the buffer in the commitment line.'),
 'G340-10': ('G340-10: Links (PG owner, PG-Rules 3.5). The sources refer to the *D365 Cost Centers, Financial Approvers and approval hierarchy*, '
             'the *D365 Procurement categories taxonomy* and the *D365 Financial Dimension Decision Support Tool*. Their links are not known.'),
}

# round 1 (PG-Rules 8.6): each asked item's comment starts with its question number; G340-10 is for the PG owner
QMAP = {'G340-01': 'Q01', 'G340-02': 'Q02', 'G340-03': 'Q03', 'G340-04': 'Q04', 'G340-05': 'Q05', 'G340-06': 'Q06', 'G340-07': 'Q07', 'G340-08': 'Q08'}
for _k, _q in QMAP.items(): C[_k] = '[%s] %s' % (_q, C[_k])

def part1():
    X = []
    X.append(part('Part 1: What do I need to know? (Procurement)', 'P1'))
    X.append(h4plain('High-level process', 'P1_HLP', pagebreak=False))
    X.append(h5('Part Description'))
    X += [body('The **Procurement process** supports the acquisition of goods and services in D365 F&O when a business need has been identified. '
               'Within the WiseTech procurement operating model, purchases can be initiated through two primary mechanisms:'),
          bullet('**Purchase Requisition (PR)**: typically used for **one-off purchases** that are not covered by an existing supplier contract or purchasing arrangement. '
                 'A **Reverse-logic PR** is the exception path for confirmed variable-invoice vendors: it creates a single Blanket Purchase Order that many variable-amount invoices draw down.'),
          bullet('**Purchase Agreement (PA)**: typically used for **ongoing vendor arrangements** where multiple Purchase Orders may be created over time against the same agreement.'),
          body('Under the WiseTech procurement operating model, **Business Requestors** do not directly create **Purchase Requisitions**, **Purchase Agreements** or **Purchase Orders** in D365. '
               'Instead, requests for goods or services are submitted through internal request channels, where they are reviewed and processed by procurement support roles:'),
          bullet('**Dedicated Super Users (SU)** review the request and create the **PR or PA** in D365 on behalf of the **Finance**, **IS** and **P&FM** teams, or'),
          bullet('the **Procurement Shared Services (SS)** team reviews the request and creates the **PR or PA** in D365 on behalf of **all other departments**.'),
          body('Once created, the **PR or PA is submitted into the approval workflow**, which follows a cost center-based approval hierarchy. Depending on the value of the request, approvals may include:'),
          bullet('**Cost Center Owner (Level 1)**'), bullet('**SLT Approver or Delegate (Level 2)**'), bullet('**Chief Financial Officer, CFO (Level 3)**'),
          body('See [[KC_RULES|P2P Approval Workflow Rules]]. Once a PR is approved, D365 automatically converts it into a **Purchase Order (PO)**. '
               'Once a PA is approved, the SU or SS representative confirms the PA, which enables POs to be generated against the agreement on the agreed terms.'),
          body('When goods or services are delivered, the **Business Requestor confirms receipt with the Super User or Shared Services representative**, who records the '
               '**Goods Receipt (Product Receipt)** in D365. Recording the Goods Receipt confirms delivery and allows the Accounts Payable process to proceed with invoice matching and payment.')]
    X.append(h5('Initiation'))
    X += [bullet('A business need for goods or services has been identified, and procurement approval is required before engaging a supplier.'),
          bullet('There is **no existing Purchase Agreement (PA)** covering the purchase, and a **Purchase Order must be generated** through the PR approval workflow.'),
          bullet('For a confirmed variable-invoice vendor, where a single Blanket Purchase Order must cover the total commitment across many expected invoices, a **Reverse-logic PR** is raised ('
                 + link('T2_4') + ').')]
    X.append(h5('Stream'))
    X.append(body('The **Procurement** process forms part of the **Procure-to-Pay (P2P) stream**, which governs how goods and services are requested, approved, purchased, received, and paid for within WiseTech.'))
    X.append(stream_table('P2P', 'Procurement', ['Business Requestor', 'D365 Requestor (SS and SU representative)', 'L1 Approver (Cost Centre Owners)',
                                                 'L2 Approver (SLT Approver or Delegate)', 'L3 Approver (CFO)']))
    X.append(h5('Process'))
    X.append(body('The high-level process is as follows:'))
    X.append(process_table([
        (1, 'T1', 'Business Requestor', 'When goods or services are required and procurement support is needed.', 'MS Forms / Outlook'),
        (2, 'T2', 'Super User / Shared Services (D365 Requestor)', 'After the request for goods or services has been received and reviewed by the SU or SS representative.', 'D365'),
        (3, 'T3', 'L1 + L2 + L3 Approvers', 'After the Purchase Requisition is submitted into the D365 approval workflow.', 'D365'),
        (4, 'T4', 'Automated', 'Automatically triggered once the Purchase Requisition receives final approval.', 'Automated (D365)'),
        (5, 'T5', 'Super User / Shared Services (PO Owner)', 'After the Purchase Order is automatically generated from the approved Purchase Requisition.', 'D365'),
        (6, 'T6', 'Business Requestor; Super User / Shared Services (PO Owner)', 'When the supplier delivers the goods or services and receipt needs to be recorded in the system.', 'D365'),
        (7, 'T7', 'Super User / Shared Services (PO Owner)', 'When a product receipt was recorded incorrectly, before Accounts Payable applies the vendor invoice.', 'D365')]))
    X.append(note('This high-level process reflects the AU procurement operating model, which includes a hybrid Self-Service and Shared Services approach to procurement request management. '
                  'Business users submit request details, while Super Users or Procurement Shared Services create and manage Purchase Requisitions and Purchase Orders in D365. '
                  'This procedure guide focuses on the Purchase Requisition activities within D365 and does not cover all downstream Procure-to-Pay (P2P) operational activities.'))

    X.append(h4plain('Roles and responsibilities', 'P1_ROLES'))
    X.append(h5('Overview'))
    X.append(body('The Super User or Shared Services representative raises Purchase Requisitions on behalf of the business and owns the Purchase Orders they produce. '
                  'The L1, L2 and L3 Approvers action requisitions and financial PO amendments. P2P Shared Services manages approvals in progress when an approver or preparer cannot. '
                  'The following table lists the **Procurement (Purchase Requisitions) roles and responsibilities**:'))
    roles = ['Business Requestor', 'Super User / Shared Services (D365 Requestor)', 'L1 + L2 + L3 Approvers', 'P2P Shared Services', 'Accounts Payable', 'D365 System (automated)']
    X.append(roles_matrix(roles, [
        ('T1', 'RI    '), ('T2', ' R    '), ('T2_1', ' R    '), ('T2_2', ' R    '), ('T2_3', 'IRI   '), ('T2_3_1', 'IRI   '), ('T2_4', ' R    '),
        ('T3', '  R   '), ('T3_1', '  R   '), ('T3_2', ' I R  '), ('T3_3', 'II R  '), ('T4', '     R'), ('T5', 'IR    '), ('T5_1', 'IRI   '),
        ('T5_2', '  R   '), ('T6', 'RI    '), ('T6_1', 'IR  I '), ('T6_2', 'IR  I '), ('T7', ' R  I ')]))
    X.append(tableinfo('*R = Responsible; I = Informed'))
    X.append(note('The business roles shown above are responsible for completing D365 F&O tasks on a day-to-day basis; however, other business roles may also have access to the same functionality to complete these tasks when required.'))

    X.append(h4plain('Key concepts', 'P1_KC'))
    X.append(h5('Overview'))
    X.append(body('This section explains the **key concepts related to the Procurement (PR–PO–GR)** process, including the reverse-logic exception path.'))
    X.append(h5('Purchase Requisition Types', 'KC_TYPES'))
    X.append(body('Within the operating model, two types of Purchase Requisitions are used, depending on the nature of the purchase:'))
    X.append(concept_table(['Type', 'Description'], [
        ['Standard PR', 'Used to request a **one-off purchase of goods or services** that is not covered by an existing supplier agreement.'],
        ['Reverse-logic PR', 'Used to establish a Blanket Purchase Order for confirmed variable-invoice vendors using reverse Quantity / Unit price logic, allowing multiple variable-amount invoices to draw down a single agreed commitment value. See '
         + link('T2_4') + '.']]))
    X.append(note('For recurring purchases or contracted supplier arrangements, procurement should instead be managed through a Purchase Agreement (PA), which allows multiple Purchase Orders to be released from an approved agreement.'))
    X.append(h5('Reverse-Logic Purchase Requisitions', 'KC_RL'))
    X.append(body('A **Reverse-logic Purchase Requisition (PR)** is an exception-path PR used to establish a single Blanket Purchase Order for vendors whose invoice amounts or frequency cannot be predetermined, '
                  'for example cloud services, utilities, property, contractors, freight and consumption-based suppliers. It enters the **total commitment value** (forecast, excl. GST/VAT) in the **Quantity** field and **1.00** in the **Unit price** field. '
                  'Quantity × Unit price keeps the agreed commitment value at line level, and the resulting Blanket PO can be drawn down by multiple variable-amount invoices over the agreement period. '
                  'Reverse logic is used **only for confirmed variable-invoice vendors**; the standard PR remains the default for all other vendors.'))
    X.append(concept_table(['Element', 'Standard PR', 'Reverse-logic PR'], [
        ['**Quantity** field', 'Unit count of items or services.', 'Total commitment value (excl. GST/VAT).'],
        ['**Unit price** field', 'Price per unit (excl. GST/VAT).', '**1.00**'],
        ['**Unit** of measure', 'Determined by the item or service.', '**Ea**. Other units are not supported: decimal precision is configured for **Ea** only.'],
        ['**Net amount**', 'Quantity × Unit price.', 'Equals the Quantity value, because Unit price is 1.00.'],
        ['Typical use', 'One-off purchase.', 'Blanket commitment to a variable-invoice vendor.'],
        ['Invoices supported', 'One invoice typically matches one PR / PO.', 'Multiple variable-amount invoices draw down a single Blanket PO over time.'],
        ['Entity scope', 'All entities.', 'Validated for **AU-100A**, **AU-101A**, **NZ-111A** and **UK-209A**.'],
        ['Automatic PO email', 'Sent to the vendor when the PO is issued.', 'Not sent when every line has **Site** = **RLPO**.']],
        widths=[2025, 3300, 3742], comment=None))
    X.append(h5('Procurement Category Split Rule', 'KC_SPLIT'))
    X.append(body('All lines on a single Purchase Requisition or Purchase Order must share the **same matching configuration**, either **two-way matching** or **three-way matching**, as defined by each line\'s procurement category. '
                  '**Two-way and three-way matching procurement categories cannot be combined on the same PR or PO**: combining them disrupts downstream invoice matching. Where a vendor needs both, raise a separate PR for each configuration. '
                  'The rule applies to **all PRs, including Reverse-logic PRs**.'))
    X.append(concept_table(['Configuration', 'Goods Receipt', 'Notes'], [
        ['Two-way matching', 'Not required.', 'Invoice processing proceeds directly from OCR validation to D365 posting.'],
        ['Three-way matching', 'Required. See ' + link('T6_1') + ', or ' + link('T6_2') + ' for a reverse-logic Blanket PO.', 'Product receipts are recorded for each portion of the commitment value as it is received.']]))
    X.append(note('Reverse-logic lines and standard lines may be mixed on the same PR or PO, provided all lines share the same matching configuration.'))
    X.append(h5('Buffer Lines', 'KC_BUFFER'))
    X.append(body('A **buffer line** is an optional additional line on a Reverse-logic PR or Blanket PO that holds an agreed buffer value above the primary commitment, to accommodate routine variation and non-forecast spend in actual invoice amounts without a Purchase Order amendment. '
                  'The buffer is a business decision for each supplier and agreement, documented in the supplier agreement, PO summary approval or business case attached to the PR. '
                  'A buffer line uses the **same reverse-logic pattern** as the primary line: **Quantity** holds the buffer dollar value, **Unit price** is **1.00**, and **Unit** is **Ea**.', comment=C['G340-08']))
    X.append(concept_table(['Aspect', 'Description'], [
        ['When to add a buffer line', 'When the agreed commitment value may be exceeded by routine variation in invoice amounts, and the department has agreed a buffer, noted in the PO summary approval or business case attached to the PR.'],
        ['How to add', 'At PR creation, click **+ Add line** a second time and populate it with reverse logic. See ' + link('T2_4') + ', step 13.'],
        ['Matching configuration', 'The buffer line shares the matching configuration (two-way or three-way) of the primary line.'],
        ['Goods Receipt against the buffer line', 'Three-way matching only. The buffer line is independent of the primary line; product receipts are recorded against it separately. See ' + link('T6_2') + '.']]))
    X.append(h5('Purchase Requisition Status', 'KC_STATUS'))
    X.append(body('A **Purchase Requisition (PR)** is assigned a status when it is created. The status updates automatically as the requisition progresses through its review, approval, and fulfilment stages.'))
    X.append(concept_table(['PR Status', 'Description'], [
        ['Draft', 'Created but not yet submitted for review; can still be modified.'],
        ['In review', 'Submitted and currently going through approval workflow review.'],
        ['Approved', 'All review steps are complete and the requisition is approved.'],
        ['Rejected', 'The requisition has been rejected and can be updated and resubmitted.'],
        ['Cancelled', 'The requisition and all lines have been cancelled.'],
        ['Closed', 'The Purchase Order has been generated.']]))
    X.append(h5('Approval Workflow Notification Rules', 'KC_NOTIFY'))
    X.append(body('D365 F&O sends notifications and reminders to ensure timely approval of procurement requests:', comment=C['G340-04']))
    X.append(concept_table(['Scenario', 'Outcome'], [
        ['PR has not been approved within 48 hours of submission', 'A reminder notification is automatically sent to the assigned approver.'],
        ['PR remains unapproved 5 business days after the reminder', 'The PR is automatically rejected by the system. This configuration resets for each approval level.'],
        ['PR receives no action within 5 business days of submission', 'The PR is automatically rejected by the system. This configuration resets for each approval level.'],
        ['PR is rejected by an approver', 'The requestor receives a rejection notification and may update and resubmit the request if required.']]))
    X.append(h5('P2P Correspondence', 'KC_CORR'))
    X.append(body('D365 F&O generates system notifications and emails during the P2P process. These may be sent internally to employees or externally to suppliers, depending on the action being performed.'))
    X.append(concept_table(['Communication Type', 'Description'], [
        ['Internal D365 Notifications', ['Workflow notifications such as **approval requests**, **reminders**, **rejections** and **auto-rejections** are sent automatically by D365 during the approval workflow process.',
                                         '- These emails appear from **WiseTech Global Purchase Orders/Agreements**, with the email address noreplyD365FO@wisetechglobal.com.']],
        ['External Communications', ['Emails are generated by the system and sent externally to suppliers when a **Purchase Order** is issued. These emails are sent from the **No Reply Purchase Orders** mailbox and issued under **WiseTech Global Procurement**. '
                                     'Suppliers are directed to their **WiseTech relationship contact** first, then to **Procurement** at SupplierSupport.mailbox@wisetechglobal.com if needed. **Invoicing and accounts queries** are directed to the appropriate **Accounts Payable** mailbox based on location, such as APANZ@wisetechglobal.com or apemea@wisetechglobal.com.',
                                     'The PO email is not sent when every line of the requisition has **Site** = **RLPO** (' + link('T2_4') + ', step 14).']]]))
    X.append(h5('P2P Approval Workflow Rules', 'KC_RULES'))
    X.append(body('PRs, PAs and subsequent amendments must be approved through the relevant D365 approval workflows. Approvals follow a sequential, cost center-based approval hierarchy: the **Cost Centre** on the requisition lines decides who approves.', comment=C['G340-03']))
    X.append(concept_table(['Document Type', 'Scenario / Value (USD)', 'Required Approvals'], [
        ['Purchase Requisition', 'All PRs', '**L1**'], ['', '> $25,000', '**L1 + L2**'], ['', '> $100,000', '**L1 + L2 + L3**'],
        ['Purchase Order Amendments', 'Non-financial changes', '**Auto-approved** (none)'], ['', 'Financial changes (≤ $100,000)', '**L2**'], ['', 'Financial changes (> $100,000)', '**L2 + L3**']]))
    X += [bullet('**Standard PR approvals:** all PR approvals require value-based sequential approval: L1, Cost Centre Owner (all PRs); L2, SLT Approver or Delegate (> $25,000 USD); L3, Chief Financial Officer (> $100,000 USD). Reverse-logic PRs follow the same rules.'),
          bullet('**Auto-approval exceptions:** non-financial amendments to existing Purchase Orders bypass the approval workflow and are approved automatically.'),
          bullet('**PO amendment escalation:** unlike PR approvals, financial changes made through a PO amendment go directly to L2 approval. L3 (CFO) approval is only triggered when the amended PO value exceeds $100,000 USD.')]
    return X

def part2():
    X = []
    X.append(part('Part 2: How do I do it? (Purchase Requisitions)', 'P2'))
    # ---------- 1 ----------
    X.append(T('T1', pagebreak=False))
    X.append(offsys('MS Forms or Outlook'))
    X.append(h5('Description'))
    X += [body('This topic captures the initial **Request for Goods and Services** submitted by a Business Requestor **before a Purchase Requisition is created** in D365. '
               'The Request provides the details a Super User or Shared Services representative needs to create the Purchase Requisition in D365 on behalf of the business, '
               'in line with the WiseTech procurement operating model.'),
          body('For a variable-invoice vendor, the Request also confirms that the vendor is eligible for reverse Quantity / Unit price logic and gives the forecast commitment in a summary or business case.')]
    X.append(h5('Procedure'))
    X.append(procedure(
        ['A business need for goods or services has been identified.', 'The supporting document (quote, contract, statement of work or invoice) is available.'],
        ['Business Requestor: submits the Request and answers queries.', 'Super User / Shared Services (D365 Requestor): reviews the Request.'],
        [('*Submit* the **Request for Goods and Services**.', ['In MS Forms or Outlook, submit the Request with the procurement details and the supporting documentation: the supplier and document reference, '
                                                              'what is being purchased (quantity, unit price and currency), who it is for and the business reason.',
                                                              'For a variable-invoice vendor, add the forecast commitment and the confirmation that the vendor is eligible for reverse logic.']),
         ('*Review* the **Request**.', ['The Super User or Shared Services representative confirms that the Request has enough detail to create the Purchase Requisition, '
                                        'including the supplier, the line details and the **Business Unit** and **Cost Centre** to charge.']),
         ('*Answer* the **queries**.', 'If the Super User or Shared Services representative needs more detail, the Business Requestor answers their queries.')],
        ('step', ['A reviewed Request, ready for the Purchase Requisition.'], 'T2'),
        lead_text='Complete these steps to submit and review a Request for Goods and Services:'))
    # ---------- 2 ----------
    X.append(T('T2'))
    X.append(h5('Description'))
    X += [body('The **Raise Purchase Requisition for Goods and Services** topic covers how the Super User or Shared Services representative creates a Purchase Requisition in D365 on behalf of the business, attaches the supporting documentation and submits it into the approval workflow. '
               '**Business Requestors do not create Purchase Requisitions directly in D365.**'),
          body('Once submitted, the PR is routed through the approval workflow based on the financial approval hierarchy. After all required approvals, D365 automatically generates the Purchase Order (PO). '
               'A Reverse-logic PR for a Blanket PO (' + link('T2_4') + ') replaces 2.1 for confirmed variable-invoice vendors, and continues with 2.2 and 2.3.')]
    X.append(h5('Responsibility'))
    X.append(bullet('Super User / Shared Services (D365 Requestor): reviews the request and creates the Purchase Requisition in D365 on behalf of the Business Requestor.'))
    X.append(h5('Initiation'))
    X += [bullet('A Request for Goods and Services has been reviewed (' + link('T1') + ').'),
          bullet('There is **no existing Purchase Agreement (PA)** covering the purchase, and a **Purchase Order must be generated** through the PR approval workflow.')]
    X.append(h5('Topic Overview'))
    X.append(lead('This topic includes these steps:'))
    X.append(overview_table([
        ('T2_1', 'On **Purchase requisitions prepared by me**, click **+ New**, complete the **Name**, dates and **Business justification**, then add each line with its procurement category, product, quantity, price, vendor and **Financial dimensions**, and click **Save**.', 'A saved Purchase Requisition in **Draft** status.'),
        ('T2_2', 'Select the first line, open **Attachments**, click **+ New**, choose the document type and upload the supporting document at line level.', 'The supporting document attached to the requisition lines.'),
        ('T2_3', 'Click **Workflow** > **Submit**, add a comment and submit; check that the **Status** shows **In review**.', 'The PR in the approval workflow; once approved, D365 generates the PO.'),
        ('T2_3_1', 'Optional. Click **Workflow** > **Recall** on a PR you submitted, to return it to **Draft** so it can be corrected or deleted.', 'The PR back in **Draft**, ready to correct and resubmit.'),
        ('T2_4', 'For a confirmed variable-invoice vendor, create the PR with the total commitment in **Quantity**, **1.00** in **Unit price**, **Ea** in **Unit** and **Site** = **RLPO** on every line, then continue with 2.2 and 2.3.', 'A saved Reverse-logic PR, ready for its documentation and submission.')]))
    # 2.1
    X.append(T('T2_1'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['A Request for Goods and Services has been reviewed and includes enough procurement detail.', 'The purchase is to be raised as a Purchase Requisition, not a Purchase Agreement.', 'The vendor (supplier) account already exists in D365.'],
        ['Super User / Shared Services (D365 Requestor)'],
        [('*Check* the **Entity**.', ['Confirm you are signed into the correct **Legal Entity** (top-right): the WiseTech company that buys the goods or services and that the quote or invoice is addressed to. The PR is created in the selected entity.',
                                     ('important', 'Select the correct legal entity before creating any lines. A PR raised in the wrong entity has to be cancelled and recreated in the correct one.')]),
         ('*Click* **Modules**.', 'From the left-hand **Navigation Pane**, click **Modules**.'),
         ('*Navigate* to the **Purchase requisitions prepared by me** page.', ['From the **Navigation Pane**, *select*:', '> Procurement and sourcing', '> Purchase requisitions', '> Purchase requisitions prepared by me']),
         ('*Click* **+ New**.', 'Click **+ New** in the action pane. The **Create purchase requisition** panel opens with the next PR number already assigned.'),
         ('*Enter* the **Name**.', ['Enter a name made of the **vendor name**, the **purpose code** and the **reference**, separated by hyphens. Use the purpose code that fits:',
                                   ('nested', 'options', [['INV', 'Invoice'], ['SUB', 'Subscription'], ['Q', 'Quote'], ['RLPO', 'Release Purchase Order'], ['SOW', 'Statement of Work'], ['CNTR', 'Contract']]),
                                   'The reference is the invoice, quote or contract number, the subscription period or the contract dates.'], C['G340-02']),
         ('*Enter* the **Requested date**.', 'Enter the date the goods or services are required. It defaults to today\'s date.'),
         ('*Enter* the **Accounting date**.', 'Enter the date the transaction should be recorded in the general ledger. It defaults to today\'s date.'),
         ('*Click* **OK**.', 'Click **OK** to create the PR. It opens in **Draft** status.'),
         ('*Select* the **Reason**.', 'In the **Business justification** section, select the **Reason** that best fits the purchase from the drop-down list, for example **CONTRACT**, **LICENSE** or **General Supplies**. The reason does not affect anything downstream, so if none matches, choose the closest.'),
         ('*Enter* the **Details**.', 'Describe the **nature of the purchase**, who it is for, and the **original requester\'s name**. This helps the approver understand what the PR is for.'),
         ('*Select* the **View** (optional).', ['Use the **View** drop-down to select a view that includes the **Item description** field.', ('note', 'The default view does not include the Item description. Create and save this view the first time you use D365; it is needed only once.')]),
         ('*Click* **+ Add line**.', ['Click **+ Add line** in **Purchase requisition lines**. The **Requester** defaults to you and the **Buying legal entity** to the entity selected in step 1.', ('note', 'A PR should only include lines relating to one Cost Centre.')]),
         ('*Enter* the **line details**.', ['Complete these fields on the line:',
            ('nested', 'fields', [
                ['Buying legal entity', 'Leave the default, the entity selected in step 1. If it is wrong, delete the line and add a new one in the correct entity (see the Important box below).'],
                ['Procurement category', 'Open the drop-down, expand the category group and select the most specific category for the goods or services. The **Item description** and **Item GST group** fill in from the category, so choose it carefully.'],
                ['Product name', ['Enter a clear description of the item or service.', 'It appears as the description on the Purchase Order.']],
                ['Item description', 'Copy the product name.'],
                ['Quantity', 'Enter the number of units.'],
                ['Unit', 'Select the unit of measure, typically **Ea**.'],
                ['Unit price', 'Enter the price per unit excluding GST/VAT, as shown on the supporting document.'],
                ['Net amount', 'Leave the default: it is calculated automatically.'],
                ['Vendor account', ['Search for and select the supplier. The **Vendor name** fills in.', 'If the vendor cannot be found, it is not set up in D365: do not use another vendor; request supplier onboarding (300 Vendor Onboarding and Maintenance).']],
                ['Currency', 'Selecting the vendor resets it to the vendor\'s default. Check that it matches the currency on the supporting document.']]),
            ('important', 'If the Buying legal entity is changed after a line has been created, D365 may keep the tax settings of the original entity: the line can get an invalid GST/VAT code, pass approval and then fail to generate the Purchase Order. To change it, delete the line, add a new line, select the correct Buying legal entity, and enter the procurement category and the other details again.')]),
         ('*Enter* the **Financial dimensions**.', ['With the line selected, open **Line details** > **Financial dimensions** and complete these dimensions:',
            ('nested', 'fields', [
                ['Activity', 'Enter the project code. If the spend is not related to a project, enter **999999** (Activity not required).'],
                ['BusinessUnit', 'Select the business unit the spend belongs to. For example, for spend related to E2open but billed to WiseTech Global, select E2open.'],
                ['CostCenter', 'Select the cost center of the requesting team, confirmed with the requester. It decides who approves the PR.'],
                ['MainAccount', 'Leave it blank: the procurement category fills it in.'],
                ['Product, Segment, Trading Partner', 'Leave the default.']]),
            ('important', 'An incorrect Cost Centre sends the PR to the wrong approver, and incorrect Business Unit or Cost Centre coding charges the wrong team\'s budget. Confirm both with the requester; do not rely on defaults or copy the coding from a previous PR.'),
            ('c', 'If you are unsure, check the *D365 Cost Centers, Financial Approvers and approval hierarchy*, ask AVA, or contact P2P Shared Services before submitting.', C['G340-10'])]),
         ('*Repeat* steps 12 to 14 for each line.', 'Each line needs its own category, pricing, vendor and financial dimensions.'),
         ('*Enter* the **Attention information** (optional).', ['Where the quote, contract, statement of work or terms and conditions reference must appear on the PO sent to the supplier: select the line, open **Line details** > **Address**, and enter the reference in **Attention information**, for example **Quote: Q-12345**. Use at most 250 characters.',
                                                              ('img', 'attention'),
                                                              ('important', 'Enter exactly the same value, including spacing, punctuation and capitalization, on every line. Only then is it copied to the **Attention information** on the PO header and printed on the PO sent to the supplier.')]),
         ('*Click* **Save**.', ['Click **Save**. Then review the Buying legal entity, Procurement category, Vendor, Quantity, Price and Financial dimension values on every line before submitting the PR into workflow.', ('note', 'Click **Summary** > **Totals** to review the PR amounts.')])],
        ('step', ['A saved Purchase Requisition in **Draft** status.'], 'T2_2'),
        lead_text='Complete these steps to create a Purchase Requisition on behalf of the Business Requestor:'))
    # 2.2
    X.append(T('T2_2'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['You have created a Purchase Requisition, and it has not yet been submitted into approval workflow.', 'The supporting documentation has been received. For a Reverse-logic PR it includes the supplier agreement or contract, or the business case evidencing the total commitment value and, if applicable, the buffer.'],
        ['Super User / Shared Services (D365 Requestor)'],
        [('*Select* the first **line** on the PR.', ['From the PR screen, select the first line of the PR.', ('important', 'Attachments are uploaded at line level: line-level attachments flow through to the PO and support the review by Accounts Payable. Attachments at header level may affect invoice processing and payment.'),
                                                     ('note', 'Where several lines relate to the same vendor, attach the document to the first line for that vendor. For a Reverse-logic PR with a buffer line, attach the supplier agreement to the first line; buffer correspondence may go on the buffer line.'), ('img', 'src:image3')]),
         ('*Click* the **Attachments** icon.', ['Click the **Attachments** icon in the top-right corner of the screen to open the attachments pane.', ('img', 'src:image4')]),
         ('*Click* **+ New**.', ['Click **+ New** in the attachments pane.', ('note', 'Multiple documents can be attached to the same PR.')]),
         ('*Select* the **Document type**.', ['Choose the document type that fits:',
            ('nested', 'options', [['File', 'Upload supporting documents, for example PDF files.'], ['Image', 'Upload screenshots or photos.'], ['Note', 'Add internal comments or reference information.'],
                                   ['URL', 'Link to an external site or resource.'], ['ITX Edge', 'Do not select this option.']])]),
         ('*Click* **Browse**.', 'In the upload panel, click **Browse** to select the file on your device.'),
         ('*Upload* the **document**.', 'Select and upload the relevant document. It is added to the requisition line\'s attachments.'),
         ('*Enter* the **Description**.', 'Enter a short, meaningful description so the attachment can be identified in the list, for example *Supplier Agreement - Vendor X - FY26*.'),
         ('*Enter* the **Notes**.', 'Add any supporting context relevant to the attachment, such as supplier references, document version details or approval notes.'),
         ('*Review* the **attachment tabs**.', 'Review the **Attachment**, **Preview** and **More details** tabs to confirm the file is correct, readable and complete.'),
         ('*Check* the **attachment level**.', ['Check the heading of the attachments pane:', ('img', 'src:image5'),
            ('nested', 'cases', [['It reads *Attachments for Purchase requisition*.', ['The document is at header level.', 'Delete the attachment and attach it again from step 1.']],
                                 ['It reads *Attachments for Purchase requisition lines*.', ['The document is at line level.', 'Continue to the next step.']]])]),
         ('*Click* **Back**.', 'Click the back arrow in the top-left corner of the screen to return to the Purchase Requisition.')],
        ('step', ['The supporting documentation attached at line level.'], 'T2_3'),
        lead_text='Complete these steps to attach documentation to a Purchase Requisition:'))
    # 2.3
    X.append(T('T2_3'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['All required header and line details are complete; for a Reverse-logic PR, each line\'s **Quantity** holds the intended dollar value and **Unit price** is 1.00.', 'Documentation has been attached at line level.', 'The line total, currency and vendor match the supporting document.'],
        ['Super User / Shared Services (D365 Requestor)'],
        [('*Click* **Workflow**.', 'From the PR screen, click **Workflow** in the action pane.'),
         ('*Click* **Submit**.', 'From the drop-down menu, click **Submit**. A pop-up window opens.'),
         ('*Enter* a **Comment** (optional).', ['Enter any information that helps the approver, such as supplier details, contract references or urgency. In most cases, copy the **Details** from the PR header.',
                                               'For a Reverse-logic PR, include the supplier name, the agreed commitment period, the expected invoice cadence, and confirmation that the vendor is eligible for reverse logic.']),
         ('*Click* **Submit**.', ['Click **Submit** at the bottom of the pop-up window.', ('img', 'src:image6')]),
         ('*Check* the **Status**.', ['Check that the **Status** shows **In review**: the PR is in the approval workflow, routed to the approvers of its Cost Centre by value (see [[KC_RULES|P2P Approval Workflow Rules]]).',
                                     ('note', 'Once submitted, the PR cannot be edited unless it is recalled (' + link('T2_3_1') + ') or returned by an approver.')]),
         ('*Check* the **approval outcome**.', ['When the approvers have acted:',
            ('nested', 'cases', [['The PR is approved.', ['D365 updates the PR status to **Approved** and generates the Purchase Order.', 'D365 emails the PO to the vendor, unless every line has **Site** = **RLPO**.', 'Continue to ' + link('T5') + '.']],
                                 ['The PR is rejected.', ['The PR returns to you with the approver\'s comments, in **Work items assigned to me**.', 'Review the comments, update the PR and submit it again from step 1.']]]),
            ('note', 'Approvers receive a reminder if the PR has not been actioned within **48 hours**. If it remains unapproved **5 business days after the reminder**, D365 rejects it automatically.')])],
        ('complete', ['The PR is approved and D365 generates the Purchase Order (' + link('T4') + '), or it is back with you to update and resubmit.']),
        lead_text='Complete these steps to submit the Purchase Requisition into the approval workflow:'))
    # 2.3.1
    X.append(T('T2_3_1'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['You have found an error in a PR you submitted (for example the wrong Business Unit or Cost Centre, an incorrect commitment value or a wrong vendor), and it has not yet been approved.'],
        ['Super User / Shared Services (D365 Requestor), before the PR has been actioned.'],
        [('*Check* the **Entity**.', 'Confirm you are signed into the correct **Legal Entity** (top-right).'),
         ('*Click* **Modules**.', 'From the left-hand **Navigation Pane**, click **Modules**.'),
         ('*Navigate* to the **Purchase requisitions prepared by me** page.', ['From the **Navigation Pane**, *select*:', '> Procurement and sourcing', '> Purchase requisitions', '> Purchase requisitions prepared by me']),
         ('*Select* the **PR**.', 'Select the Purchase Requisition you want to recall.'),
         ('*Click* **Workflow**.', 'Click **Workflow** in the action pane.'),
         ('*Select* the **workflow action**.', ['Do what fits the case:',
            ('nested', 'cases', [['You want to see the approval history.', 'Click **Workflow history** to view the submission details, approval actions and timestamps.'],
                                 ['You want to correct the PR.', ['Click **Recall**. The PR returns to **Draft**.', 'Correct it, for example the financial dimensions.', 'Submit it again with ' + link('T2_3') + '.']],
                                 ['You want to delete the PR.', ['Click **Recall**.', 'Delete the PR once it is back in **Draft**.']]]),
            ('note', 'These actions are only available before approval. To recall a PR that another user submitted, see ' + link('T3_3') + '.')])],
        ('complete', ['The PR is back in **Draft**, ready to correct and resubmit, or deleted.']),
        lead_text='Complete these steps to recall a Purchase Requisition before approval:'))
    # 2.4
    X.append(T('T2_4'))
    X.append(note('Use a Reverse-logic PR only for confirmed variable-invoice vendors (see [[KC_RL|Reverse-Logic Purchase Requisitions]]). It replaces ' + link('T2_1') + '; attach the documentation and submit the PR with ' + link('T2_2') + ' and ' + link('T2_3') + '.'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['A purchase request has been submitted, with the forecast commitment in a summary or business case.', 'The vendor has been confirmed as eligible for reverse Quantity / Unit price logic.',
         'All intended lines share the same matching configuration, two-way or three-way.', 'Optional: the department has agreed a buffer to add to the PR.'],
        ['Super User / Shared Services (D365 Requestor)'],
        [('*Check* the **Entity**.', 'Confirm you are signed into the correct **Legal Entity** (top-right).'),
         ('*Click* **Modules**.', 'From the left-hand **Navigation Pane**, click **Modules**.'),
         ('*Navigate* to the **Purchase requisitions prepared by me** page.', ['From the **Navigation Pane**, *select*:', '> Procurement and sourcing', '> Purchase requisitions', '> Purchase requisitions prepared by me']),
         ('*Click* **+ New**.', 'Click **+ New** in the action pane. The system assigns a unique PR number.'),
         ('*Enter* the **Name**.', 'Enter the name, made of the vendor name, the purpose code and the reference, as in ' + link('T2_1') + ', step 5.'),
         ('*Enter* the **Requested date**.', 'Enter the date the goods or services are required.'),
         ('*Enter* the **Accounting date**.', 'Enter the date the transaction should be recorded in the general ledger.'),
         ('*Click* **OK**.', 'Click **OK** to create the PR and open the line entry screen.'),
         ('*Select* the **Reason**.', 'In the **Business justification** section, select the **Reason** that explains why the requisition is required.'),
         ('*Enter* the **Details**.', 'Enter the supporting information, including the **original requester\'s name**.'),
         ('*Click* **+ Add line**.', ['Click **+ Add line** to enter the line details.', ('note', 'A PR should only include lines relating to one Cost Centre.')]),
         ('*Enter* the **line details** with reverse logic.', ['Complete these fields on the line:',
            ('nested', 'fields', [
                ['Buying legal entity', 'Select the correct Buying legal entity, based on the business request.'],
                ['Procurement category', 'Select the relevant procurement category, and confirm whether it is configured for two-way or three-way matching: all lines on the PR must share the same configuration.'],
                ['Product name', ['Enter a clear description.', 'It appears as the description on the Purchase Order.']],
                ['Quantity', ['Enter the total commitment value, excluding GST/VAT.', 'For example, for a $275,000 commitment, enter 275000.00.']],
                ['Unit', 'Select **Ea**.'],
                ['Unit price', 'Enter **1.00**.'],
                ['Net amount', 'Leave the default: it is calculated automatically.'],
                ['Vendor account', 'Select the vendor from the drop-down.'],
                ['Currency', 'Leave the vendor\'s default, and check that it matches the supporting document.']])]),
         ('*Click* **+ Add line** for a buffer (optional).', ['If the department has agreed a buffer, add a second line for the buffer value with the same reverse-logic pattern:',
                                                              '- **Quantity**: the buffer dollar value', '- **Unit price**: **1.00**', '- **Unit**: **Ea**',
                                                              ('note', 'The buffer line must share the matching configuration of the primary line.')]),
         ('*Select* **RLPO** in the **Site** field.', ['With the line selected, open **Line details** > **Inventory dimensions**, and in **Site** select **RLPO**. Do this for every line, including the buffer line, and for any line added or copied later.',
                                                       ('img', 'site_rlpo'),
                                                       ('important', 'Every line must have **Site** = **RLPO**. If any line keeps a different or blank Site, the PO email to the vendor may not be suppressed.')], C['G340-01']),
         ('*Enter* the **Financial dimensions**.', 'For each line, open **Line details** > **Financial dimensions** and complete the dimensions as in ' + link('T2_1') + ', step 14.'),
         ('*Click* **Save**.', ['Click **Save** to record the PR.', ('note', 'Click **Summary** > **Totals**: the total should equal the agreed commitment value, plus the buffer if added.')]),
         ('*Check* the **line values**.', ['Before continuing, check every line:', '- **Quantity**: the intended dollar value (the commitment value, or the buffer value for the buffer line)', '- **Unit price**: **1.00**', '- **Unit**: **Ea**', '- **Site**: **RLPO**',
                                          ('important', 'If any of these are incorrect, the resulting Blanket PO will not match against vendor invoices and OCR processing will fail.')])],
        ('step', ['A saved Reverse-logic PR in **Draft** status.'], 'T2_2'),
        lead_text='Complete these steps to create a Reverse-logic Purchase Requisition for a Blanket Purchase Order on behalf of the Business Requestor:'))
    # ---------- 3 ----------
    X.append(T('T3'))
    X.append(h5('Description'))
    X += [body('The **Review & Action Purchase Requisition** topic covers how designated approvers **action** (approve, reject, request a change or delegate) submitted Purchase Requisitions in D365 F&O, '
               'and how P2P Shared Services moves an approval in progress when the approver or the preparer cannot act.'),
          note('Designated PR Approvers should regularly check their **Home Dashboard** > **Work items assigned to me** to review and action Purchase Requisitions awaiting approval.')]
    X.append(h5('Purchase Requisition Review Checklist'))
    X.append(concept_table(['PR Review Checklist', 'Description'], [
        ['Check the PR attachments', 'Review the supporting documentation attached at line level, such as quotes and contracts, before taking action.'],
        ['Validate the Purchase Requisition details', 'Confirm the header and line details are accurate and match the business request: Buying legal entity, Procurement category, Vendor, Quantity, Price, Financial dimensions and other line details.'],
        ['Review the Financial dimensions', 'Verify that the **Business Unit**, **Cost Centre** and **Activity** are correct for the purpose of the purchase.'],
        ['Comment on each action', 'Add a **Comment** explaining the reason for each action. Comments appear in the automated emails to the original requestor. Although system-optional, this step is recommended.']]))
    X.append(h5('Responsibility'))
    X += [bullet('L1, L2 and L3 Approvers: review and action the PRs routed to them by value and Cost Centre (see [[KC_RULES|P2P Approval Workflow Rules]]).'),
          bullet('P2P Shared Services: reassigns a pending approval or recalls a PR for another user, when asked.')]
    X.append(h5('Initiation'))
    X.append(bullet('A **Purchase Requisition is submitted into the approval workflow** (' + link('T2_3') + ').'))
    X.append(h5('Topic Overview'))
    X.append(lead('This topic includes these steps:'))
    X.append(overview_table([
        ('T3_1', 'Open **Work items assigned to me**, open the PR, review its header, lines, financial dimensions and attachments, then click **Workflow** and select **Approve**, **Reject**, **Request change** or **Delegate**, with a comment.', 'The PR approved, rejected or returned; an approved PR moves to the next level or becomes a PO.'),
        ('T3_2', 'Optional. Open the PR\'s **Workflow history**, select the pending work item, click **Reassign**, select the new approver and add a comment.', 'The pending approval with the new approver.'),
        ('T3_3', 'Optional. Open the PR\'s **Workflow history**, click **Recall**, enter the reason and confirm, then tell the preparer and requester.', 'The workflow cancelled; the preparer corrects and resubmits the PR.')]))
    # 3.1
    X.append(T('T3_1'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['A PR has been submitted into the approval workflow.', 'You are assigned as an approver for the PR, or are acting under delegated approval.'],
        ['The relevant Approver (L1, L2 or L3)'],
        [('*Check* the **Entity**.', 'Confirm you are signed into the correct **Legal Entity** (top-right).'),
         ('*Open* **Work items assigned to me**.', ['On the **Home Dashboard**, select a work item in **Work items assigned to me** to open the **Work items assigned to me** page.', ('img', 'src:image7')]),
         ('*Click* the **Work item ID**.', ['Select the Purchase Requisition\'s **Work item ID** from the list.', ('img', 'src:image8')]),
         ('*Review* the **Purchase Requisition**.', ['Review the PR before taking action:', '- **Purchase requisition header**: PR name, Preparer, dates and Business justification (Reason and Details)',
                                                     '- **Purchase requisition lines**: Procurement category, Product name, Quantity, Unit, Unit price, Net amount, Currency, Vendor account and Vendor name', '- **Line details**: Financial dimensions']),
         ('*Check* the **attachments**.', ['Select the first line (or the first line for each vendor), then click the **Attachments** icon.', ('note', 'The Attachments icon shows how many attachments the selected line has; select each line to see its own.'), ('img', 'src:image9')]),
         ('*Click* **Workflow** and select an **action**.', ['On the action pane, click **Workflow** and select the action:',
            ('nested', 'options', [['Approve', 'Approve the Purchase Requisition.'], ['Reject', 'Reject the Purchase Requisition.'], ['Request change', 'Return the PR to the preparer for updates.'],
                                   ['Delegate', 'Assign the approval task to another approver.'], ['View history', 'View the approval workflow history.']])]),
         ('*Enter* a **Comment**.', ['In the dialog box, enter a comment that explains the decision. When rejecting or requesting a change, include the reason, so the preparer can update and resubmit the PR.', ('note', 'Although this field may be system-optional, a comment is recommended.')]),
         ('*Check* the **outcome**.', ['After you act, the PR continues through the approval workflow:',
            ('nested', 'cases', [['You approved it, and the PR amount is within your financial limit.', 'D365 generates the PO and releases it for processing.'],
                                 ['You approved it, and the PR amount is above your financial limit.', 'The PR moves to the next approval level.'],
                                 ['You rejected it or requested a change.', 'The PR returns to the Super User or Shared Services representative who created it.']])])],
        ('complete', ['The PR is actioned: approved and moved on, or returned to the preparer.']),
        lead_text='Complete these steps to review and action a Purchase Requisition:'))
    # 3.2
    X.append(T('T3_2'))
    X.append(important('Reassign only moves an approval to the right person. If the PR went to the wrong approver because its Business Unit or Cost Centre is wrong, do not reassign: recall the PR (' + link('T3_3') + '), correct the financial dimensions and resubmit it, so it routes through the right approval hierarchy.'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['The PR is **In review** and a pending approval needs to move to another user, for example because the approver is on leave, has left the business or is not the right person.',
         'The requester or cost centre owner has confirmed the new approver, and the new approver holds the approval level for the PR amount (see [[KC_RULES|P2P Approval Workflow Rules]]).',
         'You have the PR number, the legal entity it was raised in, and the reason for the reassignment.'],
        ['P2P Shared Services'],
        [('*Check* the **Entity**.', 'Select the legal entity the PR was raised in (top-right). A PR is only visible in its own entity.'),
         ('*Click* **Modules**.', 'From the left-hand **Navigation Pane**, click **Modules**.'),
         ('*Navigate* to the **All purchase requisitions** page.', ['From the **Navigation Pane**, *select*:', '> Procurement and sourcing', '> Purchase requisitions', '> All purchase requisitions']),
         ('*Open* the **PR**.', 'Use the **Filter** box to find the PR by its number or name, check that its **Status** is **In review**, and select the PR number to open it.'),
         ('*Click* **Workflow**.', 'Click **Workflow** in the action pane. The **Purchase requisition review** panel shows the latest workflow action.'),
         ('*Click* **Workflow history**.', 'Click **Workflow history**. The **Workflow history** page opens for the PR\'s workflow instance.'),
         ('*Check* the **workflow instance**.', 'Under **General**, check that the **Status** is **Pending** and whether it has been **Escalated**. **Tracking details** lists each action so far and which user each work item sits with.'),
         ('*Select* the **work item**.', ['In the **Work items** section, select the row of the approver whose work item needs to move.', ('note', 'A PR can have several pending work items at once. Reassign moves only the one selected, and does not change any approval limit.')]),
         ('*Click* **Reassign**.', ['Click **Reassign** above the grid. The **Reassign work item** pane opens.',
            ('nested', 'cases', [['**Reassign** is not shown, or is unavailable.', '[[ext:rId16|Raise a D365 support ticket]] with the BAU Support team.']])], C['G340-07']),
         ('*Select* the **User**.', 'In **User**, start typing the new approver\'s name or user ID and select them from the lookup. Check that **Name** shows the person you expect. Never select the PR\'s preparer or requester, or yourself.'),
         ('*Enter* a **Comment**.', 'Enter why the work item is being reassigned and who confirmed it, for example *Approver on leave until 1/12; reassigned to the delegate confirmed by the requester*.'),
         ('*Click* **Reassign**.', 'Click **Reassign** to complete the change, or **Cancel** to close the pane without changing anything.'),
         ('*Check* the **reassignment**.', 'Refresh the **Workflow history** page. Check that **Work items** shows the new approver against the work item and that **Tracking details** shows the reassignment.'),
         ('*Notify* the **new approver**.', 'Outside D365, let the new approver know the PR is waiting for them, and keep the confirmation of the correct approver with the request.', None, 'offsys')],
        ('complete', ['The pending approval sits with the new approver, and the **Workflow history** records who reassigned it, to whom, when and why.']),
        lead_text='Complete these steps to reassign a pending Purchase Requisition approval:'))
    # 3.3
    X.append(T('T3_3'))
    X.append(important('Recall permanently stops the workflow and cannot be undone. The PR must be submitted again, which starts a new workflow from the first approval step. A preparer recalls their own PR with ' + link('T2_3_1') + '; use this topic only when the PR was created by another user who cannot recall it, or when its workflow has stopped with an error.'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['A PR created by another user is **In review**, and it has incorrect details, has routed to the wrong approver, or its workflow has stopped with an error.', 'The preparer or requester has asked for the recall or agreed to it.'],
        ['P2P Shared Services'],
        [('*Check* the **Entity**.', 'Select the legal entity the PR was raised in (top-right).'),
         ('*Click* **Modules**.', 'From the left-hand **Navigation Pane**, click **Modules**.'),
         ('*Navigate* to the **All purchase requisitions** page.', ['From the **Navigation Pane**, *select*:', '> Procurement and sourcing', '> Purchase requisitions', '> All purchase requisitions']),
         ('*Open* the **PR**.', 'Use the **Filter** box to find the PR by its number or name. Check that its **Status** is **In review** and note the **Preparer**, then select the PR number to open it.'),
         ('*Click* **Workflow**.', 'Click **Workflow** in the action pane.'),
         ('*Click* **Workflow history**.', 'Click **Workflow history** to open the **Workflow history** page for the PR\'s workflow instance.'),
         ('*Check* the **workflow status**.', ['Read the workflow status summary and the **Status** under **General**.',
            ('nested', 'cases', [['The status is **Stopped (error)**.', ['The workflow failed, for example because no approver was found for an approval step.', 'Fix the cause before the PR is resubmitted, for example the Business Unit or Cost Centre, or ask for the approval hierarchy to be updated; otherwise it fails again.']],
                                 ['The status is **Pending**.', 'Continue to the next step.']])]),
         ('*Click* **Recall**.', ['Click **Recall** on the action pane. The **Cancel workflow** pane asks *Do you want to permanently stop this workflow?*', ('nested', 'cases', [['**Recall** is not shown, or is unavailable.', '[[ext:rId16|Raise a D365 support ticket]] with the BAU Support team.']])]),
         ('*Enter* a **comment**.', 'In **Enter a comment**, type why the PR is being recalled and who asked for it, for example *Recalled at the request of the preparer to correct the cost centre*.'),
         ('*Click* **OK**.', 'Click **OK** to recall the PR, or **Cancel** to close the pane without changing anything.'),
         ('*Check* the **Tracking details**.', 'Scroll down the **Workflow history** page: **Tracking details** ends with a **Workflow Cancellation** entry, *Cancelled by* your name, and the **Work items** section is empty.'),
         ('*Notify* the **preparer and requester**.', 'Outside D365, tell the preparer and the requester that the PR has been recalled and why, so the preparer can correct it and submit it again (' + link('T2_3') + '). Keep the request for the recall with the record.', None, 'offsys')],
        ('complete', ['The workflow is cancelled and its pending work items removed; the preparer corrects the PR and resubmits it, which starts a new workflow.']),
        lead_text='Complete these steps to recall a Purchase Requisition for another user:'))
    # ---------- 4 ----------
    X.append(T('T4'))
    X.append(note('**Automation:** this step is completed automatically by D365; no user action is required.'))
    X.append(h5('Description'))
    X += [body('The **Generate Purchase Order** process automatically creates a Purchase Order (PO) in D365 F&O once a Purchase Requisition has received all required approvals. '
               'The system converts the approved requisition into a Purchase Order using its details: procurement category, lines, quantities, pricing and vendor information. A Reverse-logic PR produces a Blanket PO that keeps the reverse Quantity / Unit price structure.'),
          bullet('The Purchase Order is generated from the **approved requisition details** only.'),
          bullet('Any later change to the Purchase Order follows ' + link('T5_1') + '.'),
          bullet('The vendor receives the PO by system-generated email, unless every line of the requisition has **Site** = **RLPO**.'),
          body('Once the Purchase Order is generated, the Super User or Shared Services representative verifies it (' + link('T5') + ').')]
    X.append(h5('Responsibility'))
    X.append(bullet('D365 System: an automated function triggered by the completion of the PR approval workflow.'))
    X.append(h5('Initiation'))
    X.append(bullet('A Purchase Requisition **reaches final approval** in the approval workflow.'))
    # ---------- 5 ----------
    X.append(T('T5'))
    X.append(h5('Description'))
    X += [body('The **Verify Purchase Order is Confirmed** process is a **control step** in which the PO Owner reviews the system-generated Purchase Order in D365 F&O: vendor information, lines, quantities, pricing, financial dimensions and delivery details, '
               'against the approved Purchase Requisition and its supporting documentation.')]
    X.append(h5('Responsibility'))
    X += [bullet('Super User / Shared Services (PO Owner): owns the PRs they create and the POs generated from them; reviews the generated PO for accuracy and completeness.')]
    X.append(h5('Initiation'))
    X.append(bullet('A **Purchase Order is generated automatically** from an approved Purchase Requisition (' + link('T4') + ').'))
    X.append(h5('Topic Overview'))
    X.append(lead('This topic includes these steps:'))
    X.append(overview_table([
        ('T5_1', 'Optional. Open the PO, click **Purchase order** > **Request change**, then **Edit**, update the PO, click **Save**, then **Workflow** > **Submit** with a comment.', 'The PO amendment submitted; financial changes go to approval, non-financial changes are approved automatically.'),
        ('T5_2', 'Open the PO amendment from **Work items assigned to me**, review it, then click **Workflow** and select the action, with a comment.', 'The PO amendment approved, rejected or returned.')]))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['A Purchase Order has been generated automatically from an approved Purchase Requisition.'],
        ['Super User / Shared Services (PO Owner)'],
        [('*Check* the **Entity**.', 'Confirm you are signed into the correct **Legal Entity** (top-right).'),
         ('*Click* **Modules**.', 'From the left-hand **Navigation Pane**, click **Modules**.'),
         ('*Navigate* to the **All purchase orders** page.', ['From the **Navigation Pane**, *select*:', '> Procurement and sourcing', '> Purchase orders', '> All purchase orders']),
         ('*Open* the **Purchase Order**.', 'Find the PO, using **Filters** or **Search** if required (for example by Vendor account, Status or Purchase order number), and open it.'),
         ('*Review* the **Purchase Order header**.', ['Review the header details, as applicable:', '- Vendor account and vendor name', '- Delivery address and delivery date', '- Order and requested delivery dates']),
         ('*Review* the **Purchase Order lines**.', ['Review each line:', '- Product or service description', '- Quantity and unit price', '- Currency', '- Procurement category', '- Financial dimensions', '- Supporting attachments',
                                                    ('note', 'Pricing, quantities and financial dimensions must match the approved PR.')]),
         ('*Check* the **PO status**.', ['Check that the status on the right-hand side of the screen shows **Confirmed**.', ('img', 'src:image10')])],
        ('complete', ['The Purchase Order is verified and **Confirmed**. If something needs to change, continue to ' + link('T5_1') + '.']),
        lead_text='Complete these steps to verify that a Purchase Order is confirmed:'))
    # 5.1
    X.append(T('T5_1'))
    X.append(h5('Description'))
    X += [body('The **Request Purchase Order Amendment** process allows authorized users to request changes to an existing **Purchase Order (PO)** in D365 F&O, for example when the invoice value does not match the PO, the PO was issued to the vendor but needs correcting, '
               'or quantities, pricing, delivery details or other order information change.'),
          concept_table(['Amendment Type', 'Description', 'Approval'], [
              ['Financial amendments', 'Changes that affect the value or accounting of the PO: amount, quantities, prices, procurement category or financial dimensions.', 'Approval through the **PO Amendment Workflow**.'],
              ['Non-financial amendments', 'Changes that do not affect the value of the PO: delivery details, requester information, attachments or notes.', 'Approved automatically.'],
              ['Vendor account amendments', 'Cancel the Purchase Order and create a new PR-PO.', 'Not applicable.'],
              ['New lines', 'Cancel the Purchase Order and create a new PR-PO.', 'Not applicable.']]),
          body('When a Purchase Order is amended, D365 creates a new version of the PO with a version suffix, for example **-02** or **-03**, to track the amendment history. From the PO, the versions are on **Purchase** > **Journals** > **Purchase order confirmations**.'),
          note('Changes to **GST / VAT** and to the **FX Rate** can only be made when the vendor invoice is created. See 310 Vendor Invoices.', comment=C['G340-06'])]
    X.append(h5('Responsibility'))
    X.append(bullet('Super User / Shared Services (PO Owner): the representative who created the original request; updates the PO and submits the amendment into approval workflow.'))
    X.append(h5('Initiation'))
    X.append(bullet('An existing **Purchase Order** needs to change, for example its quantities, pricing, procurement category, financial dimensions or delivery details.'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['A Purchase Order has been identified with errors, or needs to change.'],
        ['Super User / Shared Services (PO Owner)'],
        [('*Check* the **Entity**.', 'Confirm you are signed into the correct **Legal Entity** (top-right).'),
         ('*Click* **Modules**.', 'From the left-hand **Navigation Pane**, click **Modules**.'),
         ('*Navigate* to the **All purchase orders** page.', ['From the **Navigation Pane**, *select*:', '> Procurement and sourcing', '> Purchase orders', '> All purchase orders']),
         ('*Open* the **Purchase Order**.', ['Click the **Purchase order** number link of the PO to change.', ('img', 'src:image11')]),
         ('*Click* the **Purchase order** tab.', 'The tab shows the actions available for the order.'),
         ('*Click* **Request change**.', ['Click **Request change**. The PO returns to **Draft** and **Edit** becomes available.', ('note', 'Only the original PR requester has access to **Request change** on this page.')], C['G340-05']),
         ('*Click* **Edit**.', ['Click **Edit** and update the PO, in line with the approved details:', '- **Purchase order header**: for example delivery address, order date, requested delivery date and purchaser',
                                '- **Purchase order lines**: for example Product name, Quantity, Unit price, Delivery date and Procurement category', '- **Line details**: financial dimensions, inventory dimensions, discounts, charges and tax information',
                                ('note', 'Depending on the PO status, some fields may be locked. Lines cannot be added, because each PO line must be linked to a PR.')]),
         ('*Click* **Save**.', 'Click **Save** to record the changes.'),
         ('*Click* **Workflow**.', 'Click **Workflow** to open the workflow options.'),
         ('*Click* **Submit**.', 'Click **Submit** to open the **Purchase order workflow - Submit** form.'),
         ('*Enter* a **Comment**.', 'Explain the reason for the change, to help the approvers.'),
         ('*Click* **Submit**.', ['Click **Submit** to send the amendment to the approvers.',
            ('nested', 'cases', [['The amendment is non-financial.', 'It is approved automatically; no approval is required.'],
                                 ['It is financial, up to USD 100,000.', 'L2 approval is required.'],
                                 ['It is financial, above USD 100,000.', 'L2 + L3 approval is required.']])])],
        ('complete', ['The PO amendment is submitted: approved automatically, or with its approvers (' + link('T5_2') + ').']),
        lead_text='Complete these steps to request a Purchase Order amendment:'))
    # 5.2
    X.append(T('T5_2'))
    X.append(h5('Description'))
    X += [body('The **Review & Action Purchase Order Amendment** process covers how designated approvers review and action a **Purchase Order amendment** submitted into workflow in D365: approve, reject, request a change or delegate. The steps are the same as for a Purchase Requisition (' + link('T3_1') + ').'),
          note('Approvers should regularly check their **Home Dashboard** > **Work items assigned to me** for PO amendments awaiting approval.')]
    X.append(h5('Responsibility'))
    X.append(bullet('L2 and L3 Approvers: review and action financial PO amendments, by value (see [[KC_RULES|P2P Approval Workflow Rules]]).'))
    X.append(h5('Initiation'))
    X.append(bullet('A **Purchase Order amendment** is submitted into approval workflow and needs manual approval (' + link('T5_1') + ').'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['A financial PO amendment has been submitted into the approval workflow, and you are assigned as its approver.'],
        ['The relevant Approver (L2 or L3)'],
        [('*Check* the **Entity**.', 'Confirm you are signed into the correct **Legal Entity** (top-right).'),
         ('*Open* **Work items assigned to me**.', 'On the **Home Dashboard**, select a work item in **Work items assigned to me**.'),
         ('*Click* the **Work item ID**.', 'Select the PO amendment\'s **Work item ID** from the list.'),
         ('*Review* the **PO amendment**.', 'Review the changed header, lines and financial dimensions, and the attachments, against the reason given in the comment.'),
         ('*Click* **Workflow** and select an **action**.', ['Click **Workflow** and select the action:', ('nested', 'options', [['Approve', 'Approve the amendment.'], ['Reject', 'Reject the amendment.'], ['Request change', 'Return the amendment to the PO Owner for updates.'], ['Delegate', 'Assign the approval task to another approver.']])]),
         ('*Enter* a **Comment**.', 'Enter a comment that explains the decision.')],
        ('complete', ['The PO amendment is approved, rejected or returned to the PO Owner.']),
        lead_text='Complete these steps to review and action a Purchase Order amendment:'))
    # ---------- 6 ----------
    X.append(T('T6'))
    X.append(note('This topic applies only to **three-way matching** POs.'))
    X.append(h5('Description'))
    X += [body('This step confirms that the requested **goods or services have been received** and are satisfactory before a goods receipt is recorded in D365, so that invoice processing can proceed and suppliers are only paid for what has been delivered. '
               'It is required for **three-way matching** purchase orders, where the purchase order, goods receipt and supplier invoice must align before payment.'),
          body('At WiseTech, this step may have been called a Goods Receipt (GR). In D365, the action and field name is **Product receipt**: **Goods Receipt = Product Receipt**.')]
    X.append(h5('Responsibility'))
    X += [bullet('Business Requestor: confirms that the goods or services have been received and meet business requirements.'),
          bullet('Super User / Shared Services (PO Owner): records the product receipt in D365.')]
    X.append(h5('Initiation'))
    X += [bullet('Goods are delivered, or services completed, by the supplier.'), bullet('Shared Services requests confirmation that goods or services have been received.'),
          bullet('An invoice has been received and a goods receipt is required before it can be processed.')]
    X.append(h5('Topic Overview'))
    X.append(lead('This topic includes these steps:'))
    X.append(overview_table([
        ('T6_1', 'Open the PO, click **Receive** > **Product receipt**, enter the receipt identifier, check the quantities, click **OK** and check the PO status.', 'The product receipt posted against the PO.'),
        ('T6_2', 'For a reverse-logic Blanket PO, post a product receipt with the **dollar value** received in **Quantity**, once for each portion of the commitment received.', 'A partial product receipt posted against the Blanket PO.')]))
    # 6.1
    X.append(T('T6_1'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['A confirmed Purchase Order exists in D365 F&O.', 'Goods or services have been received from the vendor.', 'Supporting delivery documentation, for example an invoice, delivery note or packing slip, is available.'],
        ['Super User / Shared Services (PO Owner)'],
        [('*Check* the **Entity**.', 'Confirm you are signed into the correct **Legal Entity** (top-right).'),
         ('*Click* **Modules**.', 'From the left-hand **Navigation Pane**, click **Modules**.'),
         ('*Navigate* to the **All purchase orders** page.', ['From the **Navigation Pane**, *select*:', '> Procurement and sourcing', '> Purchase orders', '> All purchase orders']),
         ('*Select* the **Purchase Order**.', 'Find and select the PO for the goods or services received.'),
         ('*Click* the **Receive** tab.', 'Open the **Receive** tab in the action pane.'),
         ('*Click* **Product receipt**.', 'In the **Generate** group, click **Product receipt**. The **Posting product receipt** form opens.'),
         ('*Enter* the **Product receipt**.', 'In the **Overview** section, enter the invoice number, delivery docket or other identifier in **Product receipt**.'),
         ('*Check* the **line quantities**.', ['D365 assumes the full quantity of every line is received; change the quantities only for a partial receipt:',
            ('nested', 'cases', [['Goods are received in full.', 'Confirm the ordered quantity matches the delivery documentation or invoice.'],
                                 ['Goods are partially received.', ['Enter the number of units received in **Quantity**, less than the ordered quantity.', 'For a line not yet received, enter 0.']]]),
            ('note', 'The quantity must match the goods actually received, to prevent invoice matching errors in Accounts Payable.')]),
         ('*Click* **OK**.', 'Click **OK** to post the product receipt against the PO.'),
         ('*Check* the **PO status**.', ['Check the status in the top-right corner of the PO page:', ('img', 'src:image12'),
            ('nested', 'cases', [['Goods are received in full.', 'The status is **Received**.'], ['Goods are partially received.', 'The status is **Open order**.']])])],
        ('complete', ['The product receipt is recorded against the Purchase Order.']),
        lead_text='Complete these steps to record a goods receipt (product receipt):'))
    # 6.2
    X.append(T('T6_2'))
    X.append(note('This subtopic applies only to reverse-logic Blanket POs configured for **three-way matching**. For two-way matching, no product receipt is needed: invoice processing goes from OCR validation to D365 posting. If the matching configuration is unclear, check the procurement category or ask the Procurement team.'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['A confirmed reverse-logic Blanket PO exists in D365 F&O, configured for three-way matching.', 'Goods or services have been received for a portion of the commitment value, and the dollar value of this receipt has been confirmed against the supporting documentation.'],
        ['Super User / Shared Services (PO Owner)'],
        [('*Check* the **Entity**.', 'Confirm you are signed into the correct **Legal Entity** (top-right).'),
         ('*Click* **Modules**.', 'From the left-hand **Navigation Pane**, click **Modules**.'),
         ('*Navigate* to the **All purchase orders** page.', ['From the **Navigation Pane**, *select*:', '> Procurement and sourcing', '> Purchase orders', '> All purchase orders']),
         ('*Select* the **Blanket PO**.', ['Find and select the Blanket PO for the goods or services received.', ('note', 'For a vendor with several active Blanket POs, take care to select the right one: a receipt against the wrong PO has to be reversed (' + link('T7') + ').')]),
         ('*Click* the **Receive** tab.', 'Open the **Receive** tab in the action pane.'),
         ('*Click* **Product receipt**.', 'In the **Generate** group, click **Product receipt**. The **Posting product receipt** form opens.'),
         ('*Enter* the **Product receipt**.', 'In the **Overview** section, enter the invoice number or other supporting reference in **Product receipt**.'),
         ('*Enter* the **Quantity** received.', ['On each line being received, enter the **dollar value** received in this receipt in **Quantity**, not a unit count:',
            ('nested', 'cases', [['A portion of the commitment is received (the usual case).', 'Enter its dollar value, for example 5000.00 for a $5,000 portion.'],
                                 ['The receipt relates to the buffer line.', 'Select the buffer line and enter the buffer portion received; the buffer line is independent of the commitment line.'],
                                 ['The PO also has standard lines.', 'For a standard line, enter the units received, as in ' + link('T6_1') + ', step 8.']]),
            ('important', 'The value in **Quantity** must match the dollar value being invoiced; a mismatch fails the D365 matching step and needs correcting.')]),
         ('*Click* **OK**.', 'Click **OK** to post the product receipt against the Blanket PO.'),
         ('*Check* the **PO status**.', ['Check the status in the top-right corner of the PO page:',
            ('nested', 'cases', [['The product receipts have consumed the full commitment (and buffer, if any).', 'The status is **Received**: the Blanket PO is fully receipted.'],
                                 ['The product receipts have consumed part of the commitment.', 'The status is **Open order**: further receipts and invoices are expected.']])])],
        ('complete', ['The product receipt is recorded against the Blanket PO. Repeat this procedure for each later receipt until the commitment is fully consumed.']),
        lead_text='Complete these steps to record a goods receipt for a reverse-logic Blanket Purchase Order:'))
    # ---------- 7 ----------
    X.append(T('T7'))
    X.append(note('An incorrect product receipt should be corrected as soon as it is found, before Accounts Payable processes the supplier invoice.'))
    X.append(h5('Description'))
    X += [body('A PO receipt reversal corrects a product receipt that was recorded incorrectly. It must be completed before Accounts Payable applies the vendor invoice to the receipt. Depending on the error, the receipt is either **amended**, by adjusting the received quantity, or **cancelled**, which reverses the product receipt completely. '
               'Reversing an incorrect receipt keeps receipt quantities and invoice matching accurate.')]
    X.append(h5('Responsibility'))
    X.append(bullet('Super User / Shared Services (PO Owner): reviews the incorrect receipt and decides whether to amend or cancel it, before invoice matching.'))
    X.append(h5('Initiation'))
    X += [bullet('A product receipt has been recorded with an incorrect quantity, against the wrong purchase order, or in error.'),
          bullet('A Business Requestor finds a discrepancy between the goods or services received and the quantity recorded, or Shared Services finds that a correction is needed before invoice processing.')]
    X.append(h5('Procedure'))
    X.append(procedure(
        ['The PO has been receipted in error, confirmed with the person who completed the transaction.', 'The vendor invoice has not yet been applied to the PO receipt.'],
        ['Super User / Shared Services (PO Owner)'],
        [('*Check* the **Entity**.', 'Confirm you are signed into the correct **Legal Entity** (top-right).'),
         ('*Click* **Modules**.', 'From the left-hand **Navigation Pane**, click **Modules**.'),
         ('*Navigate* to the **All purchase orders** page.', ['From the **Navigation Pane**, *select*:', '> Procurement and sourcing', '> Purchase orders', '> All purchase orders']),
         ('*Select* the **Purchase Order**.', 'Find the PO, using **Filters** or **Search** if required (for example by Vendor account, Status or Purchase order number), and select its line or open it.'),
         ('*Navigate* to the **Product receipt journal**.', ['From the action pane, *select*:', '> Receive', '> Journals', '> Product receipt']),
         ('*Select* the **incorrect receipt**.', 'Select the receipt to correct, identified by its **Product receipt** number and **Date**.'),
         ('*Correct* or *cancel* the **receipt**.', ['Do what fits the case:',
            ('nested', 'cases', [['The receipt quantity needs to change (the product receipt number stays).', ['Click **Correct** in the action pane.', 'Under **Lines**, change the quantity received.', 'Click **OK**.', 'On the **Lines** tab, check the received quantity.']],
                                 ['The receipt needs to be cancelled completely.', ['Click **Cancel** in the action pane.', 'Click **Yes** to confirm.', 'On the **Lines** tab, check the received quantity is 0.']]]),
            ('img', 'src:image13'), ('img', 'src:image14')])],
        ('complete', ['The product receipt is corrected or cancelled before the vendor invoice is applied.']),
        lead_text='Complete these steps to reverse a PO receipt:'))
    return X

def part3():
    X = [part('Part 3: Reports (Purchase Requisitions)', 'P3'), h5('Overview'),
         body('These reports and inquiries give quick access to requisition, purchase order and spend information for the **Procurement (Purchase Requisitions)** process.')]
    R = [('Purchase Requisition Statistics', ['Modules', 'Procurement and sourcing', 'Inquiries and reports', 'Purchase requisition statistics', 'Purchase requisition statistics'],
          'Header, line details and summarized totals for all purchase requisitions that are not in Draft, organized by employee.'),
         ('Purchase and Spend Analysis', ['Modules', 'Procurement and sourcing', 'Inquiries and reports', 'Purchase performance analysis', 'Purchase and spend analysis'],
          'A Power BI report with purchases by vendor, product, period and vendor location, and spend analysis by time and by vendor.'),
         ('Open Purchase Orders Report', ['Modules', 'Procurement and sourcing', 'Inquiries and reports', 'Status', 'Open purchase orders report'],
          'All open purchase orders, with their document statuses, including purchase inquiries, packing slips and purchase orders.'),
         ('Purchase Order Lines by Delivery Date Report', ['Modules', 'Procurement and sourcing', 'Inquiries and reports', 'Status', 'Purchase order lines by delivery date'],
          'Fully matched purchase orders, with the ordered quantities and the quantities still to be delivered.'),
         ('Purchase Order Lines by Item Report', ['Modules', 'Procurement and sourcing', 'Enquiries and reports', 'Status', 'Purchase order lines by item report'],
          'Open purchase order lines, including partly delivered and undelivered lines, by expense type or category and supplier, with aging amounts; it can be filtered by item number.'),
         ('Back-Order Report', ['Modules', 'Procurement and sourcing', 'Common', 'Vendors', 'All vendors', 'Procurement tab', 'Related information', 'Purchase orders', 'Backorder purchase lines'],
          'Outstanding purchase order lines for a vendor that have not been fulfilled within the expected timeframe.')]
    for title, nav, desc in R:
        X += [h5(title), report_table(nav, desc)]
    return X

KEYWORDS = [
    ('Purchase Requisition (PR) Keywords', ['Purchase Requisition', 'PR', 'Create PR', 'Raise PR', 'Submit PR', 'PR Workflow', 'PR Approval', 'Recall PR', 'Reassign Approval', 'Reverse-logic PR', 'RLPO', 'Blanket PO', 'Buffer Line', 'Site RLPO', 'Attention Information', 'Business Justification']),
    ('Purchase Order (PO) Keywords', ['Purchase Order', 'PO', 'Generate PO', 'Confirm PO', 'Review PO', 'Modify PO', 'PO Change Request', 'Request Change PO', 'PO Workflow', 'Confirmed PO', 'Open PO', 'PO Version Suffix', 'PO Amendment', 'PO Header', 'PO Line', 'PO Email']),
    ('Goods Receipt (GR), Product Receipt Keywords', ['Goods Receipt', 'Product Receipt', 'Packing Slip', 'Delivery Docket', 'Receive Goods', 'Partial Receipt', 'Full Receipt', '3-Way Match', 'PO Status Received', 'Open Order Status', 'Reverse PO Receipt']),
    ('Roles & Responsibilities Keywords', ['Business Requestor', 'Requisitioner', 'PR Approver', 'CFO Approval', 'PO Owner', 'Delegated Approver', 'Workflow Work Item', 'Work items assigned to me', 'Shared Services', 'Super User']),
    ('Financial & Coding Keywords', ['Financial Dimensions', 'Business Unit', 'Cost Centre', 'Activity', 'Main Account', 'Procurement Category', 'Vendor Account', 'Currency', 'Unit Price', 'Net Amount', 'GST', 'VAT', 'FX Rate', 'Accounting Date'])]

def keywords():
    W = [1814] * 5
    hdr = ''.join(tc(w, p(h, 'Table-Heading'), HDR) for w, (h, _) in zip(W, KEYWORDS))
    rowc = ''.join(tc(w, ''.join(p(k, 'Bullet12') for k in ks)) for w, (_, ks) in zip(W, KEYWORDS))
    return [h5('Keywords'), tbl(W, [f'<w:tr><w:trPr><w:tblHeader/></w:trPr>{hdr}</w:tr>', f'<w:tr>{rowc}</w:tr>'])]
