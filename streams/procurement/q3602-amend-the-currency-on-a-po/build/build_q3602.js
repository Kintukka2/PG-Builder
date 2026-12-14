// Builds Q3602 Amend the Currency on a PO from the QRG master template's components (D-128).
//
//   node streams/procurement/q3602-amend-the-currency-on-a-po/build/build_q3602.js
//   python3 templates/QRG/build/fix.py "<the CLAUDE- file>"
//
// The content comes from sources/Amending the Currency on a PO SOP.docx (V0.1, approved by the Procurement BPO,
// in use in Procurement). The navigation path, the Purchase order tab and the Workflow › Submit comment come from the
// published 340 v2.4 5.1, as carried into 360 v0.1 1.1 and 1.2, and match the approved RLPO SOP. No screenshots.
const fs = require('fs');
const path = require('path');
const Q = require('../../../../templates/QRG/build/build.js');
const { P, box, descriptionBox, heading, fieldTable, stepTable, link, FORM, Paragraph, TextRun, ExternalHyperlink, Packer } = Q;

const DIR = path.join(__dirname, '..');
const FILE = 'CLAUDE-Q3602-Amend the Currency on a PO QRG v0.1.docx';
const PG360 = 'https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/360-Purchase%20Order%20Amendments%20and%20Maintenance%20PG.pdf';
const ticket = (style) => new ExternalHyperlink({ link: FORM, children: [new TextRun({ text: 'Raise a D365 support ticket', style })] });

const spec = {
  docTitle: 'Q3602 Amend the Currency on a PO',
  docDescription: 'Quick Reference Guide Q3602, v0.1',
  code: 'Q3602', version: 'V0.1', bandTitle: 'Amend the Currency on a PO',
  sidebar: {
    who: ['Shared Services team members who maintain purchase orders in D365.'],
    when: ['An existing PO was raised in the wrong currency, for example the supplier invoices in USD but the PO was created in AUD.'],
    where: ['Procurement and sourcing › Purchase orders › All purchase orders; then Header › Setup › Currency'],
    help: () => [
      new TextRun('Something missing in D365, or the change is blocked? '),
      link('Raise a D365 support ticket', FORM, 'QRGSidebarLink'), new TextRun('.'),
    ],
    watch: ['When you click OK on the recalculation message, D365 converts every existing price at the exchange rate. Re-enter the Unit price and any charges on every line from the supplier document, not just the line you were focused on.'],
    links: () => [[link('360 Purchase Order Amendments and Maintenance', PG360, 'QRGSidebarLink')]],
  },
  page1: (w1) => [
    P('QRGTopLine', ['Quick Reference Guide · Q3602 · Procurement']),
    P('QRGTitle', ['Amend the Currency on a PO']),
    descriptionBox(w1, ['Correct the ', 'b:currency', ' on an existing purchase order (PO) raised in the wrong currency. You ', 'b:request a change',
      ', change the currency on the PO header, ', 'b:re-enter the prices', ' that D365 converts at the exchange rate, and ', 'b:resubmit',
      ' the PO for approval. Have the supplier quote or invoice that shows the correct currency and prices to hand.']),
    heading('01', 'Open the PO and request a change'),
    stepTable(w1, [
      { text: ['v:Check', ' the ', 'b:Entity', '.'] },
      { text: ['v:Click', ' ', 'b:Modules', ' › ', 'b:Procurement and sourcing', ' › ', 'b:Purchase orders', ' › ', 'b:All purchase orders', ', and ', 'v:open', ' the PO you need to amend.'] },
      { text: ['v:Confirm', ' that no invoice has been posted against the PO.'], extra: (w) => [
        ...box(w, ['k:Note', '  If an invoice has been posted, it may need to be reversed first.']),
      ] },
      { text: ['On the ', 'b:Purchase order', ' tab of the action pane, ', 'v:click', ' ', 'b:Request change', '. The PO status changes to ', 'b:Draft', '.'] },
      { text: ['v:Click', ' ', 'b:Edit', '.'] },
    ]),
    heading('02', 'Change the currency'),
    stepTable(w1, [
      { text: ['v:Open', ' the PO header (', 'b:Header', ' view).'] },
      { text: ['v:Open', ' the ', 'b:Setup', ' FastTab.'] },
      { text: ['In ', 'b:Currency', ', ', 'v:select', ' the correct currency.'] },
      { text: ['On the message that prices will be recalculated, ', 'v:click', ' ', 'b:OK', '.'], extra: (w) => [
        ...box(w, ['k:Watch out', '  D365 now converts the existing prices into the new currency at the exchange rate. The line prices no longer match the supplier’s figures until you correct them in section 03.']),
      ] },
    ]),
  ],
  page2: (w2) => [
    heading('03', 'Correct the prices'),
    stepTable(w2, [
      { text: ['v:Return', ' to the PO lines.'] },
      { text: ['On each line, ', 'v:enter', ' the ', 'b:Unit price', ' exactly as shown on the supplier quote or invoice, in the new currency.'], extra: (w) => [
        ...box(w, ['k:Note', '  Correct every line, not just the line you were focused on: the conversion applies to all of them.']),
      ] },
      { text: ['v:Correct', ' any charges the same way.'] },
      { text: ['v:Check', ' that each line total and the PO total match the supplier document.'] },
      { text: ['v:Click', ' ', 'b:Save', '.'] },
    ]),
    heading('04', 'Resubmit the PO for approval'),
    stepTable(w2, [
      { text: ['v:Click', ' ', 'b:Workflow', ' › ', 'b:Submit', '.'] },
      { text: ['v:Enter', ' a ', 'b:Comment', ' that explains the change.'] },
      { text: ['v:Click', ' ', 'b:Submit', '.'], extra: (w) => [
        ...box(w, ['k:Note', '  The new currency and prices take effect only once the PO change is approved through workflow.']),
      ] },
    ]),
    heading('05', 'Final check'),
    fieldTable(w2, ['Check', 'Confirm'], [
      ['Currency', ['The PO header shows the correct ', 'b:Currency', '.']],
      ['Prices', ['Every line’s ', 'b:Unit price', ' and any charges match the supplier document.']],
      ['Totals', ['Each line total and the PO total match the supplier document.']],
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
