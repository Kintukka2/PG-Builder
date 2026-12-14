// Builds Q3403 Create and Submit a Purchase Requisition from the QRG master template's components (D-128).
//
//   node streams/procurement/q3403-create-and-submit-a-purchase-requisition/build/build_q3403.js
//   python3 templates/QRG/build/fix.py "<the CLAUDE- file>"
//   python3 streams/procurement/q3403-create-and-submit-a-purchase-requisition/build/add_comments.py "<the CLAUDE- file>" streams/procurement/q3403-create-and-submit-a-purchase-requisition/build/comments_q3403.json
//
// The content comes from sources/Creating and submitting a Purchase Requisition - SOP.docx (V0.1, 19 November 2026,
// approved by the Procurement BPO and in use in Procurement). Screenshots are the SOP's, cropped to the controls the
// steps use, so no person's name shows. The three ACTION notes (items Q3403-01 to Q3403-03) carry Word review
// comments, added after fix.py (see the register).
const fs = require('fs');
const path = require('path');
const Q = require('../../../../templates/QRG/build/build.js');
const { P, box, descriptionBox, heading, fieldTable, stepTable, link, FORM, Paragraph, TextRun, ImageRun, ExternalHyperlink, Packer } = Q;

const DIR = path.join(__dirname, '..');
const FILE = 'CLAUDE-Q3403-Create and Submit a Purchase Requisition QRG v0.1.docx';
const PG340 = 'https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/340-Procurement%20(Purchase%20Requisitions)%20PG.pdf';
const P2P = 'mailto:P2PSharedServices.Mailbox@wisetechglobal.com';
const shot = (name) => fs.readFileSync(path.join(DIR, 'screenshots', name));

function figure(name, w, h, alt) {
  return new Paragraph({ spacing: { before: 120, after: 0 }, children: [new ImageRun({ type: 'png', data: shot(name), transformation: { width: w, height: h }, altText: { title: alt, description: alt, name } })] });
}
const ticket = (style) => new ExternalHyperlink({ link: FORM, children: [new TextRun({ text: 'Raise a D365 support ticket', style })] });
const p2p = (style) => new ExternalHyperlink({ link: P2P, children: [new TextRun({ text: 'P2P Shared Services', style })] });

const spec = {
  docTitle: 'Q3403 Create and Submit a Purchase Requisition',
  docDescription: 'Quick Reference Guide Q3403, v0.1',
  code: 'Q3403', version: 'V0.1', bandTitle: 'Create and Submit a Purchase Requisition',
  sidebar: {
    who: ['Anyone who prepares purchase requisitions in D365, and Procurement Operations reviewers.'],
    when: ['Goods or services must be bought from a supplier through D365: a quote, contract, SOW or invoice needs a PR and PO.'],
    where: ['Procurement and sourcing › Purchase requisitions › All purchase requisitions (or Purchase requisitions prepared by me)'],
    help: () => [
      new TextRun('Not sure which Business Unit or Cost Centre to use? Contact '),
      link('P2P Shared Services', P2P, 'QRGSidebarLink'), new TextRun(' before you submit. Something missing in D365? '),
      link('Raise a D365 support ticket', FORM, 'QRGSidebarLink'), new TextRun('.'),
    ],
    watch: ['The Entity and the Cost Centre are hard to fix later. A PR in the wrong entity is cancelled and recreated; a wrong Cost Centre sends it to the wrong approver.'],
    links: () => [[link('340 Procurement (Purchase Requisitions)', PG340, 'QRGSidebarLink')]],
  },
  page1: (w1) => [
    P('QRGTopLine', ['Quick Reference Guide · Q3403 · Procurement']),
    P('QRGTitle', ['Create and Submit a Purchase Requisition']),
    descriptionBox(w1, ['Create a ', 'b:purchase requisition (PR)', ' with its header, lines and ', 'b:financial dimensions',
      ', attach the supporting document and submit it into the ', 'b:approval workflow', '. Once approved, a ', 'b:purchase order (PO)', ' is raised with the supplier.']),
    heading('01', 'Create the requisition'),
    stepTable(w1, [
      { text: ['v:Check', ' the ', 'b:Entity', ', top right: the WiseTech company that buys and that the quote or invoice is addressed to.'] },
      { text: ['v:Click', ' ', 'b:Modules', ' › ', 'b:Procurement and sourcing', ' › ', 'b:Purchase requisitions', ' › ', 'b:All purchase requisitions', ' (or ', 'b:Purchase requisitions prepared by me', ').'] },
      { text: ['v:Click', ' ', 'b:+ New', '. The ', 'b:Create purchase requisition', ' panel opens with the next PR number.'] },
      { text: ['v:Enter', ' the ', 'b:Name', ': the supplier and the document reference, with the invoice or contract number if you have one.'], extra: (w) => [
        ...box(w, ['k:Example', '  Dell Quote 3865628474']),
      ] },
      { text: ['v:Click', ' ', 'b:OK', '. ', 'b:Requested date', ' and ', 'b:Accounting date', ' default to today; the PR opens in ', 'b:Draft', '.'], extra: (w) => [
        figure('fig1-create-panel.png', 190, 150, 'The Create purchase requisition panel with the PR number, Name, Requested date and Accounting date'),
      ] },
      { text: ['In ', 'b:Business justification', ', ', 'v:select', ' the ', 'b:Reason', ' that best fits. It affects nothing downstream: if none matches, choose the closest.'] },
      { text: ['v:Enter', ' the ', 'b:Details', ': what is being bought, who it is for and who requested it.'], extra: (w) => [
        ...box(w, ['k:Example', '  Dell laptop for facilities team member. Requester: (the requester’s name)']),
      ] },
    ]),
  ],
  page2: (w2) => [
    heading('02', 'Add each line'),
    stepTable(w2, [
      { text: ['In ', 'b:Purchase requisition lines', ', ', 'v:click', ' ', 'b:+ Add line', '. ', 'b:Requester', ' and ', 'b:Buying legal entity', ' default to you and your entity.'] },
      { text: ['v:Select', ' the ', 'b:Procurement category', ': expand the group and choose the most specific category, then ', 'b:OK', '.'], extra: (w) => [
        ...box(w, ['k:Note', '  ', 'b:Item description', ' and ', 'b:Item GST group', ' fill in from the category, so choose it carefully. Check the D365 Procurement categories taxonomy ', 'a:[Link to be added: item Q3403-01]', '.']),
        figure('fig2-category-list.png', 210, 172, 'The Procurement category drop-down with IT hardware - Global expanded'),
        P('QRGCaption', ['b:Procurement category', ': expand a group (here ', 'b:IT hardware - Global', ') and select the most specific category.']),
      ] },
      { text: ['v:Enter', ' the product and pricing details.'], extra: (w) => [
        fieldTable(w, ['Field', 'What to do'], [
          ['Product name', ['A description of the item or service, for example ', 'b:Dell laptop', '.']],
          ['Quantity', ['The number of units.']],
          ['Unit', ['The unit of measure, for example ', 'b:Ea', '.']],
          ['Unit price', ['The price per unit excluding GST, as on the supporting document. ', 'b:Net amount', ' calculates.']],
        ]),
      ] },
      { text: ['v:Select', ' the supplier in ', 'b:Vendor account', '. ', 'b:Vendor name', ', ', 'b:Currency', ' and ', 'b:GST group', ' fill in from the vendor.'] },
      { text: ['v:Check', ' that the ', 'b:Currency', ' matches the supporting document: selecting the vendor resets it.'] },
      { text: ['In ', 'b:Line details', ', ', 'v:click', ' the ', 'b:Financial dimensions', ' tab.'] },
      { text: ['v:Enter', ' the financial dimensions.'], extra: (w) => [
        fieldTable(w, ['Field', 'What to do'], [
          ['Activity', ['The project code. Not a project: ', 'b:999999', ' (Activity not required).']],
          ['BusinessUnit', ['The business unit the spend belongs to. For example, spend related to E2open but billed to WiseTech Global: ', 'b:E2open', '.']],
          ['CostCenter', ['The cost center of the requesting team. It decides who approves the PR and which team the spend is reported against.']],
          ['MainAccount', ['Leave blank: the procurement category fills it in.']],
        ]),
        new Paragraph({ style: 'QRGSpacer' }),
        ...box(w, ['k:Note', '  Confirm the Business Unit and Cost Centre with the requester; never rely on defaults or copy a previous PR. D365 routes the PR to the Cost Centre’s approvers by value: L1 up to USD 25,000, L2 USD 25,000 to 100,000, L3 over USD 100,000. Check the D365 Cost Centers, Financial Approvers and approval hierarchy ', 'a:[Link to be added: item Q3403-02]', '.']),
      ] },
      { text: ['v:Repeat', ' steps 1 to 7 for each other item or service on the supporting document.'] },
      { text: ['Optional. Where the quote, contract or SOW number must appear on the PO, ', 'v:enter', ' it in ', 'b:Attention information', ' on each line, as ', 'b:Q3401 Add a Document Reference to a Purchase Order', ' shows ', 'a:[Link to be added: item Q3403-03]', '.'] },
    ]),
    heading('03', 'Attach, save and submit'),
    stepTable(w2, [
      { text: ['v:Attach', ' the quote, contract or invoice with ', 'b:Attachments', '.'] },
      { text: ['v:Click', ' ', 'b:Save', '.'] },
      { text: ['v:Check', ' that the line total, currency and vendor match the supporting document.'], extra: (w) => [
        ...box(w, ['k:Note', '  Once submitted, the PR cannot be edited unless it is recalled (', 'b:Workflow', ' › ', 'b:Recall', ') or returned by an approver.']),
      ] },
      { text: ['v:Click', ' ', 'b:Workflow', ' › ', 'b:Submit', '.'] },
      { text: ['v:Click', ' ', 'b:Submit', ', with a comment if required. The ', 'b:Status', ' changes from ', 'b:Draft', ' to ', 'b:In review', '.'] },
    ]),
    heading('04', 'If something is wrong'),
    fieldTable(w2, ['If…', 'Then…'], [
      ['Vendor not in Vendor account', ['The supplier is not set up in D365. Do not use another vendor: request supplier onboarding before you continue.']],
      ['GST group looks wrong', ['Check the ', 'b:Procurement category', ' first: it sets the ', 'b:Item GST group', '.']],
      ['PR rejected or returned', ['An approver rejected or returned it: correct what the workflow comments say, and submit it again.']],
      ['Wrong coding or approver', ['Wrong Business Unit or Cost Centre, or the PR went to the wrong approver: recall it (', 'b:Workflow', ' › ', 'b:Recall', '), correct the financial dimensions, and submit it again.']],
    ]),
    heading('05', 'Final check'),
    fieldTable(w2, ['Check', 'Confirm'], [
      ['Name', ['Includes the supplier and the document reference.']],
      ['Justification', ['Reason and Details completed, including the requester.']],
      ['Category', ['The correct procurement category on every line.']],
      ['Amounts', ['Quantity, unit price and net amount match the supporting document.']],
      ['Vendor', ['The correct vendor, and the currency confirmed.']],
      ['Dimensions', ['Complete on every line; Business Unit and Cost Centre confirmed with the requester.']],
      ['Attached', ['The supporting document is attached and the PR saved.']],
      ['Submitted', ['The status shows ', 'b:In review', '. A PR left in ', 'b:Draft', ' goes no further.']],
    ]),
    new Paragraph({ style: 'QRGSpacer' }),
    ...box(w2, ['k:Need help?', '  Not sure which Business Unit or Cost Centre to use? Contact ', p2p('QRGLink'), ' before you submit. Something missing in D365? ', ticket('QRGLink'), '.']),
  ],
};

(async () => {
  fs.writeFileSync(path.join(DIR, FILE), await Packer.toBuffer(Q.qrgDocument(false, spec)));
  console.log('wrote', FILE);
})();
