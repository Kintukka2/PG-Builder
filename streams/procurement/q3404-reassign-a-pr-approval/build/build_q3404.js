// Builds Q3404 Reassign a PR Approval from the QRG master template's components (D-128).
//
//   node streams/procurement/q3404-reassign-a-pr-approval/build/build_q3404.js
//   python3 templates/QRG/build/fix.py "<the CLAUDE- file>"
//   python3 streams/procurement/q3404-reassign-a-pr-approval/build/add_comments.py "<the CLAUDE- file>" streams/procurement/q3404-reassign-a-pr-approval/build/comments_q3404.json
//   then add the review comment for each open item (docx skill comment.py), anchored to its ACTION note.
//
// The content comes from sources/Reassigning PR approvals (Hypercare agent role) - SOP.docx (V0.1, 24 November 2026,
// approved by the Procurement BPO). Screenshots are the SOP's, cropped; every person's name is cut out or blanked (4.1).
// The SOP's access role is not named (4.2).
const fs = require('fs');
const path = require('path');
const Q = require('../../../../templates/QRG/build/build.js');
const { P, box, descriptionBox, heading, fieldTable, stepTable, link, FORM, Paragraph, TextRun, ImageRun, ExternalHyperlink, Packer } = Q;

const DIR = path.join(__dirname, '..');
const FILE = 'CLAUDE-Q3404-Reassign a PR Approval QRG v0.1.docx';
const PG340 = 'https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/340-Procurement%20(Purchase%20Requisitions)%20PG.pdf';
const P2P = 'mailto:P2PSharedServices.Mailbox@wisetechglobal.com';
const shot = (name) => fs.readFileSync(path.join(DIR, 'screenshots', name));

function figure(name, w, h, alt) {
  return new Paragraph({ spacing: { before: 120, after: 0 }, children: [new ImageRun({ type: 'png', data: shot(name), transformation: { width: w, height: h }, altText: { title: alt, description: alt, name } })] });
}
const ticket = (style) => new ExternalHyperlink({ link: FORM, children: [new TextRun({ text: 'Raise a D365 support ticket', style })] });
const p2p = (style) => new ExternalHyperlink({ link: P2P, children: [new TextRun({ text: 'P2P Shared Services', style })] });

const spec = {
  docTitle: 'Q3404 Reassign a PR Approval',
  docDescription: 'Quick Reference Guide Q3404, v0.1',
  code: 'Q3404', version: 'V0.1', bandTitle: 'Reassign a PR Approval',
  sidebar: {
    who: ['P2P Shared Services and Procurement Operations.'],
    when: ['A PR is In review and its approver is on leave, has left the business or is not the right person.'],
    where: ['Procurement and sourcing › Purchase requisitions › All purchase requisitions › Workflow › Workflow history'],
    help: () => [
      new TextRun('Reassign not shown or unavailable? '),
      link('Raise a D365 support ticket', FORM, 'QRGSidebarLink'), new TextRun(' or contact '),
      link('P2P Shared Services', P2P, 'QRGSidebarLink'), new TextRun('. Not sure who should approve? Confirm with the requester or cost center owner first.'),
    ],
    watch: ['PR routed to the wrong approver because its Business Unit or Cost Centre is wrong? Do not reassign: recall the PR, correct it and resubmit it. Never reassign to the PR\'s preparer or requester, or to yourself.'],
    links: () => [[link('340 Procurement (Purchase Requisitions)', PG340, 'QRGSidebarLink')]],
  },
  page1: (w1) => [
    P('QRGTopLine', ['Quick Reference Guide · Q3404 · Procurement']),
    P('QRGTitle', ['Reassign a PR Approval']),
    descriptionBox(w1, ['Move a pending ', 'b:purchase requisition (PR) approval', ' to another approver, so the PR is not held up when the approver is unavailable. ',
      'b:Reassign', ' moves only the ', 'b:work item', ' you select and does not change any approval limit.']),
    heading('01', 'Find the work item'),
    stepTable(w1, [
      { text: ['v:Check', ' the ', 'b:Entity', ': the legal entity the PR was raised in, for example ', 'b:100A', '. A PR is only visible in its own entity.'] },
      { text: ['v:Click', ' ', 'b:Modules', ' › ', 'b:Procurement and sourcing', ' › ', 'b:Purchase requisitions', ' › ', 'b:All purchase requisitions', '.'] },
      { text: ['v:Find', ' the PR by its number or name in the ', 'b:Filter', ' box. Only a PR with the ', 'b:Status', ' ', 'b:In review', ' has work items to reassign.'] },
      { text: ['v:Select', ' the PR number to open it.'] },
      { text: ['v:Click', ' ', 'b:Workflow', ' on the action pane.'] },
      { text: ['v:Click', ' ', 'b:Workflow history', '.'], extra: (w) => [
        figure('fig1-workflow-history.png', 300, 86, 'The Workflow menu on an open PR, with the Purchase requisition review panel and the Workflow history button'),
      ] },
      { text: ['v:Check', ' under ', 'b:General', ' that the ', 'b:Status', ' is ', 'b:Pending', ', and whether it is ', 'b:Escalated', '.'] },
      { text: ['In ', 'b:Work items', ', ', 'v:select', ' the row of the approver whose work item needs to move.'], extra: (w) => [
        ...box(w, ['k:Note', '  A PR can have several pending work items at once. Check each one and reassign only the approver that needs to change.']),
        figure('fig2-work-items-reassign.png', 360, 83, 'The Work items section with one pending work item selected and the Reassign button above the grid'),
        P('QRGCaption', ['b:Work items', ': the selected row and ', 'b:Reassign', ' above the grid.']),
      ] },
    ]),
  ],
  page2: (w2) => [
    heading('02', 'Reassign the work item'),
    stepTable(w2, [
      { text: ['v:Click', ' ', 'b:Reassign', '. The ', 'b:Reassign work item', ' pane opens. ', 'a:[Live in Production to be confirmed: item Q3404-01]'], extra: (w) => [
        ...box(w, ['k:Need help?', '  ', 'b:Reassign', ' not shown or unavailable? ', ticket('QRGLink'), ' or contact ', p2p('QRGLink'), '. Not sure who should approve? Confirm with the requester or cost center owner first.']),
      ] },
      { text: ['In ', 'b:User', ', ', 'v:select', ' the new approver: start typing their name or user ID, then pick them from the lookup.'], extra: (w) => [
        ...box(w, ['k:Note', '  The new approver must hold the approval level for the PR amount: ', 'b:L1', ' up to USD 25k, ', 'b:L2', ' USD 25k to 100k, ', 'b:L3', ' over USD 100k. Never the PR\'s preparer or requester, or yourself.']),
      ] },
      { text: ['v:Check', ' that ', 'b:Name', ' shows the person you expect.'] },
      { text: ['v:Enter', ' in ', 'b:Comment', ' why the work item is reassigned and who confirmed it.'], extra: (w) => [
        ...box(w, ['k:Example', '  Approver on leave until 1/12, reassigned to delegate as confirmed by requester']),
        figure('fig3-reassign-pane.png', 280, 110, 'The Reassign work item pane with the User, Name and Comment fields'),
      ] },
      { text: ['v:Click', ' ', 'b:Reassign', '. ', 'b:Cancel', ' closes the pane without changing anything.'], extra: (w) => [
        figure('fig4-reassign-button.png', 130, 43, 'The Reassign and Cancel buttons'),
      ] },
    ]),
    heading('03', 'Confirm and tell the new approver'),
    stepTable(w2, [
      { text: ['v:Refresh', ' the ', 'b:Workflow history', ' page. ', 'a:[Result not yet seen in a recording: item Q3404-02]'] },
      { text: ['v:Check', ' that ', 'b:Work items', ' shows the new approver against the work item, and ', 'b:Tracking details', ' shows the reassignment.'] },
      { text: ['v:Tell', ' the new approver the PR is waiting for them.'] },
      { text: ['v:Keep', ' the confirmation of the correct approver with the request, for example in the P2P Shared Services mailbox.'] },
    ]),
    heading('04', 'Final check'),
    fieldTable(w2, ['Check', 'Confirm'], [
      ['Work item', ['Only the approver who needed to change was reassigned.']],
      ['Approval level', ['The new approver holds the level for the PR amount.']],
      ['No self-approval', ['The new approver is not the preparer, the requester or you.']],
      ['Comment', ['Says why, and who confirmed the new approver.']],
      ['Result', ['b:Work items', ' and ', 'b:Tracking details', ' show the new approver.']],
      ['Approver told', ['The new approver knows the PR is waiting.']],
    ]),
  ],
};

(async () => {
  fs.writeFileSync(path.join(DIR, FILE), await Packer.toBuffer(Q.qrgDocument(false, spec)));
  console.log('wrote', FILE);
})();
