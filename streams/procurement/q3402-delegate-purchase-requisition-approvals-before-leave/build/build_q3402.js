// Builds Q3402 Delegate Purchase Requisition Approvals Before Leave from the QRG master template's components (D-128).
//
//   node streams/procurement/q3402-delegate-purchase-requisition-approvals-before-leave/build/build_q3402.js
//   python3 templates/QRG/build/fix.py "<the CLAUDE- file>"
//
// The content comes from sources/Delegating_approvals_Christmas_break_2026_-_SOPDraft.docx (V0.1, 11 December 2026,
// written and authorised by the Procurement BPO). Screenshots are the SOP's, cropped; the user's initials are cut out.
const fs = require('fs');
const path = require('path');
const Q = require('../../../../templates/QRG/build/build.js');
const { P, box, descriptionBox, heading, fieldTable, stepTable, link, FORM, Paragraph, TextRun, ImageRun, ExternalHyperlink, Packer } = Q;

const DIR = path.join(__dirname, '..');
const FILE = 'CLAUDE-Q3402-Delegate Purchase Requisition Approvals Before Leave QRG v0.1.docx';
const PG340 = 'https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/340-Procurement%20(Purchase%20Requisitions)%20PG.pdf';
const P2P = 'mailto:P2PSharedServices.Mailbox@wisetechglobal.com';
const shot = (name) => fs.readFileSync(path.join(DIR, 'screenshots', name));

function figure(name, w, h, alt) {
  return new Paragraph({ spacing: { before: 120, after: 0 }, children: [new ImageRun({ type: 'png', data: shot(name), transformation: { width: w, height: h }, altText: { title: alt, description: alt, name } })] });
}
const ticket = (style) => new ExternalHyperlink({ link: FORM, children: [new TextRun({ text: 'Raise a D365 support ticket', style })] });
const p2p = (style) => new ExternalHyperlink({ link: P2P, children: [new TextRun({ text: 'P2P Shared Services', style })] });

const spec = {
  docTitle: 'Q3402 Delegate Purchase Requisition Approvals Before Leave',
  docDescription: 'Quick Reference Guide Q3402, v0.1',
  code: 'Q3402', version: 'V0.1', bandTitle: 'Delegate Purchase Requisition Approvals Before Leave',
  sidebar: {
    who: ['Purchase requisition approvers in Australia, New Zealand, the United Kingdom, South Africa and Finland who are taking leave.'],
    when: ['As soon as you know your leave dates: the Christmas and New Year break, or any planned leave. Future dates are fine.'],
    where: ['Settings › User options › Workflow › Delegation'],
    help: () => [
      new TextRun('Not sure who to delegate to, or your delegate or scope is unavailable? Contact '),
      link('P2P Shared Services', P2P, 'QRGSidebarLink'), new TextRun(' before you rely on the delegation. Something missing in D365? '),
      link('Raise a D365 support ticket', FORM, 'QRGSidebarLink'), new TextRun('.'),
    ],
    watch: ['An out-of-office reply does not redirect D365 approvals: only a delegation in D365 does. Delegate sideways or up only, never to a lower approval level.'],
    links: () => [[link('340 Procurement (Purchase Requisitions)', PG340, 'QRGSidebarLink')]],
  },
  page1: (w1) => [
    P('QRGTopLine', ['Quick Reference Guide · Q3402 · Procurement']),
    P('QRGTitle', ['Delegate Purchase Requisition Approvals Before Leave']),
    descriptionBox(w1, ['Set up a ', 'b:workflow delegation', ' in D365 so your ', 'b:purchase requisition approvals', ' go to a ', 'b:delegate',
      ' while you are away. Requisitions keep moving and suppliers are paid on time. The delegation applies only between the start and end dates you enter, so you can set it up now.']),
    heading('01', 'Open the delegation settings'),
    stepTable(w1, [
      { text: ['v:Agree', ' cover with your delegate: an active D365 user at your approval level or higher.'] },
      { text: ['v:Click', ' the ', 'b:Settings', ' gear icon, top right of D365.'], extra: (w) => [
        figure('fig1-settings.png', 230, 43, 'The Settings gear icon in the D365 top bar, highlighted'),
      ] },
      { text: ['v:Click', ' ', 'b:User options', '.'], extra: (w) => [
        figure('fig2-user-options.png', 230, 89, 'The Settings menu with User options highlighted'),
      ] },
      { text: ['v:Click', ' ', 'b:Workflow', ' in the left menu.'] },
      { text: ['In ', 'b:Delegation', ', ', 'v:click', ' ', 'b:Add', '.'], extra: (w) => [
        figure('fig3-workflow-add.png', 300, 215, 'User options with Workflow and the Delegation Add button highlighted'),
        P('QRGCaption', ['b:User options', ' › ', 'b:Workflow', ': ', 'b:Add', ' in the ', 'b:Delegation', ' section.']),
      ] },
    ]),
  ],
  page2: (w2) => [
    heading('02', 'Enter and save the delegation'),
    stepTable(w2, [
      { text: ['v:Enter', ' the delegation details on the new line.'], extra: (w) => [
        fieldTable(w, ['Field', 'What to do'], [
          ['Scope', ['Select ', 'b:All', ' (recommended) to cover every workflow type, or the scope you need.']],
          ['Name', ['Complete only when the scope you selected needs a workflow name.']],
          ['Delegate', ['Select the D365 user who approves for you: same approval level as you or higher.']],
          ['Start date/time', ['Your first day of leave. A future date is fine.']],
          ['End date/time', ['The day you return to work.']],
          ['Enabled', ['Select the checkbox.']],
          ['Comment', ['A short note on the purpose, for example ', 'b:Christmas break 2026', '.']],
        ]),
        figure('fig4-delegation-line.png', 540, 81, 'A new delegation line with Scope All and the required Delegate, Start date/time and End date/time fields'),
        P('QRGCaption', ['b:Delegate', ', ', 'b:Start date/time', ' and ', 'b:End date/time', ' are required.']),
      ] },
      { text: ['v:Click', ' ', 'b:Save', ' on the action bar.'] },
      { text: ['v:Check', ' the new line in the ', 'b:Delegation', ' list: scope, delegate, dates and ', 'b:Enabled', '.'] },
      { text: ['v:Tell', ' your delegate it is in place, and its start and end dates.'] },
    ]),
    heading('03', 'Change or remove the delegation'),
    stepTable(w2, [
      { text: ['v:Open', ' ', 'b:Settings', ' › ', 'b:User options', ' › ', 'b:Workflow', ' and ', 'v:select', ' the delegation.'] },
      { text: ['v:Update', ' the dates, or ', 'v:clear', ' ', 'b:Enabled', ', or ', 'v:click', ' ', 'b:Remove', '.'] },
      { text: ['v:Click', ' ', 'b:Save', '.'] },
      { text: ['v:Tell', ' your delegate about the change.'] },
    ]),
    heading('04', 'Final check'),
    fieldTable(w2, ['Check', 'Confirm'], [
      ['Delegate', ['The right person, at your approval level or higher.']],
      ['Scope', ['The workflow scope you need.']],
      ['Dates', ['Start: your first day of leave. End: the day you return to work.']],
      ['Saved', ['The delegation shows in the ', 'b:Delegation', ' list, with ', 'b:Enabled', ' selected.']],
      ['Delegate told', ['Your delegate knows the dates.']],
    ]),
    ...box(w2, ['k:Need help?', '  Not sure who to delegate to, or your delegate or scope is unavailable? Contact ', p2p('QRGLink'), ' before you rely on the delegation. Something missing in D365? ', ticket('QRGLink'), '.']),
  ],
};

(async () => {
  fs.writeFileSync(path.join(DIR, FILE), await Packer.toBuffer(Q.qrgDocument(false, spec)));
  console.log('wrote', FILE);
})();
