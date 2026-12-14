// Builds Q3405 Recall a PR in Review for Another User from the QRG master template's components (D-128).
//
//   node streams/procurement/q3405-recall-a-pr-in-review-for-another-user/build/build_q3405.js
//   python3 templates/QRG/build/fix.py "<the CLAUDE- file>"
//   python3 streams/procurement/q3405-recall-a-pr-in-review-for-another-user/build/add_comments.py "<the CLAUDE- file>" streams/procurement/q3405-recall-a-pr-in-review-for-another-user/build/comments_q3405.json
//   then add the review comment for each open item (docx skill comment.py), anchored to its ACTION note.
//
// The content comes from sources/Recalling a PR in review for another user (Hypercare agent role) - SOP.docx
// (V0.1, 24 November 2026, approved by the Procurement BPO). Screenshots are the SOP's, cropped; every person's name
// is cut out or blanked (4.1). The SOP's access role is not named (4.2).
const fs = require('fs');
const path = require('path');
const Q = require('../../../../templates/QRG/build/build.js');
const { P, box, descriptionBox, heading, fieldTable, stepTable, link, FORM, Paragraph, TextRun, ImageRun, ExternalHyperlink, Packer } = Q;

const DIR = path.join(__dirname, '..');
const FILE = 'CLAUDE-Q3405-Recall a PR in Review for Another User QRG v0.1.docx';
const PG340 = 'https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/340-Procurement%20(Purchase%20Requisitions)%20PG.pdf';
const P2P = 'mailto:P2PSharedServices.Mailbox@wisetechglobal.com';
const shot = (name) => fs.readFileSync(path.join(DIR, 'screenshots', name));

function figure(name, w, h, alt) {
  return new Paragraph({ spacing: { before: 120, after: 0 }, children: [new ImageRun({ type: 'png', data: shot(name), transformation: { width: w, height: h }, altText: { title: alt, description: alt, name } })] });
}
const ticket = (style) => new ExternalHyperlink({ link: FORM, children: [new TextRun({ text: 'Raise a D365 support ticket', style })] });
const p2p = (style) => new ExternalHyperlink({ link: P2P, children: [new TextRun({ text: 'P2P Shared Services', style })] });

const spec = {
  docTitle: 'Q3405 Recall a PR in Review for Another User',
  docDescription: 'Quick Reference Guide Q3405, v0.1',
  code: 'Q3405', version: 'V0.1', bandTitle: 'Recall a PR in Review for Another User',
  sidebar: {
    who: ['P2P Shared Services and Procurement Operations.'],
    when: ['A PR another user created is In review and must come out of approval: wrong details, wrong approver, or its workflow stopped with an error. The preparer cannot recall it.'],
    where: ['Procurement and sourcing › Purchase requisitions › All purchase requisitions › Workflow › Workflow history'],
    help: () => [
      new TextRun('Recall not shown or unavailable? '),
      link('Raise a D365 support ticket', FORM, 'QRGSidebarLink'), new TextRun(' or contact '),
      link('P2P Shared Services', P2P, 'QRGSidebarLink'), new TextRun('.'),
    ],
    watch: ['Recall permanently stops the workflow and cannot be undone. The PR must be submitted again, which starts a new workflow from the first approval step. Recall only when the preparer or requester has asked for it or agreed to it.'],
    links: () => [[link('340 Procurement (Purchase Requisitions)', PG340, 'QRGSidebarLink')]],
  },
  page1: (w1) => [
    P('QRGTopLine', ['Quick Reference Guide · Q3405 · Procurement']),
    P('QRGTitle', ['Recall a PR in Review for Another User']),
    descriptionBox(w1, ['Pull a ', 'b:purchase requisition (PR)', ' that another user created out of approval, so it can be corrected and resubmitted. ',
      'b:Recall', ' cancels the PR\'s ', 'b:approval workflow', '; it does not delete the PR. A preparer recalls their own PR from ', 'b:Workflow', ' › ', 'b:Recall',
      ' on the PR: use this guide only when they cannot, or when the workflow has stopped with an error.']),
    heading('01', 'Open the workflow history and check it'),
    stepTable(w1, [
      { text: ['v:Check', ' the ', 'b:Entity', ': the legal entity the PR was raised in.'] },
      { text: ['v:Click', ' ', 'b:Modules', ' › ', 'b:Procurement and sourcing', ' › ', 'b:Purchase requisitions', ' › ', 'b:All purchase requisitions', '.'] },
      { text: ['v:Find', ' the PR by its number or name in the ', 'b:Filter', ' box.'] },
      { text: ['v:Check', ' that its ', 'b:Status', ' is ', 'b:In review', ' and its ', 'b:Preparer', ' is another user.'] },
      { text: ['v:Select', ' the PR number to open it.'] },
      { text: ['v:Click', ' ', 'b:Workflow', ' on the action pane.'] },
      { text: ['v:Click', ' ', 'b:Workflow history', '.'], extra: (w) => [
        figure('fig1-workflow-history.png', 300, 94, 'The Workflow menu on an open PR, with the Purchase requisition review panel and the Workflow history button'),
      ] },
      { text: ['v:Read', ' the workflow status summary and the ', 'b:Status', ' under ', 'b:General', '.'], extra: (w) => [
        ...box(w, ['k:Note', '  ', 'b:Stopped (error)', ' means the workflow failed, for example because no approver was found for an approval step. Recalling clears it, but fix the cause before the PR is resubmitted, or it fails again: correct the ', 'b:Business Unit', ' or ', 'b:Cost Centre', ' on the PR, or ask for the approval hierarchy to be updated.']),
      ] },
    ]),
  ],
  page2: (w2) => [
    heading('02', 'Recall the PR'),
    stepTable(w2, [
      { text: ['v:Click', ' ', 'b:Recall', ' on the action pane. ', 'a:[Live in Production to be confirmed: item Q3405-01]'], extra: (w) => [
        figure('fig2-recall-status.png', 360, 103, 'The Workflow history page with Recall on the action pane and the Status Stopped (error) under General'),
        ...box(w, ['k:Need help?', '  ', 'b:Recall', ' not shown or unavailable? ', ticket('QRGLink'), ' or contact ', p2p('QRGLink'), '.']),
      ] },
      { text: ['In ', 'b:Enter a comment', ', ', 'v:type', ' why the PR is recalled and who asked for it. The comment is optional, but recommended.'], extra: (w) => [
        ...box(w, ['k:Example', '  Recalled at the request of the preparer to correct the cost centre']),
        figure('fig3-cancel-workflow.png', 230, 81, 'The Cancel workflow pane: Do you want to permanently stop this workflow?, with the Enter a comment box'),
      ] },
      { text: ['v:Click', ' ', 'b:OK', '. ', 'b:Cancel', ' closes the pane without changing anything.'] },
    ]),
    heading('03', 'Confirm and tell the preparer'),
    stepTable(w2, [
      { text: ['Lower on the ', 'b:Workflow history', ' page, ', 'v:check', ' that ', 'b:Tracking details list', ' ends with a ', 'b:Cancellation', ' entry, ', 'b:Cancelled by', ' you; that the last activity in ', 'b:Tracking details', ' is ', 'b:Workflow cancelled', '; and that ', 'b:Work items', ' is empty.'], extra: (w) => [
        figure('fig4-workflow-cancelled.png', 400, 115, 'The Cancellation entry in Tracking details list, and Workflow cancelled in Tracking details'),
      ] },
      { text: ['v:Tell', ' the preparer and requester that the PR has been recalled and why. The preparer corrects it and submits it again, which starts a new approval workflow.'] },
      { text: ['v:Keep', ' the request for the recall, for example in the P2P Shared Services mailbox.'] },
    ]),
    heading('04', 'Final check'),
    fieldTable(w2, ['Check', 'Confirm'], [
      ['Agreed', ['The preparer or requester asked for the recall or agreed to it.']],
      ['Comment', ['Says why, and who asked for the recall.']],
      ['Cancellation', ['b:Tracking details', ' shows ', 'b:Workflow cancelled', ', and ', 'b:Work items', ' is empty.']],
      ['Cause fixed', ['For ', 'b:Stopped (error)', ': the cause is fixed before the PR is resubmitted.']],
      ['Preparer told', ['The preparer and requester know the PR was recalled, and why.']],
    ]),
  ],
};

(async () => {
  fs.writeFileSync(path.join(DIR, FILE), await Packer.toBuffer(Q.qrgDocument(false, spec)));
  console.log('wrote', FILE);
})();
