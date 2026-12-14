// Builds Q3601 Amend Invoice Matching on a PO from the QRG master template's components (D-128).
//
//   node streams/procurement/q3601-amend-invoice-matching-on-a-po/build/build_q3601.js
//   python3 templates/QRG/build/fix.py "<the CLAUDE- file>"
//   then add the review comment for each blocking item (docx skill comment.py), anchored to its ACTION note.
//
// The content comes from sources/Amending Invoice Matching on a PO SOP.docx (V0.1, approved by the Procurement BPO,
// in use in Procurement). The navigation path, the Purchase order tab and the Workflow › Submit comment come from the
// published 340 v2.4 5.1, as carried into 360 v0.1 1.1 to 1.3, and match the approved RLPO SOP. No screenshots.
const fs = require('fs');
const path = require('path');
const Q = require('../../../../templates/QRG/build/build.js');
const { P, box, descriptionBox, heading, fieldTable, stepTable, link, FORM, Paragraph, TextRun, ExternalHyperlink, Packer } = Q;

const DIR = path.join(__dirname, '..');
const FILE = 'CLAUDE-Q3601-Amend Invoice Matching on a PO QRG v0.1.docx';
const PG360 = 'https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/360-Purchase%20Order%20Amendments%20and%20Maintenance%20PG.pdf';
const ticket = (style) => new ExternalHyperlink({ link: FORM, children: [new TextRun({ text: 'Raise a D365 support ticket', style })] });

const spec = {
  docTitle: 'Q3601 Amend Invoice Matching on a PO',
  docDescription: 'Quick Reference Guide Q3601, v0.1',
  code: 'Q3601', version: 'V0.1', bandTitle: 'Amend Invoice Matching on a PO',
  sidebar: {
    who: ['Shared Services team members who maintain purchase orders in D365.'],
    when: ['The tax invoice matching setting on an existing PO line is incorrect and needs to be amended.'],
    where: ['Procurement and sourcing › Purchase orders › All purchase orders; then Line details › Setup'],
    help: () => [
      new TextRun('Something missing in D365, or the change is blocked? '),
      link('Raise a D365 support ticket', FORM, 'QRGSidebarLink'), new TextRun('.'),
    ],
    links: () => [[link('360 Purchase Order Amendments and Maintenance', PG360, 'QRGSidebarLink')]],
  },
  page1: (w1) => [
    P('QRGTopLine', ['Quick Reference Guide · Q3601 · Procurement']),
    P('QRGTitle', ['Amend Invoice Matching on a PO']),
    descriptionBox(w1, ['Correct the ', 'b:Tax invoice matching', ' setting on a line of an existing purchase order (PO). You ', 'b:request a change',
      ', which returns the PO to ', 'b:Draft', ', amend the setting on the line, and ', 'b:resubmit', ' the PO for approval. The new setting takes effect only once the PO change is approved through workflow.']),
    heading('01', 'Open the PO and request a change'),
    stepTable(w1, [
      { text: ['v:Check', ' the ', 'b:Entity', '.'] },
      { text: ['v:Click', ' ', 'b:Modules', ' › ', 'b:Procurement and sourcing', ' › ', 'b:Purchase orders', ' › ', 'b:All purchase orders', ', and ', 'v:open', ' the PO you need to amend.'], extra: (w) => [
        ...box(w, ['k:Note', '  Before requesting a change: ', 'a:[The SOP’s check is incomplete: item Q3601-02]']),
      ] },
      { text: ['On the ', 'b:Purchase order', ' tab of the action pane, ', 'v:click', ' ', 'b:Request change', '. The PO status changes to ', 'b:Draft', '.'] },
      { text: ['v:Click', ' ', 'b:Edit', '.'] },
    ]),
    heading('02', 'Amend the line'),
    stepTable(w1, [
      { text: ['v:Select', ' the line whose invoice matching you want to change.'] },
      { text: ['v:Expand', ' ', 'b:Line details', '.'] },
      { text: ['v:Click', ' the ', 'b:Setup', ' tab.'] },
      { text: ['In ', 'b:Tax invoice matching', ', ', 'v:select', ' the required value. ', 'a:[Values and when to use each: item Q3601-01]'] },
      { text: ['v:Click', ' ', 'b:Save', '.'] },
    ]),
  ],
  page2: (w2) => [
    heading('03', 'Resubmit the PO for approval'),
    stepTable(w2, [
      { text: ['v:Click', ' ', 'b:Workflow', ' › ', 'b:Submit', '.'] },
      { text: ['v:Enter', ' a ', 'b:Comment', ' that explains the change.'] },
      { text: ['v:Click', ' ', 'b:Submit', '.'], extra: (w) => [
        ...box(w, ['k:Note', '  The amended invoice matching takes effect only once the PO change is approved through workflow.']),
      ] },
    ]),
    heading('04', 'Final check'),
    fieldTable(w2, ['Check', 'Confirm'], [
      ['Line', ['The right PO line shows the required ', 'b:Tax invoice matching', ' value.']],
      ['Workflow', ['The PO is resubmitted, and the change is approved through workflow.']],
    ]),
    new Paragraph({ style: 'QRGSpacer', spacing: { before: 200 } }),
    ...box(w2, ['k:Need help?', '  Something missing in D365, or the change is blocked? ', ticket('QRGLink'), '.']),
  ],
};

(async () => {
  fs.writeFileSync(path.join(DIR, FILE), await Packer.toBuffer(Q.qrgDocument(false, spec)));
  console.log('wrote', FILE);
})();
