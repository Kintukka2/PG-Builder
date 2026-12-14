"""Part 1 to Part 3 of 360 Purchase Order Amendments and Maintenance v0.1.

Sources: 340 v3.5 5.1-5.2 and 350 5.1-5.2 (Request and Review & Action PO Amendment), the D365 approval thresholds list,
and the Procurement Operations SOPs in ../sources/ (amending the PO currency, amending tax invoice matching, closing out
remaining value on an RLPO). Each review comment starts with its register item ID (PG-Rules 6.3).
"""
from pgparts import *

OUTLINE = [
    (3, 'Request a Purchase Order Amendment', 'T1'),
    (4, 'Request a Purchase Order Amendment', 'T1_1'),
    (4, 'Change the Currency on a Purchase Order', 'T1_2'),
    (4, 'Change Tax Invoice Matching on a Purchase Order Line', 'T1_3'),
    (3, 'Review & Action a Purchase Order Amendment', 'T2'),
    (3, 'Close Out Remaining Value on a Reverse-Logic Purchase Order', 'T3'),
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

ERC = 'ext:rIdERC1'   # set by build.py: the D365 approval thresholds list on the Employee Resource Center

C = {
 'G360-01': ('G360-01: Who can request a change on a PO. 340 and 350 say only the original requester can use Request change; the SOPs on amending '
             'the currency and tax invoice matching have the Shared Services team do it. Asked in 340 round 1, Q04 (ADO 17890).'),
 'G360-02': ('G360-02: Currency and FX. 340 and 350 say GST/VAT and FX rate changes are made only when the vendor invoice is created; the SOP '
             'Amending the Currency on a PO changes the currency on the PO. Asked in 340 round 1, Q05 (ADO 17890). The SOP also says that if an invoice '
             'has already been posted against the PO, it "may" need to be reversed first: confirm when.'),
 'G360-03': ('G360-03: Tax invoice matching values. The SOP Amending Invoice Matching on a PO gives the path (Line details > Setup > Tax invoice '
             'matching) but no purpose and no values. Asked in 340 round 1, Q08 (ADO 17890).'),
 'G360-04': ('G360-04: Version suffix. 340 says the first amended version is -02; 350 says -01. Confirm the suffix of the first amendment.'),
 'G360-05': ('G360-05: Close-out scope. The SOP covers RLPOs only. Confirm whether the same Deliver remainder > Cancel quantity steps close out '
             'remaining value on a standard PO, so the topic can cover any PO.'),
 'G360-06': ('G360-06: Close-out approval. The SOP resubmits the PO to workflow after the close-out, and says closing out does not change the PO '
             'total. Confirm whether this goes to approval as a financial amendment (L2, or L2 + L3) or is approved automatically.'),
 'G360-07': ('G360-07: New lines on a PO. 340 says lines cannot be added because each PO line must be linked to a PR, and a new line means a new '
             'PR and PO. 350 says nothing for a PO released from a Purchase Agreement. Confirm what applies to a PO released from a PA.'),
}
QMAP = {'G360-04': 'Q01', 'G360-05': 'Q02', 'G360-06': 'Q03', 'G360-07': 'Q04'}
for _k, _q in QMAP.items(): C[_k] = '[%s] %s' % (_q, C[_k])

NAV_PO = ['From the **Navigation Pane**, *select*:', '> Procurement and sourcing', '> Purchase orders', '> All purchase orders']

def part1():
    X = [part('Part 1: What do I need to know? (Purchase Order Amendments and Maintenance)', 'P1'),
         h4plain('High-level process', 'P1_HLP', pagebreak=False), h5('Part Description')]
    X += [body('A **Purchase Order (PO)** is generated from an approved Purchase Requisition, or released from an approved Purchase Agreement. This guide covers what happens when an existing PO has to change: '
               'the PO Owner **requests a change**, edits the PO and submits the **PO amendment** into the approval workflow; financial amendments are approved by the L2 or L2 + L3 Approvers, and non-financial amendments are approved automatically.'),
          body('It also covers two specific amendments, **changing the currency** of a PO and **changing tax invoice matching** on a PO line, and **closing out the remaining value** on a reverse-logic PO that will not be invoiced, so the PO no longer shows open commitment.'),
          body('Raising the PO in the first place is covered by 340 Procurement (Purchase Requisitions) and 350 Procurement (Purchase Agreements).')]
    X.append(h5('Initiation'))
    X += [bullet('An existing PO needs to change: the invoice value does not match the PO, the PO was issued to the vendor but needs correcting, or quantities, pricing, delivery details or other order information change.'),
          bullet('A PO was raised in the wrong currency, or with the wrong tax invoice matching on a line.'),
          bullet('A reverse-logic PO has value left on it that will not be invoiced, for example because a contract or lease ends early, the PO is replaced by a new one, or the forecast was higher than the actual spend.')]
    X.append(h5('Stream'))
    X.append(body('Purchase Order amendments form part of the **Procure-to-Pay (P2P) stream**, in the **Procurement** process area.'))
    X.append(stream_table('P2P', 'Procurement (Purchase Orders)', ['Super User / Shared Services (PO Owner)', 'L2 Approver (SLT Approver or Delegate)', 'L3 Approver (CFO)',
                                                                   'Requester or budget owner', 'Procurement Operations', 'P2P Shared Services']))
    X.append(h5('Process'))
    X.append(body('The high-level process is as follows:'))
    X.append(process_table([
        (1, 'T1', 'Super User / Shared Services (PO Owner)', 'When an existing PO needs to change.', 'D365'),
        (2, 'T2', 'L2 + L3 Approvers', 'After a financial PO amendment is submitted into the approval workflow.', 'D365'),
        (3, 'T3', 'Procurement Operations', 'When a reverse-logic PO has value left that will not be invoiced, confirmed by the requester or budget owner.', 'D365')]))

    X.append(h4plain('Roles and responsibilities', 'P1_ROLES'))
    X.append(h5('Overview'))
    X.append(body('The PO Owner, the Super User or Shared Services representative who raised the original request, requests and submits PO amendments. The L2 and L3 Approvers approve financial amendments. '
                  'Procurement Operations closes out remaining value on a reverse-logic PO at the request of the requester or budget owner, with P2P Shared Services supporting.'))
    roles = ['Super User / Shared Services (PO Owner)', 'L2 + L3 Approvers', 'Requester or budget owner', 'Procurement Operations', 'P2P Shared Services']
    X.append(roles_matrix(roles, [('T1', 'RI   '), ('T1_1', 'RI   '), ('T1_2', 'RI   '), ('T1_3', 'RI   '), ('T2', ' R   '), ('T3', 'I IRI')]))
    X.append(tableinfo('*R = Responsible; I = Informed'))

    X.append(h4plain('Key concepts', 'P1_KC'))
    X.append(h5('Overview'))
    X.append(body('This section explains the **key concepts for changing an existing Purchase Order**: the kinds of amendment, how they are approved, PO versions, and the remaining quantity on a PO line.'))
    X.append(h5('Amendment Types', 'KC_TYPES'))
    X.append(concept_table(['Amendment Type', 'Description', 'Approval'], [
        ['Financial amendments', 'Changes that affect the value or accounting of the PO: amount, quantities, prices, procurement category or financial dimensions.', 'Approval through the PO amendment workflow (see [[KC_APPROVAL|PO Amendment Approval]]).'],
        ['Non-financial amendments', 'Changes that do not affect the value of the PO: delivery details, requester information, attachments or notes.', 'Approved automatically.'],
        ['Vendor account change', 'Cancel the PO and raise a new requisition and PO.', 'Not applicable.'],
        ['New lines', 'Cancel the PO and raise a new requisition and PO.', 'Not applicable.']]))
    X.append(note('Changes to **GST / VAT** and to the **FX Rate** can only be made when the vendor invoice is created. See 310 Vendor Invoices.'))
    X.append(h5('PO Amendment Approval', 'KC_APPROVAL'))
    X.append(body('Financial PO amendments go straight to L2 approval, and to L3 as well above USD 100,000; non-financial amendments are approved automatically. The approvers for each cost center are listed in the [[' + ERC + '|D365 Cost Centers, Financial Approvers and approval hierarchy]].'))
    X.append(concept_table(['Scenario (USD equivalent)', 'Required Approvals'], [
        ['Non-financial changes', '**Auto-approved** (no approvals required)'], ['Financial changes, up to USD 100,000', '**L2**'], ['Financial changes, more than USD 100,000', '**L2 + L3**']]))
    X.append(h5('PO Versions', 'KC_VERSIONS'))
    X.append(body('When a PO is amended, D365 creates a new version of the PO with a version suffix, for example **-02** or **-03**, to track the amendment history. From the PO, the versions are on **Purchase** > **Journals** > **Purchase order confirmations**.', comment=C['G360-04']))
    X.append(h5('Deliver Remainder', 'KC_REMAINDER'))
    X.append(body('The **Deliver remainder** of a PO line is the quantity still open on it: the value that can still be received and invoiced. On a reverse-logic PO, where **Quantity** holds a dollar value, it is the dollar value still open.'))
    X.append(concept_table(['Action on a line', 'What it does'], [
        ['Update line > Deliver remainder > **Cancel quantity**', 'Sets the remaining quantity to zero. The line keeps its quantity and price, so the PO total does not change, but nothing more can be received or invoiced against it.'],
        ['Update line > Deliver remainder, with a lower quantity and **OK**', 'Closes part of the line: the quantity entered stays open.'],
        ['Update line > **Finalise**', 'Closes the line permanently; it cannot be reversed. Do not use it to close out remaining value unless P2P Shared Services asks you to.'],
        ['**Remove**', 'Deletes a line. Do not use it on lines that have been received or invoiced.']]))
    X.append(h5('Tax Invoice Matching', 'KC_TAXMATCH'))
    X.append(body('Each PO line has a **Tax invoice matching** setting, on **Line details** > **Setup**.'))
    X.append(action_note('{{Values of Tax invoice matching, and when each is used: to be confirmed.}}', comment=C['G360-03']))
    return X

def part2():
    X = [part('Part 2: How do I do it? (Purchase Order Amendments and Maintenance)', 'P2')]
    # ---------- 1 ----------
    X.append(T('T1', pagebreak=False))
    X.append(h5('Description'))
    X += [body('The **Request a Purchase Order Amendment** topic covers how the PO Owner changes an existing **Purchase Order** in D365 F&O: request a change, which returns the PO to **Draft**, edit it, and submit the amendment into the approval workflow. '
               'D365 then creates a new version of the PO. Financial amendments go to approval; non-financial amendments are approved automatically.'),
          body('Two amendments have extra steps: changing the currency, because D365 recalculates the prices, and changing tax invoice matching on a line.')]
    X.append(h5('Responsibility'))
    X.append(bullet('Super User / Shared Services (PO Owner): the representative who created the original request; updates the PO and submits the amendment into the approval workflow.', comment=C['G360-01']))
    X.append(h5('Initiation'))
    X.append(bullet('An existing PO needs to change, for example its quantities, pricing, procurement category, financial dimensions, delivery details, currency or tax invoice matching.'))
    X.append(h5('Topic Overview'))
    X.append(lead('This topic includes these steps:'))
    X.append(overview_table([
        ('T1_1', 'Open the PO, click **Purchase order** > **Request change**, then **Edit**, update the PO, click **Save**, then **Workflow** > **Submit** with a comment.', 'The PO amendment submitted: approved automatically, or with its approvers.'),
        ('T1_2', 'Optional. Request a change, change the **Currency** on the header **Setup** FastTab, confirm the price recalculation, re-enter each line\'s **Unit price**, then save and submit.', 'The PO in the correct currency, with the supplier\'s prices, submitted for approval.'),
        ('T1_3', 'Optional. Request a change, select the line, change **Tax invoice matching** on **Line details** > **Setup**, then save and submit.', 'The PO line with the corrected tax invoice matching, submitted for approval.')]))
    # 1.1
    X.append(T('T1_1'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['A Purchase Order has been identified with errors, or needs to change.'],
        ['Super User / Shared Services (PO Owner)'],
        [('*Check* the **Entity**.', 'Confirm you are signed into the correct **Legal Entity** (top-right).'),
         ('*Click* **Modules**.', 'From the left-hand **Navigation Pane**, click **Modules**.'),
         ('*Navigate* to the **All purchase orders** page.', NAV_PO),
         ('*Open* the **Purchase Order**.', 'Click the **Purchase order** number link of the PO to change.'),
         ('*Click* the **Purchase order** tab.', 'The tab shows the actions available for the order.'),
         ('*Click* **Request change**.', ['Click **Request change**. The PO returns to **Draft** and **Edit** becomes available.', ('note', 'Only the original requester has access to **Request change** on this page.')]),
         ('*Click* **Edit**.', ['Click **Edit** and update the PO, in line with the approved details:', '- **Purchase order header**: for example delivery address, order date, requested delivery date and purchaser',
                                '- **Purchase order lines**: for example Product name, Quantity, Unit price, Delivery date and Procurement category', '- **Line details**: financial dimensions, inventory dimensions, discounts, charges and tax information',
                                ('note', 'Depending on the PO status, some fields may be locked. To change the vendor account, or to add lines, cancel the PO and raise a new requisition and PO.')], C['G360-07']),
         ('*Click* **Save**.', 'Click **Save** to record the changes.'),
         ('*Click* **Workflow**.', 'Click **Workflow** to open the workflow options.'),
         ('*Click* **Submit**.', 'Click **Submit** to open the **Purchase order workflow - Submit** form.'),
         ('*Enter* a **Comment**.', 'Explain the reason for the change, to help the approvers.'),
         ('*Click* **Submit**.', ['Click **Submit** to send the amendment into the approval workflow. D365 creates a new version of the PO.',
            ('nested', 'cases', [['The amendment is non-financial.', 'It is approved automatically.'],
                                 ['It is financial, up to USD 100,000.', ['L2 approval is required.', 'Continue to ' + link('T2') + '.']],
                                 ['It is financial, more than USD 100,000.', ['L2 + L3 approval is required.', 'Continue to ' + link('T2') + '.']]])])],
        ('complete', ['The PO amendment is submitted: approved automatically, or with its approvers.']),
        lead_text='Complete these steps to request a Purchase Order amendment:'))
    # 1.2
    X.append(T('T1_2'))
    X.append(important('As soon as the currency is changed, D365 converts the existing line prices into the new currency at the exchange rate, so they no longer match the supplier\'s figures. Re-enter every line price, and any charges, afterwards.'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['The PO was raised in the wrong currency, for example the supplier invoices in USD but the PO was created in AUD.', 'The supplier quote or invoice shows the correct currency and prices.',
         'No invoice has been posted against the PO; if one has, it may need to be reversed first.'],
        ['Super User / Shared Services (PO Owner)'],
        [('*Check* the **Entity**.', 'Confirm you are signed into the correct **Legal Entity** (top-right).'),
         ('*Click* **Modules**.', 'From the left-hand **Navigation Pane**, click **Modules**.'),
         ('*Navigate* to the **All purchase orders** page.', NAV_PO),
         ('*Open* the **Purchase Order**.', 'Click the **Purchase order** number link of the PO to change.'),
         ('*Click* **Request change**.', 'On the **Purchase order** tab of the action pane, click **Request change**. The PO returns to **Draft**.'),
         ('*Click* **Edit**.', 'Click **Edit** so the PO can be changed.'),
         ('*Select* the correct **Currency**.', 'Open the PO header (**Header** view), and on the **Setup** FastTab select the correct currency in **Currency**.', C['G360-02']),
         ('*Click* **OK**.', 'A message says the prices will be recalculated. Click **OK**: D365 applies the exchange rate and converts the existing prices into the new currency.'),
         ('*Enter* the **Unit price** of each line.', 'Return to the PO lines and enter each line\'s **Unit price**, and any charges, as shown on the supplier quote or invoice in the new currency.'),
         ('*Check* the **totals**.', 'Check that each line total and the PO total match the supplier document.'),
         ('*Click* **Save**.', 'Click **Save** to record the changes.'),
         ('*Click* **Workflow**.', 'Click **Workflow** to open the workflow options.'),
         ('*Click* **Submit**.', ['Click **Submit**, enter a comment explaining the change, and submit the PO for approval.', ('note', 'The new currency and prices take effect only once the PO amendment is approved (' + link('T2') + ').')])],
        ('complete', ['The PO is in the correct currency, with the supplier\'s prices, and submitted for approval.']),
        lead_text='Complete these steps to change the currency on a Purchase Order:'))
    # 1.3
    X.append(T('T1_3'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['The tax invoice matching on an existing PO line is incorrect.'],
        ['Super User / Shared Services (PO Owner)'],
        [('*Check* the **Entity**.', 'Confirm you are signed into the correct **Legal Entity** (top-right).'),
         ('*Click* **Modules**.', 'From the left-hand **Navigation Pane**, click **Modules**.'),
         ('*Navigate* to the **All purchase orders** page.', NAV_PO),
         ('*Open* the **Purchase Order**.', 'Click the **Purchase order** number link of the PO to change.'),
         ('*Click* **Request change**.', 'On the **Purchase order** tab of the action pane, click **Request change**. The PO returns to **Draft**.'),
         ('*Click* **Edit**.', 'Click **Edit** so the PO can be changed.'),
         ('*Select* the **line**.', 'Select the line whose tax invoice matching needs to change.'),
         ('*Select* the **Tax invoice matching** value.', ['Expand **Line details**, open the **Setup** tab, and select the required value in **Tax invoice matching**.', 'For the values and when to use each, see [[KC_TAXMATCH|Tax Invoice Matching]].']),
         ('*Click* **Save**.', 'Click **Save** to record the change.'),
         ('*Click* **Workflow**.', 'Click **Workflow** to open the workflow options.'),
         ('*Click* **Submit**.', ['Click **Submit**, enter a comment explaining the change, and submit the PO for approval.', ('note', 'The new setting takes effect only once the PO amendment is approved (' + link('T2') + ').')])],
        ('complete', ['The PO line has the corrected tax invoice matching, submitted for approval.']),
        lead_text='Complete these steps to change tax invoice matching on a Purchase Order line:'))
    # ---------- 2 ----------
    X.append(T('T2'))
    X.append(h5('Description'))
    X += [body('The **Review & Action a Purchase Order Amendment** process covers how the designated approvers review and action a **PO amendment** submitted into workflow in D365: approve, reject, request a change or delegate. Approvers receive workflow notifications and assigned work items, and open the amendment from their work items.'),
          note('Approvers should regularly check their **Home Dashboard** > **Work items assigned to me** for PO amendments awaiting approval.')]
    X.append(h5('Responsibility'))
    X.append(bullet('L2 and L3 Approvers: review and action financial PO amendments, by value (see [[KC_APPROVAL|PO Amendment Approval]]).'))
    X.append(h5('Initiation'))
    X.append(bullet('A financial **PO amendment** is submitted into the approval workflow (' + link('T1') + ').'))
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
    # ---------- 3 ----------
    X.append(T('T3'))
    X.append(h5('Description'))
    X += [body('This topic closes out the **remaining value** on a reverse-logic PO (RLPO) that will not be invoiced, by cancelling the **Deliver remainder** on the lines no longer needed, so the PO no longer shows open commitment that will not be spent. '
               'The lines keep their quantity and price, so the PO still shows what was ordered, but nothing more can be received or invoiced against them (see [[KC_REMAINDER|Deliver Remainder]]).', comment=C['G360-05']),
          important('Only close out value that will not be invoiced. Check with the requester or budget owner that no invoice for those lines is expected or waiting: an invoice that arrives after a line is closed cannot match to the PO.')]
    X.append(h5('Responsibility'))
    X += [bullet('Requester or budget owner: confirms which lines or months will not be invoiced and asks for the remaining value to be closed out.'),
          bullet('Procurement Operations: checks the request, cancels the remaining quantity on the agreed lines and confirms the change on the PO.'),
          bullet('P2P Shared Services: supports D365 issues and any line that cannot be updated.')]
    X.append(h5('Initiation'))
    X.append(bullet('An RLPO has value left that will not be invoiced: a contract or lease ends early, the RLPO is replaced by a new PO, or the forecast was higher than the actual spend.'))
    X.append(h5('Procedure'))
    X.append(procedure(
        ['Written confirmation from the requester or budget owner that the remaining value is no longer needed, and a check that no invoices for those lines are pending.', 'The RLPO number and the lines or months to close out.'],
        ['Procurement Operations'],
        [('*Check* the **Entity**.', 'Select the legal entity the RLPO was raised in (top-right). A purchase order is only visible in its own entity.'),
         ('*Click* **Modules**.', 'From the left-hand **Navigation Pane**, click **Modules**.'),
         ('*Navigate* to the **All purchase orders** page.', NAV_PO),
         ('*Filter* the list by **Purchase order**.', 'Select the arrow on the **Purchase order** column heading, enter the PO number in the box under **contains**, and select **Apply**.'),
         ('*Open* the **RLPO**.', 'Check the vendor name and the purchase order status (for example **Open order**) in the filtered list, then select the PO number to open it.'),
         ('*Click* **Request change**.', 'On the **Purchase order** tab of the action pane, click **Request change**. The PO returns to **Draft** so its lines can be updated; check that the approval status shows **Draft**.', C['G360-06']),
         ('*Review* the **lines**.', 'On the **Lines** tab, the **Deliver remainder** column shows the quantity still open on each line. Decide which lines are no longer needed, for example months that will not be billed.'),
         ('*Select* the **line**.', 'Select the line to close out.'),
         ('*Click* **Deliver remainder**.', 'On the **Purchase order lines** toolbar, open **Update line** and select **Deliver remainder**. The **Update remaining quantity** pane opens with the line\'s current **Deliver remainder**.'),
         ('*Click* **Cancel quantity**.', ['Do what fits the case:',
            ('nested', 'cases', [['The whole remaining quantity is to be closed.', 'Click **Cancel quantity**: the remaining quantity is set to zero and the pane closes.'],
                                 ['Only part of the line is to be closed.', ['Enter the quantity still needed in **Deliver remainder**.', 'Click **OK**.']],
                                 ['You opened the wrong line.', 'Click **Cancel** to close the pane without changing anything.']])]),
         ('*Repeat* steps 8 to 10 for each line.', 'Close out every other line agreed with the requester or budget owner.'),
         ('*Check* the **Deliver remainder** column.', ['Each closed line now shows an empty Deliver remainder; lines still needed keep their remaining quantity.',
            ('nested', 'cases', [['A line was cancelled by mistake.', ['Select the line.', 'Open **Update line** > **Deliver remainder**.', 'Enter the quantity that should still be open and click **OK**.']],
                                 ['**Update line** is unavailable, or the change is blocked.', ['Check the PO\'s approval status and purchase order status.', 'Contact P2P Shared Services, or [[ext:rId16|Raise a D365 support ticket]].']]])]),
         ('*Click* **Workflow**.', 'On the purchase order action pane, click **Workflow** and select **Submit**.'),
         ('*Enter* a **Comment**.', 'Explain why the remaining value is being closed out, for example that the lease has ended.'),
         ('*Click* **Submit**.', 'Click **Submit**. The approval status changes to **In review** and the PO goes through the approval workflow again.'),
         ('*Check* the **approval status**.', 'Check that the approval status returns to **Approved** once the workflow is complete. Keep the requester\'s or budget owner\'s confirmation with the request, as the reason for the close-out.')],
        ('complete', ['Each closed line shows an empty Deliver remainder; the PO keeps its original quantity, price and total, and no further value can be received or invoiced against those lines.']),
        lead_text='Complete these steps to close out remaining value on a reverse-logic Purchase Order:'))
    return X

def part3():
    X = [part('Part 3: Reports (Purchase Order Amendments and Maintenance)', 'P3'), h5('Overview'),
         body('These reports give quick access to open purchase orders and the quantities still to be delivered, which an amendment or a close-out changes.')]
    for title, nav, desc in [
        ('Open Purchase Orders Report', ['Modules', 'Procurement and sourcing', 'Inquiries and reports', 'Status', 'Open purchase orders report'], 'All open purchase orders, with their document statuses, including purchase inquiries, packing slips and purchase orders.'),
        ('Purchase Order Lines by Delivery Date Report', ['Modules', 'Procurement and sourcing', 'Inquiries and reports', 'Status', 'Purchase order lines by delivery date'], 'Fully matched purchase orders, with the ordered quantities and the quantities still to be delivered.')]:
        X += [h5(title), report_table(nav, desc)]
    return X
