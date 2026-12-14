// Builds Q2202 Improve Settlement Rules to Automate Receipts from the QRG master template's components (D-128).
//
//   node streams/o2c/q2202-improve-settlement-rules-to-automate-receipts/build/build_q2202.js
//   python3 templates/QRG/build/fix.py "<the CLAUDE- file>"
//
// Source (approved): 220 Customer Payments, topic 4 Maintain Settlement Configuration (4.1 to 4.5).
const fs = require('fs');
const path = require('path');
const Q = require('../../../../templates/QRG/build/build.js');
const { P, box, descriptionBox, heading, fieldTable, stepTable, link, FORM, Paragraph, TextRun, ExternalHyperlink, Packer } = Q;

const DIR = path.join(__dirname, '..');
const FILE = 'CLAUDE-Q2202-Improve Settlement Rules to Automate Receipts QRG v0.1.docx';
const PG220 = 'https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/220-Customer%20Payments%20PG.pdf';
const ticket = (style) => new ExternalHyperlink({ link: FORM, children: [new TextRun({ text: 'Raise a D365 support ticket', style })] });
const TAS = (...p) => ['b:Modules', ' › ', 'b:Treasury Automation Suite', ...p.flatMap((x) => [' › ', 'b:' + x])];

const spec = {
  docTitle: 'Q2202 Improve Settlement Rules to Automate Receipts',
  docDescription: 'Quick Reference Guide Q2202, v0.1',
  code: 'Q2202', version: 'V0.1', bandTitle: 'Improve Settlement Rules to Automate Receipts',
  sidebar: {
    who: ['Receipting Officer'],
    when: ['The customer or invoice is not recognized from the bank narrative, or payments are not matched or are applied wrongly, and the same pattern recurs.'],
    where: ['Treasury Automation Suite › Setup (rules); Treasury Automation Suite › Common › Customer eBanking details'],
    help: () => [new TextRun('Something missing in D365? '), link('Raise a D365 support ticket', FORM, 'QRGSidebarLink'), new TextRun('.')],
    watch: ['Change a parse or settlement rule only for a pattern that recurs across transactions, never for a one-off payment.'],
    links: () => [[link('220 Customer Payments', PG220, 'QRGSidebarLink')]],
  },
  page1: (w1) => [
    P('QRGTopLine', ['Quick Reference Guide · Q2202 · O2C']),
    P('QRGTitle', ['Improve Settlement Rules to Automate Receipts']),
    descriptionBox(w1, ['D365 matches most receipts automatically when it can read the bank narrative. When it cannot, find out why, then fix the cause so the next payment matches on its own: an ',
      'b:alternate customer name', ' for the customer, a ', 'b:parse rule', ' for the narrative, or a ', 'b:settlement rule', ' for how payments are applied.']),
    heading('01', 'Find out why the receipt did not match'),
    stepTable(w1, [
      { text: ['In ', 'b:Process customer settlements', ', ', 'v:copy', ' the full narrative from the ', 'b:Notes', ' field.'] },
      { text: ['v:Right-click', ' the D365 browser tab and ', 'v:select', ' ', 'b:Duplicate', '.'], extra: (w) => [
        ...box(w, ['k:Note', '  The second tab keeps ', 'b:Process customer settlements', ' open while you check the rules.']),
      ] },
      { text: ['v:Click', ' ', ...TAS('Setup', 'Remittance text analysis rules'), '.'] },
      { text: ['v:Select', ' ', 'b:Customer', ' as the analysis type, ', 'v:paste', ' the narrative into the ', 'b:Test', ' field and ', 'v:click', ' ', 'b:Analyze', '.'] },
      { text: ['v:Open', ' ', 'b:Message details', ' and ', 'v:review', ' ', 'b:Substring matching', ' for customer names, trading names or references that match a customer.'] },
      { text: ['v:Choose', ' the next step.'], extra: (w) => [
        fieldTable(w, ['If…', 'Then…'], [
          ['A customer name or reference is identified', ['Continue to 02 Find the customer by alternate name.']],
          ['No customer name or reference is identified', ['Continue to 03 Create or update an alternate name.']],
          ['No usable customer information', ['Settle it as a Red transaction (220, 2.1.3).']],
        ]),
        new Paragraph({ spacing: { after: 80 } }),
      ] },
    ]),
  ],
  page2: (w2) => [
    heading('02', 'Find the customer by alternate name'),
    stepTable(w2, [
      { text: ['v:Click', ' ', ...TAS('Common', 'Customer eBanking details'), '.'] },
      { text: ['v:Paste', ' the customer name in the ', 'b:Search', ' field, with the search option set to ', 'b:Invoice account', '.'] },
      { text: ['v:Note', ' the ', 'b:Customer account', ' of the matching record, then ', 'v:apply', ' it to the payment in ', 'b:Process customer settlements', '.'] },
    ]),
    heading('03', 'Create or update an alternate name'),
    stepTable(w2, [
      { text: ['In ', 'b:Customer eBanking details', ', ', 'v:paste', ' the narrative value in the ', 'b:Search', ' field, with the search option set to ', 'b:Alternate customer name', '.'], extra: (w) => [
        ...box(w, ['k:Note', '  An alternate name already exists? Return to ', 'b:Process customer settlements', ' and continue there.']),
      ] },
      { text: ['v:Click', ' ', 'b:+New', ' and ', 'v:enter', ' the fields.'], extra: (w) => [
        fieldTable(w, ['Field', 'What to do'], [
          ['Company / Legal entity', ['The relevant entity, for example 115A.']],
          ['Customer account', ['The correct customer account.']],
          ['Alternate customer name', ['The wording exactly as it appears in the narrative or the analysis.']],
          ['Direct debit options', ['Leave unticked unless direct debit is required.']],
        ]),
        new Paragraph({ spacing: { after: 80 } }),
      ] },
      { text: ['v:Click', ' ', 'b:Save', ', then ', 'v:return', ' to ', 'b:Process customer settlements', '.'] },
    ]),
    heading('04', 'Fix a recurring pattern'),
    fieldTable(w2, ['If the same issue recurs…', 'Then…'], [
      ['The customer or invoice is not recognized from the narrative', ['Change the parse rule: ', ...TAS('Setup', 'Parse rules'), '.']],
      ['Payments go On Account, or to the wrong invoice', ['Change the settlement rule: ', ...TAS('Setup', 'Settlement Rules'), '.']],
    ]),
    new Paragraph({ spacing: { after: 40 } }),
    stepTable(w2, [
      { text: ['v:Review', ' the existing rules for one that covers the narrative pattern or transaction type, and how it behaves.'] },
      { text: ['v:Update', ' that rule, or ', 'v:click', ' ', 'b:+New', ' and ', 'v:define', ' the pattern and how values are extracted (parse) or how invoices are selected and balances treated (settlement).'] },
      { text: ['v:Click', ' ', 'b:Save', '. Later payments with the same narrative can then match automatically.'] },
    ]),
  ],
};

(async () => {
  fs.writeFileSync(path.join(DIR, FILE), await Packer.toBuffer(Q.qrgDocument(false, spec)));
  console.log('wrote', FILE);
})();
