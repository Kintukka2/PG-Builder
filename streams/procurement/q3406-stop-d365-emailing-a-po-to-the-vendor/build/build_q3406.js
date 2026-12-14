// Builds Q3406 Stop D365 Emailing a PO to the Vendor from the QRG master template's components (D-128).
//
//   node streams/procurement/q3406-stop-d365-emailing-a-po-to-the-vendor/build/build_q3406.js
//   python3 templates/QRG/build/fix.py "<the CLAUDE- file>"
//
// The content comes from sources/Suppressing automatic PO email to a vendor - SOP.docx (V0.1, 9 November 2026,
// approved by the Procurement BPO and in use in Procurement). The navigation path is Q3401's (the PG owner's screen
// evidence, 2026-12-14). The screenshot is the SOP's, cropped to Line details so no person's name shows.
const fs = require('fs');
const path = require('path');
const Q = require('../../../../templates/QRG/build/build.js');
const { P, box, descriptionBox, heading, fieldTable, stepTable, link, FORM, Paragraph, TextRun, ImageRun, ExternalHyperlink, Packer } = Q;

const DIR = path.join(__dirname, '..');
const FILE = 'CLAUDE-Q3406-Stop D365 Emailing a PO to the Vendor QRG v0.1.docx';
const PG340 = 'https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/340-Procurement%20(Purchase%20Requisitions)%20PG.pdf';
const PG361 = 'https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/361-RLPO%20(Reverse-Logic%20POs)%20PG.pdf';
const shot = (name) => fs.readFileSync(path.join(DIR, 'screenshots', name));

function figure(name, w, h, alt) {
  return new Paragraph({ spacing: { before: 120, after: 0 }, children: [new ImageRun({ type: 'png', data: shot(name), transformation: { width: w, height: h }, altText: { title: alt, description: alt, name } })] });
}
const ticket = (style) => new ExternalHyperlink({ link: FORM, children: [new TextRun({ text: 'Raise a D365 support ticket', style })] });

const spec = {
  docTitle: 'Q3406 Stop D365 Emailing a PO to the Vendor',
  docDescription: 'Quick Reference Guide Q3406, v0.1',
  code: 'Q3406', version: 'V0.1', bandTitle: 'Stop D365 Emailing a PO to the Vendor',
  sidebar: {
    who: ['Anyone who creates or amends purchase requisitions, and Procurement Operations reviewers.'],
    when: ['A PO is needed for internal processing but must not be emailed to the vendor automatically: a reverse-logic PO (RLPO) or another approved case.'],
    where: ['Procurement and sourcing › Purchase requisitions › Purchase requisitions prepared by me; then Line details › Inventory dimensions'],
    help: () => [
      new TextRun('PO already created or sent? Contact Procurement Operations before you change anything. Something missing in D365? '),
      link('Raise a D365 support ticket', FORM, 'QRGSidebarLink'), new TextRun('.'),
    ],
    watch: ['Every line needs Site = RLPO. The header or the first line is not enough: if any line keeps a different or blank Site, the PO email may still go to the vendor.'],
    links: () => [
      [link('340 Procurement (Purchase Requisitions)', PG340, 'QRGSidebarLink')],
      [link('361 RLPO (Reverse-Logic POs)', PG361, 'QRGSidebarLink')],
    ],
  },
  page1: (w1) => [
    P('QRGTopLine', ['Quick Reference Guide · Q3406 · Procurement']),
    P('QRGTitle', ['Stop D365 Emailing a PO to the Vendor']),
    descriptionBox(w1, ['Set ', 'b:Site', ' to ', 'b:RLPO', ' on every ', 'b:purchase requisition (PR) line',
      ' so that D365 does not email the ', 'b:purchase order (PO)', ' to the vendor automatically. Use it only where suppressing the email is intended and approved.']),
    heading('01', 'Set RLPO on every line'),
    stepTable(w1, [
      { text: ['v:Check', ' the ', 'b:Entity', '.'] },
      { text: ['v:Click', ' ', 'b:Modules', ' › ', 'b:Procurement and sourcing', ' › ', 'b:Purchase requisitions', ' › ', 'b:Purchase requisitions prepared by me', ', and ', 'v:open', ' the draft purchase requisition.'] },
      { text: ['v:Confirm', ' that the PO must not be emailed to the vendor automatically.'] },
      { text: ['In ', 'b:Purchase requisition lines', ', ', 'v:select', ' the first line.'] },
      { text: ['In ', 'b:Line details', ', ', 'v:click', ' the ', 'b:Inventory dimensions', ' tab.'] },
      { text: ['In ', 'b:Site', ', ', 'v:select', ' ', 'b:RLPO', '.'], extra: (w) => [
        figure('fig1-inventory-dimensions-site.png', 440, 169, 'Line details with the Inventory dimensions tab and the Site field set to RLPO, highlighted'),
        P('QRGCaption', ['b:Line details', ' › ', 'b:Inventory dimensions', ': ', 'b:Site', ' = ', 'b:RLPO', '.']),
      ] },
      { text: ['v:Repeat', ' steps 4 to 6 for each remaining line.'], extra: (w) => [
        ...box(w, ['k:Note', '  Selecting RLPO on one line does not set the others. A line added later, or copied from another PR, needs it too.']),
      ] },
    ]),
  ],
  page2: (w2) => [
    heading('02', 'Check, save and submit'),
    stepTable(w2, [
      { text: ['v:Check', ' every line: ', 'b:Site', ' shows ', 'b:RLPO', '. Check again after you add, copy or change a line.'] },
      { text: ['v:Click', ' ', 'b:Save', '.'] },
      { text: ['v:Submit', ' the PR and ', 'v:continue', ' through the normal approval process.'] },
    ]),
    heading('03', 'Final check'),
    fieldTable(w2, ['Check', 'Confirm'], [
      ['Requirement', ['Suppressing the automatic PO email is confirmed.']],
      ['First line', ['Site = ', 'b:RLPO', '.']],
      ['Every other line', ['Site = ', 'b:RLPO', '.']],
      ['Added or copied lines', ['Rechecked.']],
      ['Saved', ['The PR is saved after the final line-by-line check.']],
      ['Ready', ['The PR is ready for normal submission and approval.']],
    ]),
    new Paragraph({ style: 'QRGSpacer', spacing: { before: 200 } }),
    ...box(w2, ['k:Need help?', '  PO already created or sent? Contact ', 'b:Procurement Operations', ' before you change anything. Something missing in D365? ', ticket('QRGLink'), '.']),
  ],
};

(async () => {
  fs.writeFileSync(path.join(DIR, FILE), await Packer.toBuffer(Q.qrgDocument(false, spec)));
  console.log('wrote', FILE);
})();
