// Builds Q2201 Clear Open Payment Journals and Unallocated Payments Before Collection Letters from the QRG
// master template's components (D-128).
//
//   node streams/o2c/q2201-clear-open-payment-journals-before-collection-letters/build/build_q2201.js
//   python3 templates/QRG/build/fix.py "<the CLAUDE- file>"
//   then add the review comment for each open item (docx skill comment.py), anchored to its ACTION note.
//
// Sources (approved): 230 Collections (1.1, 1.2, 4.1, Key concepts), 220 Customer Payments (2.2.2, 2.3, Key concepts),
// and the O2C SME's note on why it matters. See the register for each step's source.
const fs = require('fs');
const path = require('path');
const Q = require('../../../../templates/QRG/build/build.js');
const { P, box, descriptionBox, heading, fieldTable, stepTable, link, FORM, Paragraph, TextRun, ExternalHyperlink, Packer } = Q;

const DIR = path.join(__dirname, '..');
const FILE = 'CLAUDE-Q2201-Clear Open Payment Journals and Unallocated Payments Before Collection Letters QRG v0.1.docx';
const PG220 = 'https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/220-Customer%20Payments%20PG.pdf';
const PG230 = 'https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/230-Collections%20PG.pdf';
const ticket = (style) => new ExternalHyperlink({ link: FORM, children: [new TextRun({ text: 'Raise a D365 support ticket', style })] });
const guide = (text, url) => new ExternalHyperlink({ link: url, children: [new TextRun({ text, style: 'QRGLink' })] });

const spec = {
  docTitle: 'Q2201 Clear Open Payment Journals and Unallocated Payments Before Collection Letters',
  docDescription: 'Quick Reference Guide Q2201, v0.1',
  code: 'Q2201', version: 'V0.1', bandTitle: 'Clear Open Payment Journals and Unallocated Payments',
  sidebar: {
    who: ['Receipting Officers, who post and allocate customer payments; Collections Officers, who check balances before contact.'],
    when: ['Before collection letters go out: 3, 11 and 18 days after an invoice’s due date.'],
    where: ['Customer credit and collections workspace › Payment journals not posted; Open payment journals'],
    help: () => [
      new TextRun('Payment applied to the wrong invoice or account? The Receipting team corrects it (220 Customer Payments). Something missing in D365? '),
      link('Raise a D365 support ticket', FORM, 'QRGSidebarLink'), new TextRun('.'),
    ],
    watch: ['A payment that is not posted, or stays On Account, leaves the invoice open and overdue. The customer can then get a collection letter for an invoice they have paid.'],
    links: () => [[link('220 Customer Payments', PG220, 'QRGSidebarLink')], [link('230 Collections', PG230, 'QRGSidebarLink')]],
  },
  page1: (w1) => [
    P('QRGTopLine', ['Quick Reference Guide · Q2201 · O2C']),
    P('QRGTitle', ['Clear Open Payment Journals and Unallocated Payments Before Collection Letters']),
    descriptionBox(w1, ['Collection letters go to customers whose invoices are still open and overdue. Before they go out, make sure every customer payment is ',
      'b:posted', ' and ', 'b:allocated', ' to the invoices it pays: post or clear the ', 'b:Payment journals not posted', ', and settle the unallocated (',
      'b:On Account', ') payments in ', 'b:Open payment journals', '.']),
    heading('01', 'Open the workspace'),
    stepTable(w1, [
      { text: ['v:Check', ' the ', 'b:Entity', '.'] },
      { text: ['v:Click', ' ', 'b:Workspaces', ', then ', 'v:select', ' ', 'b:Customer credit and collections', '.'] },
    ]),
    heading('02', 'Post or clear unposted payment journals'),
    stepTable(w1, [
      { text: ['In the ', 'b:Summary', ' section, ', 'v:open', ' the ', 'b:Payment journals not posted', ' tile. It lists the customer payment journals that have not been posted.'] },
      { text: ['For each journal, ', 'v:decide', ' what it needs.'], extra: (w) => [
        fieldTable(w, ['If…', 'Then…'], [
          ['The payment is still needed', ['v:Settle', ' it so the ', 'b:Settlement balance', ' is 0.00, then ', 'v:click', ' ', 'b:Save', ', ', 'b:Validate', ' › ', 'b:Simulate posting', ' and ', 'b:Post', ' (220, 2.2.2).']],
          ['The journal is no longer needed', ['A Receipting Officer deletes it. ', 'a:[Steps to be confirmed: item Q2201-01]']],
        ]),
        new Paragraph({ spacing: { after: 80 } }),
      ] },
      { text: ['v:Check', ' that no journal you can post is left in the tile.'] },
    ]),
  ],
  page2: (w2) => [
    heading('03', 'Allocate On Account payments'),
    stepTable(w2, [
      { text: ['In the ', 'b:Collections', ' section of the workspace, ', 'v:open', ' ', 'b:Open payment journals', ' and ', 'v:note', ' each customer with an unallocated payment.'] },
      { text: ['v:Click', ' ', 'b:Modules', ' › ', 'b:Accounts receivable', ' › ', 'b:Customers', ' › ', 'b:All customers', ', and ', 'v:open', ' the customer account.'] },
      { text: ['On the Main Toolbar, ', 'v:select', ' ', 'b:Customer', ' › ', 'b:Transactions', ' › ', 'b:Transactions', '.'] },
      { text: ['In the ', 'b:Show', ' field, ', 'v:select', ' ', 'b:Open', '. Only open transactions can be settled.'] },
      { text: ['v:Select', ' the payment, then ', 'v:click', ' ', 'b:Settlement', ' › ', 'b:Settle transactions', '.'] },
      { text: ['In the ', 'b:Mark', ' column, ', 'v:select', ' each invoice or credit the payment pays.'], extra: (w) => [
        ...box(w, ['k:Note', '  For a partial settlement, reduce the ', 'b:Amount to settle', ' on the line.']),
      ] },
      { text: ['v:Check', ' that the ', 'b:Total settlement amount', ' is 0.00, then ', 'v:click', ' ', 'b:Post', '.'], extra: (w) => [
        ...box(w, ['k:Note', '  You cannot tell which invoices it pays? The payment stays On Account and the Collections team investigates; the Collections Officer may ask the customer for remittance details.']),
      ] },
    ]),
    heading('04', 'Final check'),
    fieldTable(w2, ['Check', 'Confirm'], [
      ['Journals', ['Every payment journal still needed is posted; none you can post is left in ', 'b:Payment journals not posted', '.']],
      ['On Account', ['Every payment you can match is settled against its invoices; the rest are with the Collections team.']],
      ['Before contact', ['A Collections Officer confirms the overdue balance is valid before contacting the customer (230, 4.1).']],
    ]),
    new Paragraph({ style: 'QRGSpacer', spacing: { before: 200 } }),
    ...box(w2, ['k:Need help?', '  Payment applied to the wrong invoice or account? Ask the Receipting team to correct it (', guide('220 Customer Payments', PG220), '). Something missing in D365? ', ticket('QRGLink'), '.']),
  ],
};

(async () => {
  fs.writeFileSync(path.join(DIR, FILE), await Packer.toBuffer(Q.qrgDocument(false, spec)));
  console.log('wrote', FILE);
})();
