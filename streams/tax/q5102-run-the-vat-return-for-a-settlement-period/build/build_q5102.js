// Builds Q5102 Run the VAT Return for a Settlement Period from the QRG master template's components (D-128).
//
//   node streams/tax/q5102-run-the-vat-return-for-a-settlement-period/build/build_q5102.js
//   python3 templates/QRG/build/fix.py "<the CLAUDE- file>"
//   python3 templates/QRG/build/add_comments.py "<the CLAUDE- file>" streams/tax/q5102-run-the-vat-return-for-a-settlement-period/build/comments_q5102.json
//
// v0.1 is built with what is known while the card is Blocked (the report is a pilot: item Q5102-01). The content comes
// from part 2 of the walkthrough the Tax SME presented on 17 December 2026 and Copilot's notes on its recording, checked
// against the PG owner's screenshots (sources/). Labels are UAT's (Sales tax, VAT relief); SIT shows GST (Q5102-02).
// Screenshots are cropped to the panes; amounts, the company name and user initials are blurred or cut off.
const fs = require('fs');
const path = require('path');
const Q = require('../../../../templates/QRG/build/build.js');
const { P, box, descriptionBox, heading, fieldTable, stepTable, link, FORM, Paragraph, TextRun, ImageRun, ExternalHyperlink, Packer } = Q;

const DIR = path.join(__dirname, '..');
const FILE = 'CLAUDE-Q5102-Run the VAT Return for a Settlement Period QRG v0.1.docx';
const shot = (name) => fs.readFileSync(path.join(DIR, 'screenshots', name));

function figure(name, w, h, alt) {
  return new Paragraph({ spacing: { before: 120, after: 0 }, children: [new ImageRun({ type: 'png', data: shot(name), transformation: { width: w, height: h }, altText: { title: alt, description: alt, name } })] });
}
const ticket = (style) => new ExternalHyperlink({ link: FORM, children: [new TextRun({ text: 'Raise a D365 support ticket', style })] });
const gap = () => new Paragraph({ spacing: { after: 80 } });

const spec = {
  docTitle: 'Q5102 Run the VAT Return for a Settlement Period',
  docDescription: 'Quick Reference Guide Q5102, v0.1',
  code: 'Q5102', version: 'V0.1', bandTitle: 'Run the VAT Return for a Settlement Period',
  sidebar: {
    who: ['The Tax team, for the Finland legal entity, 234A.'],
    when: ['Each month, after the settlement period ends, to prepare the VAT return.'],
    where: ['Tax › Declarations › Sales tax › Report sales tax for settlement period'],
    help: () => [
      new TextRun('The run fails or a label is missing? '),
      link('Raise a D365 support ticket', FORM, 'QRGSidebarLink'), new TextRun(' with the BAU Support team.'),
    ],
    watch: ['The report is a pilot. Until the VAT logic is fixed, its sales figures use calculated VAT, not the actual VAT from Ntrax: do not use them for the return.'],
    links: () => [],
  },
  page1: (w1) => [
    P('QRGTopLine', ['Quick Reference Guide · Q5102 · Tax']),
    P('QRGTitle', ['Run the VAT Return for a Settlement Period']),
    descriptionBox(w1, ['Run the ', 'b:VAT return', ' for a monthly ', 'b:settlement period', ', with ', 'b:reverse charges', ' included, and open it in Excel. ',
      'The return lists the tax on sales and purchases by ', 'b:GST code', ' (301 to 320), for the Tax team to check and split purchases into goods and services before reporting to the tax authority. ',
      'a:[Pilot report, not yet in use: item Q5102-01]']),
    heading('01', 'Open the report'),
    stepTable(w1, [
      { text: ['v:Check', ' the ', 'b:Entity', ' (top-right): ', 'b:234A', ' for Finland.'] },
      { text: ['v:Click', ' ', 'b:Modules', ' › ', 'b:Tax', ' › ', 'b:Declarations', ' › ', 'b:Sales tax', ' › ', 'b:Report sales tax for settlement period', '. ',
        'a:[Labels to confirm: Sales tax in UAT, GST in SIT: item Q5102-02]'] },
    ]),
    heading('02', 'Choose the settlement period'),
    stepTable(w1, [
      { text: ['In ', 'b:Sales tax settlement incl. corrections', ', ', 'v:select', ' ', 'b:MONTHLY', ' in ', 'b:Settlement period', '.'] },
      { text: ['v:Enter', ' the first day of the month in ', 'b:From date', '.'], extra: (w) => [
        ...box(w, ['k:Example', '  November 2026: ', 'b:From date', ' ', 'b:11/1/2026', '.']),
        figure('fig1-settlement-period-dialog.png', 300, 108, 'Sales tax settlement incl. corrections: Settlement period MONTHLY, From date 11/1/2026'),
        gap(),
      ] },
      { text: ['v:Click', ' ', 'b:OK', '. The ', 'b:Electronic report parameters', ' pane opens.'] },
    ]),
  ],
  page2: (w2) => [
    heading('03', 'Run the report'),
    stepTable(w2, [
      { text: ['v:Set', ' ', 'b:Include reverse', ' to ', 'b:Yes', '.'], extra: (w) => [
        ...box(w, ['k:Note', '  Leave the other fields as they are: ', 'b:Bank account', ', ', 'b:Contact person', ' and ', 'b:Signatory person', ' blank, ', 'b:VAT relief - sales amount', ' and ', 'b:VAT relief - tax amount', ' at ', 'b:0.00', ', and ', 'b:Records to include', ' and ', 'b:Run in the background', ' unchanged.']),
        figure('fig2-electronic-report-parameters.png', 300, 200, 'Electronic report parameters with Include reverse set to Yes'),
        gap(),
      ] },
      { text: ['v:Click', ' ', 'b:OK', '. The browser downloads the return, for example ', 'b:VAT Declaration Excel (FI).xlsx', '.'], extra: (w) => [
        new Paragraph({ spacing: { after: 60 } }),
        fieldTable(w, ['If…', 'Then…'], [
          ['Nothing downloads', ['v:Click', ' the bell icon (top-right) to open the ', 'b:Action center', ', and ', 'v:click', ' ', 'b:Message details', '.']],
          ['It shows An error occurred during the ‘Format mapping’ run', ['The report did not run. ', ticket('QRGLink'), ' with the message details.']],
          ['The file downloads', ['Continue to section 04.']],
        ]),
        figure('fig3-message-details.png', 176, 153, 'Message details: An error occurred during the Format mapping run'),
        gap(),
      ] },
    ]),
    heading('04', 'Open and check the return'),
    stepTable(w2, [
      { text: ['In the browser’s downloads, ', 'v:open', ' the ', 'b:.xlsx', ' file.'], extra: (w) => [
        figure('fig4-downloads.png', 193, 54, 'The browser downloads panel with VAT Declaration Excel (FI).xlsx'),
        ...box(w, ['k:Note', '  Excel opens the file in ', 'b:Protected View', ' on the ', 'b:VAT return', ' sheet. You can read and check it without enabling editing.']),
      ] },
      { text: ['v:Check', ' the return.'], extra: (w) => [
        figure('fig5-vat-return.png', 324, 321, 'The VAT return in Excel: Tax period MONTHLY, Date from and Date to, then GST codes 301 to 320 with Description and Amount (Euro); amounts blurred'),
        gap(),
        fieldTable(w, ['Check', 'Confirm'], [
          ['Period', ['b:Tax period', ' is ', 'b:MONTHLY', ', and ', 'b:Date from', ' and ', 'b:Date to', ' are the month you report.']],
          ['Lines', ['GST codes ', 'b:301', ' to ', 'b:320', ' are listed, with an ', 'b:Amount (Euro)', ' for each. ', 'b:308', ' is the tax payable, or the negative tax that qualifies for a refund.']],
          ['Goods and services', ['The report cannot tell goods from services. Purchases, such as lines ', 'b:304', ' to ', 'b:306', ', are split into goods and services by hand before reporting. ', 'a:[How, and whether it belongs here: item Q5102-03]']],
        ]),
      ] },
    ]),
    new Paragraph({ style: 'QRGSpacer', spacing: { before: 200 } }),
    ...box(w2, ['k:Watch out', '  Pilot report: until the VAT logic is fixed, the sales lines use calculated VAT, not the actual VAT from Ntrax. Do not use the figures for the return.']),
    ...box(w2, ['k:Need help?', '  The run fails, or a label is not what this guide shows? ', ticket('QRGLink'), ' with the BAU Support team.']),
  ],
};

(async () => {
  fs.writeFileSync(path.join(DIR, FILE), await Packer.toBuffer(Q.qrgDocument(false, spec)));
  console.log('wrote', FILE);
})();
