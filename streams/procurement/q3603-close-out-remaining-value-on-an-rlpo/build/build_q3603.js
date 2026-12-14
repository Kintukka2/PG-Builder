// Builds Q3603 Close Out Remaining Value on an RLPO from the QRG master template's components (D-128).
//
//   node streams/procurement/q3603-close-out-remaining-value-on-an-rlpo/build/build_q3603.js
//   python3 templates/QRG/build/fix.py "<the CLAUDE- file>"
//
// The content comes from sources/Closing out remaining value on an RLPO - SOP.docx (approved by the Procurement BPO).
// Screenshots are the SOP's, cropped to the controls the steps use; the saved view's name (a person's) is cut out.
const fs = require('fs');
const path = require('path');
const Q = require('../../../../templates/QRG/build/build.js');
const { P, box, descriptionBox, heading, fieldTable, stepTable, link, FORM, Paragraph, TextRun, ImageRun, ExternalHyperlink, Packer } = Q;

const DIR = path.join(__dirname, '..');
const FILE = 'CLAUDE-Q3603-Close Out Remaining Value on an RLPO QRG v0.1.docx';
const PG360 = 'https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/360-Purchase%20Order%20Amendments%20and%20Maintenance%20PG.pdf';
const PG361 = 'https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/361-RLPO%20(Reverse-Logic%20POs)%20PG.pdf';
const P2P = 'mailto:P2PSharedServices.Mailbox@wisetechglobal.com';
const shot = (name) => fs.readFileSync(path.join(DIR, 'screenshots', name));

function figure(name, w, h, alt) {
  return new Paragraph({ spacing: { before: 120, after: 0 }, children: [new ImageRun({ type: 'png', data: shot(name), transformation: { width: w, height: h }, altText: { title: alt, description: alt, name } })] });
}
const ticket = (style) => new ExternalHyperlink({ link: FORM, children: [new TextRun({ text: 'Raise a D365 support ticket', style })] });
const p2p = (style) => new ExternalHyperlink({ link: P2P, children: [new TextRun({ text: 'P2P Shared Services', style })] });

const spec = {
  docTitle: 'Q3603 Close Out Remaining Value on an RLPO',
  docDescription: 'Quick Reference Guide Q3603, v0.1',
  code: 'Q3603', version: 'V0.1', bandTitle: 'Close Out Remaining Value on an RLPO',
  sidebar: {
    who: ['Procurement Operations and P2P Shared Services, who maintain purchase orders, including reverse-logic POs (RLPOs).'],
    when: ['An RLPO has value left that will not be invoiced: a contract or lease ends early, a new PO replaces the RLPO, or the forecast was higher than the actual spend.'],
    where: ['Procurement and sourcing › Purchase orders › All purchase orders; then Update line › Deliver remainder'],
    help: () => [
      new TextRun('Update line unavailable, or the change blocked? Check the PO’s approval status and purchase order status, then contact '),
      link('P2P Shared Services', P2P, 'QRGSidebarLink'), new TextRun(' or '),
      link('Raise a D365 support ticket', FORM, 'QRGSidebarLink'), new TextRun('.'),
    ],
    watch: ['Close out only value that will not be invoiced: an invoice that arrives after a line is closed cannot match to the PO. Never use Finalise unless P2P Shared Services asks you to: it cannot be reversed.'],
    links: () => [[link('360 Purchase Order Amendments and Maintenance', PG360, 'QRGSidebarLink')], [link('361 RLPO (Reverse-Logic POs)', PG361, 'QRGSidebarLink')]],
  },
  page1: (w1) => [
    P('QRGTopLine', ['Quick Reference Guide · Q3603 · Procurement']),
    P('QRGTitle', ['Close Out Remaining Value on an RLPO']),
    descriptionBox(w1, ['Cancel the ', 'b:Deliver remainder', ' on the lines of a ', 'b:reverse-logic purchase order (RLPO)',
      ' that will not be invoiced, so the PO no longer shows open commitment that will not be spent. The lines keep their quantity and price, so the PO total does not change, but nothing more can be received or invoiced against them.']),
    heading('01', 'Open the RLPO and request a change'),
    stepTable(w1, [
      { text: ['v:Confirm', ' in writing with the requester or budget owner which lines will not be invoiced, and that no invoice for them is expected or waiting.'] },
      { text: ['v:Check', ' the ', 'b:Entity', ': the legal entity the RLPO was raised in. A PO is visible only in its own entity.'] },
      { text: ['v:Click', ' ', 'b:Modules', ' › ', 'b:Procurement and sourcing', ' › ', 'b:Purchase orders', ' › ', 'b:All purchase orders', '.'] },
      { text: ['v:Click', ' the arrow on the ', 'b:Purchase order', ' column heading.'] },
      { text: ['v:Enter', ' the PO number in the box under ', 'b:contains', ', and ', 'v:click', ' ', 'b:Apply', '.'], extra: (w) => [
        figure('fig1-po-filter.png', 200, 159, 'The Purchase order column filter set to contains a PO number, with the Apply button'),
      ] },
      { text: ['v:Check', ' the vendor name and the purchase order status (for example ', 'b:Open order', '), then ', 'v:click', ' the PO number to open it.'] },
      { text: ['On the ', 'b:Purchase order', ' tab of the action pane, ', 'v:click', ' ', 'b:Request change', '.'], extra: (w) => [
        ...box(w, ['k:Note', '  Lines cannot be changed while the PO is approved. ', 'v:Check', ' that the approval status shows ', 'b:Draft', ' before you go on.']),
      ] },
    ]),
  ],
  page2: (w2) => [
    heading('02', 'Cancel the remaining quantity'),
    stepTable(w2, [
      { text: ['On the ', 'b:Lines', ' tab, ', 'v:check', ' the ', 'b:Deliver remainder', ' column: the quantity still open on each line, which can still be received and invoiced.'], extra: (w) => [
        ...box(w, ['k:Example', '  PO 115A-PO-000388 in entity 115A, a monthly office rent RLPO: the December 2026 and January 2027 lines are closed out; the later months stay open.']),
      ] },
      { text: ['v:Select', ' a line to close out.'] },
      { text: ['On the ', 'b:Purchase order lines', ' toolbar, ', 'v:click', ' ', 'b:Update line', ' › ', 'b:Deliver remainder', '.'], extra: (w) => [
        figure('fig2-update-line-menu.png', 140, 173, 'The Update line menu with Deliver remainder and Finalise'),
        ...box(w, ['k:Watch out', '  Never use ', 'b:Finalise', ' to close out remaining value unless P2P Shared Services asks you to: it closes the line permanently and cannot be reversed.']),
      ] },
      { text: ['In the ', 'b:Update remaining quantity', ' pane, ', 'v:choose', ' what fits the case.'], extra: (w) => [
        figure('fig3-update-pane.png', 300, 68, 'The Update remaining quantity pane with the Deliver remainder purchase quantity'),
        figure('fig4-cancel-quantity.png', 160, 29, 'The OK, Cancel quantity and Cancel buttons'),
        new Paragraph({ spacing: { after: 80 } }),
        fieldTable(w, ['If…', 'Then…'], [
          ['The whole line closes', ['v:Click', ' ', 'b:Cancel quantity', '. The remaining quantity is set to zero and the pane closes.']],
          ['Part of the line closes', ['v:Enter', ' the quantity still needed in ', 'b:Deliver remainder', ', then ', 'v:click', ' ', 'b:OK', '.']],
          ['You opened the wrong line', ['v:Click', ' ', 'b:Cancel', '. Nothing changes.']],
        ]),
        new Paragraph({ spacing: { after: 80 } }),
      ] },
      { text: ['v:Repeat', ' steps 2 to 4 for each other line to close out.'] },
      { text: ['v:Check', ' the ', 'b:Deliver remainder', ' column: each closed line is empty, and the lines still needed keep their remaining quantity.'], extra: (w) => [
        figure('fig5-lines-after.png', 400, 86, 'Purchase order lines after the update: lines 1 and 2 have no Deliver remainder, line 3 still shows 1.00'),
        P('QRGCaption', ['Lines 1 and 2 closed out; line 3 still open.']),
        new Paragraph({ spacing: { after: 80 } }),
        fieldTable(w, ['If…', 'Then…'], [
          ['A line was cancelled by mistake', ['v:Select', ' the line, ', 'v:click', ' ', 'b:Update line', ' › ', 'b:Deliver remainder', ', ', 'v:enter', ' the quantity that should still be open, and ', 'v:click', ' ', 'b:OK', '.']],
        ]),
        new Paragraph({ spacing: { after: 80 } }),
        ...box(w, ['k:Note', '  Closing out does not delete lines or change the PO total. Never use ', 'b:Remove', ' on lines that have been received or invoiced.']),
      ] },
    ]),
    heading('03', 'Resubmit the PO to workflow'),
    stepTable(w2, [
      { text: ['On the purchase order action pane, ', 'v:click', ' ', 'b:Workflow', ' › ', 'b:Submit', '.'] },
      { text: ['v:Enter', ' a comment that says why the remaining value is closed out, for example that the lease has ended.'] },
      { text: ['v:Click', ' ', 'b:Submit', '. The approval status changes to ', 'b:In review', ' and the PO goes through the approval workflow again.'] },
      { text: ['v:Check', ' that the approval status returns to ', 'b:Approved', ' once the workflow is complete.'] },
    ]),
    heading('04', 'Final check'),
    fieldTable(w2, ['Check', 'Confirm'], [
      ['Confirmation', ['The requester or budget owner confirmed in writing that the value is not needed and no invoice is expected. Keep it as the reason for the close-out.']],
      ['Closed lines', ['b:Deliver remainder', ' is empty, or shows only the quantity still needed.']],
      ['Other lines', ['Keep their remaining quantity.']],
      ['PO', ['No line removed; quantity, price and PO total unchanged.']],
      ['Approval', ['The approval status is ', 'b:Approved', '.']],
    ]),
    new Paragraph({ style: 'QRGSpacer', spacing: { before: 200 } }),
    ...box(w2, ['k:Need help?', '  ', 'b:Update line', ' unavailable, or the change blocked? Check the PO’s approval status and purchase order status, then contact ', p2p('QRGLink'), ' or ', ticket('QRGLink'), '.']),
  ],
};

(async () => {
  fs.writeFileSync(path.join(DIR, FILE), await Packer.toBuffer(Q.qrgDocument(false, spec)));
  console.log('wrote', FILE);
})();
