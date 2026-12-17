// Builds Q5101 Run the EU Sales List from the QRG master template's components (D-128).
//
//   node streams/tax/q5101-run-the-eu-sales-list/build/build_q5101.js
//   python3 templates/QRG/build/fix.py "<the CLAUDE- file>"
//   python3 streams/tax/q5101-run-the-eu-sales-list/build/add_comments.py "<the CLAUDE- file>" streams/tax/q5101-run-the-eu-sales-list/build/comments_q5101.json
//
// The content comes from the walkthrough the Tax SME presented on 17 December 2026 (sources/: transcript and AI recap,
// and Copilot's notes on the recording, checked against the screenshots). Screenshots are cropped from the recording (fig2 to fig8);
// customer names, accounts, VAT numbers and amounts are blurred, and no person's name or photo is shown.
const fs = require('fs');
const path = require('path');
const Q = require('../../../../templates/QRG/build/build.js');
const { P, box, descriptionBox, heading, fieldTable, stepTable, link, FORM, Paragraph, TextRun, ImageRun, ExternalHyperlink, Packer } = Q;

const DIR = path.join(__dirname, '..');
const FILE = 'CLAUDE-Q5101-Run the EU Sales List QRG v0.1.docx';
const shot = (name) => fs.readFileSync(path.join(DIR, 'screenshots', name));

function figure(name, w, h, alt) {
  return new Paragraph({ spacing: { before: 120, after: 0 }, children: [new ImageRun({ type: 'png', data: shot(name), transformation: { width: w, height: h }, altText: { title: alt, description: alt, name } })] });
}
const ticket = (style) => new ExternalHyperlink({ link: FORM, children: [new TextRun({ text: 'Raise a D365 support ticket', style })] });
const gap = () => new Paragraph({ spacing: { after: 80 } });

const spec = {
  docTitle: 'Q5101 Run the EU Sales List',
  docDescription: 'Quick Reference Guide Q5101, v0.1',
  code: 'Q5101', version: 'V0.1', bandTitle: 'Run the EU Sales List',
  sidebar: {
    who: ['The Tax team, for a legal entity that reports an EU sales list. Live for the Finland legal entity, 234A.'],
    when: ['Each month, after the reporting period ends.'],
    where: ['Tax › Declarations › Foreign trade › EU sales list'],
    help: () => [
      new TextRun('A country code blank or a transaction missing? Check the two mappings in section 05. Something else wrong, or a mapping to correct? '),
      link('Raise a D365 support ticket', FORM, 'QRGSidebarLink'), new TextRun(' with the BAU Support team.'),
    ],
    watch: ['A transaction is picked up only if its country was mapped when the transaction was created. Adding the mapping later does not bring it into the list.'],
    links: () => [],
  },
  page1: (w1) => [
    P('QRGTopLine', ['Quick Reference Guide · Q5101 · Tax']),
    P('QRGTitle', ['Run the EU Sales List']),
    descriptionBox(w1, ['Produce the ', 'b:EU sales list', ' (the recapitulative statement; ', 'yhteenvetoilmoitus', ' in Finland) for a month: ',
      'b:transfer', ' the sales transactions into the EU sales list, then generate the ', 'b:Excel file', ' the Tax team uses. ',
      'It lists sales of goods and services to customers in other EU countries, by the customer’s country and VAT number. Which transactions appear, and the country code they show, depend on ',
      'b:two mappings', ' set up when the legal entity went live.']),
    heading('01', 'Open the EU sales list'),
    stepTable(w1, [
      { text: ['v:Check', ' the ', 'b:Entity', ' (top-right): the legal entity that reports the list, for example ', 'b:234A', ' for Finland.'] },
      { text: ['v:Click', ' ', 'b:Modules', ' › ', 'b:Tax', ' › ', 'b:Declarations', ' › ', 'b:Foreign trade', ' › ', 'b:EU sales list', '.'] },
    ]),
    heading('02', 'Transfer the transactions'),
    stepTable(w1, [
      { text: ['v:Click', ' ', 'b:Transfer', '. The ', 'b:Transfer transactions for EU sales list', ' pane opens.'] },
      { text: ['Under ', 'b:REPORTING TYPE (SALES)', ', ', 'v:set', ' ', 'b:Item', ' to ', 'b:Yes', ' (sales of goods).'] },
      { text: ['v:Set', ' ', 'b:Service', ' to ', 'b:Yes', ' (sales of services).'], extra: (w) => [
        ...box(w, ['k:Note', '  Leave ', 'b:Investment', ' and ', 'b:Not assigned', ' at ', 'b:No', ', and leave the ', 'b:Date', ' fields blank: all transactions of the selected types are transferred, and the reporting dates in section 03 choose the month.']),
      ] },
      { text: ['v:Click', ' ', 'b:Transfer', '. The lines appear on the ', 'b:EU sales list', ' page.'], extra: (w) => [
        figure('fig2-transfer-dialog.png', 216, 180, 'The Transfer transactions for EU sales list pane with Item and Service set to Yes'),
        gap(),
      ] },
    ]),
  ],
  page2: (w2) => [
    heading('03', 'Generate the EU sales list file'),
    stepTable(w2, [
      { text: ['v:Click', ' ', 'b:Reporting', '. The ', 'b:EU sales list reporting', ' pane opens.'] },
      { text: ['v:Enter', ' the parameters for the month.'], extra: (w) => [
        new Paragraph({ spacing: { after: 60 } }),
        fieldTable(w, ['Field', 'What to do'], [
          ['Reporting period', ['v:Select', ' ', 'b:Monthly', '.']],
          ['From date', ['v:Enter', ' the first day of the month, for example ', 'b:11/1/2026', ' for November.']],
          ['To date', ['Leave it: D365 fills in the last day of the month.']],
          ['Generate file', ['v:Set', ' to ', 'b:Yes', '.']],
          ['File name', ['v:Enter', ' a name that includes the month. ', 'a:[File naming convention to be confirmed by the Tax team: item Q5101-01]']],
          ['Generate report', ['v:Set', ' to ', 'b:Yes', '.']],
          ['Report file name', ['v:Enter', ' the same name as the file.']],
        ]),
        gap(),
        ...box(w, ['k:Example', '  November 2026: ', 'b:Monthly', ', From date ', 'b:11/1/2026', ' (To date 11/30/2026), File name and Report file name ', 'b:November-file', '.']),
        figure('fig3-reporting-dialog.png', 264, 160, 'The EU sales list reporting pane set for November 2026'),
        gap(),
      ] },
      { text: ['v:Leave', ' ', 'b:Records to include', ' and ', 'b:Run in the background', ' as they are.'], extra: (w) => [
        ...box(w, ['k:Note', '  For a large volume of transactions, set ', 'b:Batch processing', ' to ', 'b:Yes', ' under ', 'b:Run in the background', ' so the report runs as a batch job, with a ', 'b:Task description', ' you can find it by. Finland’s volume is low, so it runs straight away.']),
      ] },
      { text: ['v:Click', ' ', 'b:OK', '. D365 generates the list and the browser downloads two files: ', 'b:.txt', ' and ', 'b:.xlsx', '.'], extra: (w) => [
        new Paragraph({ spacing: { after: 60 } }),
        fieldTable(w, ['If…', 'Then…'], [
          ['D365 says The window could not be opened', ['v:Click', ' the pop-up blocked icon in the browser’s address bar, ', 'v:select', ' ', 'b:Always allow pop-ups and redirects', ' from the D365 address, and ', 'v:click', ' ', 'b:Done', '. ', 'v:Click', ' ', 'b:OK', ' on the message, then ', 'b:Reporting', ' › ', 'b:OK', ' again: the pane keeps your values.']],
          ['The files download', ['Continue to the next step.']],
        ]),
        figure('fig4-popup-prompt.png', 139, 98, 'The browser prompt Pop-ups blocked, with Always allow pop-ups and redirects selected'),
        gap(),
      ] },
      { text: ['In the browser’s downloads, ', 'v:click', ' ', 'b:Open file', ' under the ', 'b:.xlsx', ' file.'], extra: (w) => [
        figure('fig5-downloads.png', 155, 72, 'The browser downloads panel with November-file.txt and November-file.xlsx'),
        ...box(w, ['k:Note', '  Excel opens the file in ', 'b:Protected View', '. You can read and check it without enabling editing.']),
      ] },
    ]),
    heading('04', 'Check the EU sales list'),
    P('QRGBody', ['The Excel file is the EU sales list for the month. Column C, ', 'b:Country/region code', ', shows the VAT country code of each customer’s country.']),
    figure('fig6-excel-output.png', 480, 233, 'The EU sales list in Excel: From date, To date, and the lines with Direction, Country/region code, Amount type and Amount; customer details blurred'),
    gap(),
    fieldTable(w2, ['Check', 'Confirm'], [
      ['Period', ['The ', 'b:From date', ' and ', 'b:To date', ' are the month you report. Excel shows them as D/M/YYYY.']],
      ['Transactions', ['Every transaction you expect is listed. If one is missing, check its country’s classification (section 05, step 3 onwards).']],
      ['Country/region code', ['Every line has a code. If one is blank or wrong, check the country’s VAT code (section 05, steps 1 and 2).']],
      ['Warnings', ['A yellow D365 message such as ', 'b:Country/Region NOR is not established as an EU member state', ' means a line for a country outside the EU, with no code in column C. ', 'a:[What to do with that line to be confirmed: item Q5101-02]']],
    ]),
    new Paragraph({ style: 'QRGSpacer', spacing: { before: 120 } }),
    P('QRGBody', ['When the list is complete and correct, the Tax team uses the file as required.']),
    heading('05', 'Fix a blank code or a missing transaction'),
    P('QRGBody', ['Two mappings, under ', 'b:Tax', ' › ', 'b:Setup', ', drive the list. They were set up when the legal entity went live: the Tax team checks them and maintains them, or asks the BAU Support team for help.']),
    stepTable(w2, [
      { text: ['Code blank or wrong: ', 'v:click', ' ', 'b:Modules', ' › ', 'b:Tax', ' › ', 'b:Setup', ' › ', 'b:Sales tax', ' › ', 'b:Country/region parameters', '.'] },
      { text: ['v:Find', ' the customer’s ', 'b:Country/region', ' and ', 'v:check', ' its ', 'b:Sales tax', ' code: this is the code column C shows, for example ', 'b:AUT', ' › ', 'b:AT', ', ', 'b:DEU', ' › ', 'b:DE', '.'], extra: (w) => [
        figure('fig7-country-region-parameters.png', 140, 120, 'Country/region parameters: Country/region mapped to a Sales tax code, AUT to AT, DEU to DE'),
        gap(),
      ] },
      { text: ['Transaction missing: ', 'v:click', ' ', 'b:Modules', ' › ', 'b:Tax', ' › ', 'b:Setup', ' › ', 'b:Foreign trade', ' › ', 'b:Foreign trade parameters', '.'] },
      { text: ['v:Click', ' the ', 'b:Country/region properties', ' tab.'] },
      { text: ['v:Find', ' the customer’s ', 'b:Party country/region', ' and ', 'v:check', ' that its ', 'b:Country/region type', ' is ', 'b:EU', '. The legal entity’s own country is ', 'b:Domestic', ' (', 'b:FIN', ' for Finland), so domestic sales are left out.'], extra: (w) => [
        figure('fig8-country-region-properties.png', 300, 143, 'Foreign trade parameters, Country/region properties: AUT, BEL, DEU and others EU; FIN Domestic'),
        gap(),
      ] },
      { text: ['If a mapping is missing or wrong, ', 'v:correct', ' it, or ', 'v:ask', ' the BAU Support team: ', ticket('QRGLink'), '.'], extra: (w) => [
        ...box(w, ['k:Watch out', '  A corrected mapping applies only to transactions created after it. A transaction created before its country was mapped is not picked up by a later EU sales list.']),
      ] },
    ]),
    new Paragraph({ style: 'QRGSpacer', spacing: { before: 200 } }),
    ...box(w2, ['k:Need help?', '  Something missing in D365, or a mapping you cannot correct? ', ticket('QRGLink'), ' with the BAU Support team.']),
  ],
};

(async () => {
  fs.writeFileSync(path.join(DIR, FILE), await Packer.toBuffer(Q.qrgDocument(false, spec)));
  console.log('wrote', FILE);
})();
