// Builds Q1001 Get D365 Help from AVA from the QRG master template's components (D-128).
//
//   node streams/general/q1001-get-d365-help-from-ava/build/build_q1001.js
//   python3 templates/QRG/build/fix.py "streams/general/q1001-get-d365-help-from-ava/CLAUDE-Q1001-Get D365 Help from AVA QRG v0.1.docx"
//
// The content comes from sources/QRC - Introduction to AVA Atlas Virtual Assistant.pdf (v2.0, 21 August 2026, written and
// approved by the PG Admin, the SME and approver for AVA content, D-135). The chat example (fig1) is a placeholder until a
// capture of AVA replaces it (PG Admin, item Q1001-02). The Teams link opens AVA in Teams (PG Admin, Q1001-01).
const fs = require('fs');
const path = require('path');
const Q = require('../../../../templates/QRG/build/build.js');
const { P, box, descriptionBox, heading, fieldTable, stepTable, link, FORM, Paragraph, TextRun, ImageRun, ExternalHyperlink, Packer } = Q;

const DIR = path.join(__dirname, '..');
const FILE = 'CLAUDE-Q1001-Get D365 Help from AVA QRG v0.1.docx';
const AVA = 'https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/0.%20CLICK%20HERE%20to%20install%20AVA%20(Atlas%20Virtual%20Assistant).url';
const TEAMS = 'https://teams.microsoft.com/l/app/10c91140-0196-466e-9b01-02f1e824d747?source=bot-header-share-entrypoint';
const shot = (name) => fs.readFileSync(path.join(DIR, 'screenshots', name));

function figure(name, w, h, alt) {
  return new Paragraph({ spacing: { before: 120, after: 0 }, children: [new ImageRun({ type: 'png', data: shot(name), transformation: { width: w, height: h }, altText: { title: alt, description: alt, name } })] });
}
const ticket = (style) => new ExternalHyperlink({ link: FORM, children: [new TextRun({ text: 'Raise a D365 support ticket', style })] });
const install = (style) => new ExternalHyperlink({ link: AVA, children: [new TextRun({ text: 'Install AVA', style })] });
const gap = () => new Paragraph({ spacing: { after: 80 } });

const spec = {
  docTitle: 'Q1001 Get D365 Help from AVA',
  docDescription: 'Quick Reference Guide Q1001, v0.1',
  code: 'Q1001', version: 'V0.1', bandTitle: 'Get D365 Help from AVA',
  sidebar: {
    who: ['Every D365 user.'],
    when: ['You need a procedure guide or its steps, Financial Dimensions, a procurement mapping, a D365 template, or the status of an existing ADO work item.'],
    where: ['Microsoft 365 Copilot or Microsoft Teams.'],
    help: () => [
      new TextRun('A new issue, or an error AVA cannot solve? '),
      link('Raise a D365 support ticket', FORM, 'QRGSidebarLink'), new TextRun(' with the BAU Support team.'),
    ],
    watch: ['AVA does not create or update ADO work items, and does not post, submit or approve anything in D365.'],
    links: () => [[link('Install AVA', AVA, 'QRGSidebarLink')]],
  },
  page1: (w1) => [
    P('QRGTopLine', ['Quick Reference Guide · Q1001 · General']),
    P('QRGTitle', ['Get D365 Help from AVA']),
    descriptionBox(w1, ['Ask ', 'b:AVA (Atlas Virtual Assistant)', ' a D365 Finance question and get an answer from ', 'b:approved guidance', ': the procedure guide, topic and page, and the documented steps. ',
      'AVA passes specialist questions to its ', 'b:specialist agents', ' (FIN, MAP, TAM and WIA), and sends ', 'b:new issues', ' to the support route. It never invents steps or answers outside approved sources.']),
    heading('01', 'Open AVA'),
    stepTable(w1, [
      { text: ['v:Click', ' ', install('QRGLink'), ' on the Training Hub, the first time only.'] },
      { text: ['v:Open', ' AVA in ', 'b:Microsoft 365 Copilot', ' or ', new ExternalHyperlink({ link: TEAMS, children: [new TextRun({ text: 'Microsoft Teams', style: 'QRGLink', bold: true })] }), '.'], extra: (w) => [
        ...box(w, ['k:Note', '  The ', 'b:Microsoft Teams', ' link opens AVA’s page in Teams: ', 'v:click', ' ', 'b:Open', ' to start a chat with AVA.']),
      ] },
    ]),
    heading('02', 'Ask your question'),
    stepTable(w1, [
      { text: ['v:Type', ' your question, or ', 'v:select', ' a suggested prompt: ', 'b:What is AVA?', ', ', 'b:Get Started', ', ', 'b:Find a guide', ', ', 'b:Financial Dimensions', ', ', 'b:Mapping', ', ', 'b:Templates', ' or ', 'b:Work items', '.'], extra: (w) => [
        ...box(w, ['k:Example', '  Provide me with a link to where the Procedure Guides are located.']),
      ] },
      { text: ['v:Answer', ' AVA’s question if it asks one: it asks one question when your request is unclear or spans two areas.'] },
      { text: ['v:Check', ' that the answer names the procedure guide, the topic and the page. If you asked for steps, they come as the guide’s Action and Description steps.'], extra: (w) => [
        figure('fig1-ava-chat-example.png', 250, 220, 'An example AVA conversation: a question on raising a purchase requisition, answered with a clarifying question and the guide it comes from'),
        P('QRGCaption', ['Example of an AVA conversation. Each answer names the approved guide it comes from.']),
      ] },
    ]),
  ],
  page2: (w2) => [
    heading('03', 'Who answers your question'),
    P('QRGBody', ['You ask AVA every question. AVA decides who answers it from what the question is about, and passes a specialist question straight to the agent that owns it.']),
    fieldTable(w2, ['If your question is about…', 'Then…'], [
      ['A guide or documented D365 steps', ['b:AVA', ' finds the approved guidance and gives you the exact references.']],
      ['Financial Dimensions or PR coding', ['b:FIN', ' takes you through the approved sequence: ', 'b:Buying Legal Entity', ', ', 'b:Business Unit', ', ', 'b:Cost Centre', ' and ', 'b:Cost Centre Code', ', then ', 'b:Activity', ' where required. Where a value cannot be safely identified, it sends you to Finance.']],
      ['Procurement category, main account, GL mapping or Item VAT Group', ['b:MAP', ' looks up the approved mapping and flags exclusions and caveats. Where judgement is needed, Finance, Procurement or Tax confirm it.']],
      ['An approved D365 template', ['b:TAM', ' finds the template in the Atlas Training Hub, gives you the link and flags restrictions such as DO NOT USE or deprecated.']],
      ['An existing ADO work item', ['b:WIA', ' reads and summarizes its comments, status, attachments or next action. It cannot change it. Example: Summarize Atlas D365 work item 12345.']],
    ]),
    heading('04', 'When AVA hands you on'),
    P('QRGBody', ['AVA gives safe first-line help where it can, then points you to the right place.']),
    fieldTable(w2, ['If…', 'Then…'], [
      ['A new issue or error, or one AVA’s first-line checks do not fix', [ticket('QRGLink'), ' with the BAU Support team.']],
      ['Broader D365 support guidance', ['Go to the ', 'b:Atlas D365 User Support Hub', '.']],
      ['Business judgement, policy, ownership or approval', ['Ask Finance, Procurement, Tax or the relevant Business Process Owner.']],
      ['Outside D365 and Finance support', ['Ask your People Leader.']],
    ]),
    new Paragraph({ style: 'QRGSpacer', spacing: { before: 200 } }),
    ...box(w2, ['k:Watch out', '  A new issue and an existing work item are separate: raise a D365 support ticket for a new issue, and ask AVA (WIA) about one already logged. AVA cannot log a ticket for you.']),
  ],
};

(async () => {
  fs.writeFileSync(path.join(DIR, FILE), await Packer.toBuffer(Q.qrgDocument(false, spec)));
  console.log('wrote', FILE);
})();
