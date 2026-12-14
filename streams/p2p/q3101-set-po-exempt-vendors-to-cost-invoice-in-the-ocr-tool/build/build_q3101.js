// Builds Q3101 Set PO-Exempt Vendors to Cost Invoice in the OCR Tool from the QRG master template's components (D-128).
//
//   node streams/p2p/q3101-set-po-exempt-vendors-to-cost-invoice-in-the-ocr-tool/build/build_q3101.js
//   python3 templates/QRG/build/fix.py "<the CLAUDE- file>"
//   then: python3 streams/p2p/q3101-set-po-exempt-vendors-to-cost-invoice-in-the-ocr-tool/build/add_comments.py "<the CLAUDE- file>" "Q3101-01=<comment text>" "Q3101-02=<comment text>"
//   (the comment texts are in the register, items Q3101-01 and Q3101-02).
//
// The content comes from sources/Configuring PO exempted vendors to Cost invoice in the OCR tool - SOP.docx (approved by
// the Procurement BPO). Screenshots are the SOP's, cropped to the controls the steps use; the user's initials and photo
// are cut out.
const fs = require('fs');
const path = require('path');
const Q = require('../../../../templates/QRG/build/build.js');
const { P, box, descriptionBox, heading, fieldTable, stepTable, link, FORM, Paragraph, TextRun, ImageRun, ExternalHyperlink, Packer } = Q;

const DIR = path.join(__dirname, '..');
const FILE = 'CLAUDE-Q3101-Set PO-Exempt Vendors to Cost Invoice in the OCR Tool QRG v0.1.docx';
const PG310 = 'https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/310-Vendor%20Invoices%20PG.pdf';
const shot = (name) => fs.readFileSync(path.join(DIR, 'screenshots', name));

function figure(name, w, h, alt) {
  return new Paragraph({ spacing: { before: 120, after: 0 }, children: [new ImageRun({ type: 'png', data: shot(name), transformation: { width: w, height: h }, altText: { title: alt, description: alt, name } })] });
}
const ticket = (style) => new ExternalHyperlink({ link: FORM, children: [new TextRun({ text: 'Raise a D365 support ticket', style })] });

const spec = {
  docTitle: 'Q3101 Set PO-Exempt Vendors to Cost Invoice in the OCR Tool',
  docDescription: 'Quick Reference Guide Q3101, v0.1',
  code: 'Q3101', version: 'V0.1', bandTitle: 'Set PO-Exempt Vendors to Cost Invoice in the OCR Tool',
  sidebar: {
    who: ['Procurement Operations and P2P Shared Services, who maintain vendor configuration in the OCR tool.'],
    when: ['A vendor is added to or removed from the approved PO exemption list, or you are checking that exempted vendors are set up correctly.'],
    where: ['D365_PR-PA-PO_TransExempt workbook (Procurement SharePoint site); then Invoice capture configuration group assignments › Setup system › Vendors'],
    help: () => [
      new TextRun('Not sure whether a vendor is exempt? Check the current ApprovedExemptionList tab: Procurement Operations maintains it. Cannot open or edit the vendor record? '),
      link('Raise a D365 support ticket', FORM, 'QRGSidebarLink'), new TextRun('.'),
    ],
    watch: ['Only vendors on the current ApprovedExemptionList get Cost invoice. Every other vendor keeps a blank Configuration group, so its invoices still need a PO.'],
    links: () => [[link('310 Vendor Invoices', PG310, 'QRGSidebarLink')]],
  },
  page1: (w1) => [
    P('QRGTopLine', ['Quick Reference Guide · Q3101 · P2P']),
    P('QRGTitle', ['Set PO-Exempt Vendors to Cost Invoice in the OCR Tool']),
    descriptionBox(w1, ['Assign the ', 'b:Cost invoice', ' configuration group to each vendor on the approved ', 'b:PO exemption list',
      ' in the OCR tool (', 'b:Invoice capture configuration group assignments', '), so their invoices are captured as ', 'b:cost invoices', ' without a purchase order.']),
    heading('01', 'Get the vendor account from the exemption list'),
    stepTable(w1, [
      { text: ['v:Open', ' the ', 'b:D365_PR-PA-PO_TransExempt', ' workbook on the Procurement SharePoint site. ', 'a:[Link to the workbook to be added: item Q3101-01]'] },
      { text: ['v:Open', ' the latest ', 'b:ApprovedExemptionList', ' tab, for example ', 'b:ApprovedExemptionList_20261123', '.'] },
      { text: ['v:Find', ' the vendor and ', 'v:copy', ' its full vendor account from the ', 'b:Vendor #', ' column, including the legal entity prefix.'], extra: (w) => [
        figure('fig1-exemption-list.png', 440, 87, 'The exemption list with a vendor account selected in the Vendor # column, and the ApprovedExemptionList tabs'),
        P('QRGCaption', ['The ', 'b:Vendor #', ' column and the dated ', 'b:ApprovedExemptionList', ' tabs.']),
        ...box(w, ['k:Example', '  100A-VEN000000513, in legal entity 100A.']),
        ...box(w, ['k:Note', '  Vendor accounts are set up per legal entity (the prefix, for example 100A or 112A). A vendor exempt in more than one entity has an account for each: update every account the list shows.']),
      ] },
    ]),
  ],
  page2: (w2) => [
    heading('02', 'Set the vendor to Cost invoice'),
    stepTable(w2, [
      { text: ['v:Open', ' the ', 'b:Invoice capture configuration group assignments', ' app in Dynamics 365. ', 'a:[How to open the app to be confirmed: item Q3101-02]'] },
      { text: ['Under ', 'b:Setup system', ', ', 'v:click', ' ', 'b:Vendors', '. The ', 'b:Active Vendors', ' view lists each vendor with its ', 'b:Legal entity', ', ', 'b:Vendor account', ', ', 'b:Vendor name', ' and ', 'b:Configuration group', '.'] },
      { text: ['v:Click', ' the arrow on the ', 'b:Vendor account', ' column heading, and ', 'v:click', ' ', 'b:Filter by', '.'] },
      { text: ['v:Paste', ' the vendor account into the box, leaving the condition as ', 'b:Equals', ', and ', 'v:click', ' ', 'b:Apply', '.'], extra: (w) => [
        figure('fig2-filter-by.png', 190, 175, 'The Filter by pane set to Equals with a vendor account entered, and the Apply button'),
      ] },
      { text: ['v:Check', ' that the ', 'b:Legal entity', ' and ', 'b:Vendor name', ' on the one row left are correct, then ', 'v:click', ' the vendor account link.'], extra: (w) => [
        figure('fig3-filtered-vendor.png', 480, 70, 'Active Vendors filtered to one vendor, with the vendor account link'),
      ] },
      { text: ['On the ', 'b:General', ' tab, ', 'v:type', ' ', 'b:cost', ' in the ', 'b:Configuration group', ' field.'] },
      { text: ['v:Select', ' ', 'b:Cost invoice', ' from the ', 'b:Configuration Groups', ' list. The record shows ', 'b:Unsaved', '.'], extra: (w) => [
        figure('fig4-cost-invoice.png', 460, 197, 'The vendor record with cost typed in the Configuration group field and Cost invoice offered'),
      ] },
      { text: ['v:Check', ' the ', 'b:Vendor name', ' and ', 'b:Legal entity', ' on the record, so the group is not applied to the wrong vendor.'] },
      { text: ['v:Click', ' ', 'b:Save', ' on the command bar. The record shows ', 'b:Saved', ' and the ', 'b:Configuration group', ' shows ', 'b:Cost invoice', '.'] },
    ]),
    heading('03', 'Confirm and clear the filter'),
    stepTable(w2, [
      { text: ['v:Click', ' the back arrow to return to ', 'b:Active Vendors', '.'] },
      { text: ['v:Check', ' that the ', 'b:Configuration group', ' column shows ', 'b:Cost invoice', ' for the vendor.'], extra: (w) => [
        figure('fig5-active-vendors.png', 560, 59, 'Active Vendors showing the vendor with Configuration group Cost invoice'),
      ] },
      { text: ['v:Clear', ' the ', 'b:Vendor account', ' filter before you set up the next vendor.'] },
    ]),
    heading('04', 'Remove a vendor that leaves the exemption list'),
    stepTable(w2, [
      { text: ['v:Open', ' the vendor record, as in section 02, steps 1 to 5.'] },
      { text: ['v:Click', ' the ', 'b:X', ' next to ', 'b:Cost invoice', ' to clear the ', 'b:Configuration group', '.'] },
      { text: ['v:Click', ' ', 'b:Save', '.'] },
    ]),
    heading('05', 'Final check'),
    fieldTable(w2, ['Check', 'Confirm'], [
      ['On the list', ['Every vendor set to ', 'b:Cost invoice', ' is on the current ', 'b:ApprovedExemptionList', ' tab; a vendor removed from it has a blank ', 'b:Configuration group', '.']],
      ['Every entity', ['Each vendor account the list shows for the vendor is updated.']],
      ['Right vendor', ['b:Vendor name', ' and ', 'b:Legal entity', ' are correct.']],
      ['Saved', ['The record shows ', 'b:Saved', ', and ', 'b:Active Vendors', ' shows ', 'b:Cost invoice', ' in the ', 'b:Configuration group', ' column.']],
      ['Filter', ['Cleared before the next vendor.']],
    ]),
    new Paragraph({ style: 'QRGSpacer', spacing: { before: 200 } }),
    ...box(w2, ['k:Need help?', '  Not sure whether a vendor is exempt? Check the current ', 'b:ApprovedExemptionList', ' tab: ', 'b:Procurement Operations', ' maintains it. Cannot open or edit the vendor record? ', ticket('QRGLink'), '.']),
  ],
};

(async () => {
  fs.writeFileSync(path.join(DIR, FILE), await Packer.toBuffer(Q.qrgDocument(false, spec)));
  console.log('wrote', FILE);
})();
