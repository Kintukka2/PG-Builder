// Builds Q3401 Add a Document Reference to a Purchase Order from the QRG master template's components (D-128).
//
//   node streams/procurement/q3401-add-a-document-reference-to-a-purchase-order/build/build_q3401.js
//   python3 templates/QRG/build/fix.py "<the CLAUDE- file>"
//
// The content comes from sources/Adding_additional_information_to_a_PO_-_SOP.docx (approved by the Procurement BPO).
const fs = require('fs');
const path = require('path');
const Q = require('../../../../templates/QRG/build/build.js');
const { P, box, descriptionBox, heading, fieldTable, stepTable, link, FORM, PGLIB, Paragraph, TextRun, ImageRun, ExternalHyperlink, Packer } = Q;

const DIR = path.join(__dirname, '..');
const FILE = 'CLAUDE-Q3401-Add a Document Reference to a Purchase Order QRG v0.1.docx';
const PG340 = 'https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/340-Procurement%20(Purchase%20Requisitions)%20PG.pdf';
const shot = (name) => fs.readFileSync(path.join(DIR, 'screenshots', name));

// A screenshot at a width in px, keeping the image's proportions.
function figure(name, w, h, alt) {
  return new Paragraph({ spacing: { before: 120, after: 0 }, children: [new ImageRun({ type: 'png', data: shot(name), transformation: { width: w, height: h }, altText: { title: alt, description: alt, name } })] });
}
const ticket = (style) => new ExternalHyperlink({ link: FORM, children: [new TextRun({ text: 'Raise a D365 support ticket', style })] });

const spec = {
  docTitle: 'Q3401 Add a Document Reference to a Purchase Order',
  docDescription: 'Quick Reference Guide Q3401, v0.1',
  code: 'Q3401', version: 'V0.1', bandTitle: 'Add a Document Reference to a Purchase Order',
  sidebar: {
    who: ['Anyone who creates or changes requisition lines, and Procurement Operations reviewers.'],
    when: ['The supplier-facing PO must show a quote, contract, SOW or T&Cs reference.'],
    where: ['Procurement and sourcing › Purchase requisitions › Purchase requisitions prepared by me; then Line details › Address'],
    help: () => [
      new TextRun('PO already created and the reference is missing or wrong? Contact Procurement Operations: they decide whether to amend and reissue it. Something missing in D365? '),
      link('Raise a D365 support ticket', FORM, 'QRGSidebarLink'), new TextRun('.'),
    ],
    watch: ['Every line needs exactly the same reference: same wording, spacing, punctuation and capitalization. If one line differs, nothing copies to the PO header.'],
    links: () => [[link('340 Procurement (Purchase Requisitions)', PG340, 'QRGSidebarLink')]],
  },
  page1: (w1) => [
    P('QRGTopLine', ['Quick Reference Guide · Q3401 · Procurement']),
    P('QRGTitle', ['Add a Document Reference to a Purchase Order']),
    descriptionBox(w1, ['Record a ', 'b:quote', ', ', 'b:contract', ', ', 'b:statement of work (SOW)', ' or ', 'b:terms and conditions (T&Cs)',
      ' reference on each purchase requisition line. When every line holds the same value, D365 copies it to the purchase order (PO) header and prints it on the PO PDF the supplier receives.']),
    heading('01', 'Enter the reference on every line'),
    stepTable(w1, [
      { text: ['v:Check', ' the ', 'b:Entity', '.'] },
      { text: ['v:Click', ' ', 'b:Modules', ' › ', 'b:Procurement and sourcing', ' › ', 'b:Purchase requisitions', ' › ', 'b:Purchase requisitions prepared by me', ', and ', 'v:open', ' the purchase requisition.'] },
      { text: ['In ', 'b:Purchase requisition lines', ', ', 'v:select', ' the first line that needs the reference.'] },
      { text: ['In ', 'b:Line details', ', ', 'v:click', ' the ', 'b:Address', ' tab.'] },
      { text: ['v:Enter', ' the reference in ', 'b:Attention information', ', 250 characters at most.'], extra: (w) => [
        ...box(w, ['k:Example', '  Quote: Q-12345 | Contract: CON-6789 | SOW: SOW-2026-04']),
        ...box(w, ['k:Note', '  References or short notes only, never full clauses, T&Cs or instructions.']),
        figure('fig1-pr-line-address.png', 400, 136, 'Line details with the Address tab and the Attention information field highlighted'),
        P('QRGCaption', ['Line details: the ', 'b:Address', ' tab and the ', 'b:Attention information', ' field.']),
      ] },
      { text: ['v:Repeat', ' steps 3 to 5 for each remaining line, entering ', 'b:exactly the same value', '.'], extra: (w) => [
        ...box(w, ['k:Note', '  Lines that need different references cannot share one PO header value with this method.']),
      ] },
      { text: ['v:Check', ' every line: the reference is there, correct, 250 characters or fewer, and the same on each line.'] },
      { text: ['v:Submit', ' the requisition, or ', 'v:continue', ' processing it as usual.'] },
    ]),
  ],
  page2: (w2) => [
    heading('02', 'Where the reference ends up'),
    P('QRGBody', ['When every line holds the same value, the ', 'b:Attention information', ' copies to the PO header, then prints on the PO PDF.']),
    figure('fig2-po-header-address.png', 620, 115, 'PO header Address section with Attention information highlighted'),
    P('QRGCaption', ['PO header: ', 'b:Header', ' tab › ', 'b:Address', ' › ', 'b:Attention information', '.']),
    figure('fig3-po-pdf-attention.png', 360, 70, 'PO PDF with the attention text highlighted'),
    P('QRGCaption', ['PO PDF: the reference the supplier sees.']),
    heading('03', 'Final check'),
    fieldTable(w2, ['Check', 'Confirm'], [
      ['Reference', ['The correct quote, contract, SOW or T&Cs reference is entered.']],
      ['Length', ['250 characters or fewer.']],
      ['Every line', ['Every requisition line holds the reference.']],
      ['Identical', ['The value is identical on every line.']],
      ['PO header', ['Shows the ', 'b:Attention', ' reference you entered.']],
      ['PO PDF', ['Shows the ', 'b:Attention', ' reference you entered.']],
    ]),
    new Paragraph({ style: 'QRGSpacer', spacing: { before: 200 } }),
    ...box(w2, ['k:Need help?', '  PO already created and the reference is missing or wrong? Contact ', 'b:Procurement Operations', ': they decide whether to amend and reissue it. Something missing in D365? ', ticket('QRGLink'), '.']),
  ],
};

(async () => {
  fs.writeFileSync(path.join(DIR, FILE), await Packer.toBuffer(Q.qrgDocument(false, spec)));
  console.log('wrote', FILE);
})();
