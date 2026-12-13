// Builds the QRG master templates, portrait and landscape, from one definition (D-128).
//
//   node templates/QRG/build/build.js templates/QRG
//   python3 templates/QRG/build/fix.py "templates/QRG/QRG_Word_Template-MASTER TEMPLATE.docx" "templates/QRG/QRG_Word_Template-MASTER TEMPLATE (Landscape).docx"
//
// build.js writes both files; fix.py then wraps the page 1 sidebar and the later-page band (built as header
// tables) in page-anchored navy shapes, and removes two attributes the Word schema rejects. Run both after any
// change, check the render, and record the change as a numbered release in templates/QRG/README.md.
const fs = require('fs');
const path = require('path');
const {
  Tab, Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType,
  BorderStyle, AlignmentType, HeightRule, ImageRun, ExternalHyperlink, Footer, Header,
  PageNumber, TableLayoutType, PageOrientation, SectionType, VerticalAlign,
} = require('docx');

const ASSETS = path.join(__dirname, 'assets');
const LOGO_W = fs.readFileSync(path.join(ASSETS, 'logo-white.png'));

// Brand colours (WiseTech Global design system)
const C = {
  navy: '1D1765', cobalt: '371EE1', midnight: '141E30', ink: '0E1726', body: '141E30',
  muted: '5D6B82', sub: '3A4A66', line: 'DDE1E8', paleBlue: 'D7E6FA', subtle: 'F7F8FB',
  tableHead: 'EEF0F4', violet: 'B7B3FF', sky: 'A7CFF8', peach: 'FFBF98', paleText: 'D7E6FA',
};
const SANS = 'DM Sans', MONO = 'DM Mono';
const FORM = 'https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=hTlJi7ThlUut5pisr9vbAW3nO37qt5xOuxzkvF2Oy7BUNzZWVEhZMzBDWjFPRlNQVEFGVVpSNjJRUiQlQCN0PWcu';
const PGLIB = 'https://wisetechglobal.sharepoint.com/sites/Atlas/Training/Forms/AllItems.aspx?id=%2Fsites%2FAtlas%2FTraining%2FD365%20Procedure%20Guides&p=true&share=cgpSx9ddx4CLQKoRNewksqUnEgUAKBxMnbnfSGe%2DvQG9KjsTbg&CID=93aca015%2D7165%2D4ae9%2D9646%2Ddeb072afca21';

const NONE = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
const NO_BORDERS = { top: NONE, bottom: NONE, left: NONE, right: NONE, insideHorizontal: NONE, insideVertical: NONE };
const hair = (color = C.line) => ({ style: BorderStyle.SINGLE, size: 4, color });

// ---------- styles ----------
const styles = {
  default: { document: { run: { font: SANS, size: 20, color: C.body }, paragraph: { spacing: { after: 0, line: 276 } } } },
  paragraphStyles: [
    { id: 'QRGBody', name: 'QRG Body', basedOn: 'Normal', quickFormat: true, run: { font: SANS, size: 20, color: C.body }, paragraph: { spacing: { after: 80, line: 290 } } },
    { id: 'QRGTopLine', name: 'QRG Top Line', basedOn: 'Normal', quickFormat: true, run: { font: MONO, size: 16, color: C.cobalt, allCaps: true, characterSpacing: 22 }, paragraph: { spacing: { after: 80 } } },
    { id: 'QRGTitle', name: 'QRG Title', basedOn: 'Normal', quickFormat: true, run: { font: SANS, size: 40, bold: true, color: C.navy }, paragraph: { spacing: { after: 200, line: 240 }, keepNext: true } },
    { id: 'QRGHeading1', name: 'QRG Heading 1', basedOn: 'Normal', next: 'QRGBody', quickFormat: true, run: { font: SANS, size: 24, bold: true, color: C.navy }, paragraph: { spacing: { before: 280, after: 80 }, keepNext: true, keepLines: true, outlineLevel: 0 } },
    { id: 'QRGStepNumber', name: 'QRG Step Number', basedOn: 'Normal', run: { font: MONO, size: 22, color: C.cobalt }, paragraph: { spacing: { before: 100, after: 100 } } },
    { id: 'QRGStepText', name: 'QRG Step Text', basedOn: 'Normal', quickFormat: true, run: { font: SANS, size: 20, color: C.body }, paragraph: { spacing: { before: 100, after: 100, line: 276 } } },
    { id: 'QRGBoxNote', name: 'QRG Box Note', basedOn: 'Normal', quickFormat: true, run: { font: SANS, size: 18, color: C.ink }, paragraph: { spacing: { before: 0, after: 0, line: 264 } } },
    { id: 'QRGBoxText', name: 'QRG Box Text', basedOn: 'Normal', run: { font: SANS, size: 20, color: C.body }, paragraph: { spacing: { after: 0, line: 290 } } },
    { id: 'QRGSpacer', name: 'QRG Spacer', basedOn: 'Normal', run: { size: 8 }, paragraph: { spacing: { before: 0, after: 0, line: 120, lineRule: 'exact' } } },
    { id: 'QRGCaption', name: 'QRG Caption', basedOn: 'Normal', quickFormat: true, run: { font: SANS, size: 16, color: C.muted }, paragraph: { spacing: { before: 60, after: 160 } } },
    { id: 'QRGTableHeader', name: 'QRG Table Header', basedOn: 'Normal', run: { font: MONO, size: 15, color: C.sub, allCaps: true, characterSpacing: 16 }, paragraph: { spacing: { before: 60, after: 60 } } },
    { id: 'QRGTableText', name: 'QRG Table Text', basedOn: 'Normal', run: { font: SANS, size: 18, color: C.body }, paragraph: { spacing: { before: 50, after: 50, line: 264 } } },
    { id: 'QRGSidebarLabel', name: 'QRG Sidebar Label', basedOn: 'Normal', run: { font: MONO, size: 15, color: C.violet, allCaps: true, characterSpacing: 20 }, paragraph: { spacing: { before: 260, after: 60 }, keepNext: true } },
    { id: 'QRGSidebarLabelHelp', name: 'QRG Sidebar Label Need Help', basedOn: 'QRGSidebarLabel', run: { color: C.sky } },
    { id: 'QRGSidebarLabelWatch', name: 'QRG Sidebar Label Watch Out', basedOn: 'QRGSidebarLabel', run: { color: C.peach } },
    { id: 'QRGSidebarText', name: 'QRG Sidebar Text', basedOn: 'Normal', run: { font: SANS, size: 18, color: 'FFFFFF' }, paragraph: { spacing: { after: 40, line: 264 } } },
    { id: 'QRGSidebarDivider', name: 'QRG Sidebar Divider', basedOn: 'Normal', run: { size: 8 }, paragraph: { spacing: { before: 200, after: 0 }, border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: '3A4A66', space: 1 } } } },
    { id: 'QRGBandLine', name: 'QRG Band Line', basedOn: 'Normal', run: { font: MONO, size: 15, color: C.violet, allCaps: true, characterSpacing: 20 }, paragraph: { spacing: { after: 20 } } },
    { id: 'QRGBandTitle', name: 'QRG Band Title', basedOn: 'Normal', run: { font: SANS, size: 20, color: 'FFFFFF', bold: true } },
    { id: 'QRGFooter', name: 'QRG Footer', basedOn: 'Normal', run: { font: SANS, size: 15, color: C.muted }, paragraph: { spacing: { before: 120 }, border: { top: { style: BorderStyle.SINGLE, size: 4, color: C.line, space: 6 } } } },
  ],
  characterStyles: [
    { id: 'QRGBoxLabel', name: 'QRG Box Label', run: { font: MONO, size: 15, bold: true, color: C.navy, allCaps: true, characterSpacing: 16 } },
    { id: 'QRGSectionNumber', name: 'QRG Section Number', run: { font: MONO, color: C.cobalt, bold: false } },
    { id: 'QRGLabel', name: 'QRG UI Label', run: { bold: true } },
    { id: 'QRGVerb', name: 'QRG Verb', run: { italics: true } },
    { id: 'QRGSidebarLink', name: 'QRG Sidebar Link', run: { color: 'FFFFFF', underline: {} } },
    { id: 'QRGLink', name: 'QRG Link', run: { color: C.cobalt, underline: {} } },
    { id: 'ACTIONREVIEWREQUIREMENTChar', name: 'ACTION: REVIEW REQUIREMENT Char', run: { color: 'FF0000', highlight: 'yellow' } },
  ],
};

// ---------- inline helpers ----------
// Rich text: segments like ['v:Click', ' the ', 'b:Address', ' tab.'] -> v = verb (italic), b = UI label (bold), a = ACTION note
function runs(segs) {
  return segs.map((s) => {
    if (typeof s !== 'string') return s;
    if (s.startsWith('v:')) return new TextRun({ text: s.slice(2), style: 'QRGVerb' });
    if (s.startsWith('b:')) return new TextRun({ text: s.slice(2), style: 'QRGLabel' });
    if (s.startsWith('a:')) return new TextRun({ text: s.slice(2), style: 'ACTIONREVIEWREQUIREMENTChar' });
    if (s.startsWith('k:')) return new TextRun({ text: s.slice(2), style: 'QRGBoxLabel' });
    return new TextRun(s);
  });
}
const P = (style, segs, opts = {}) => new Paragraph({ style, children: runs(segs), ...opts });
const link = (text, url, style) => new ExternalHyperlink({ link: url, children: [new TextRun({ text, style })] });

// ---------- building blocks ----------
// A pale-blue box (Example, Note, Need help, Watch out): one shaded cell, so boxes never merge
function box(width, segs, after = 100) {
  return [new Table({
    width: { size: width, type: WidthType.DXA }, columnWidths: [width], layout: TableLayoutType.FIXED, borders: NO_BORDERS,
    rows: [new TableRow({ cantSplit: true, children: [new TableCell({
      width: { size: width, type: WidthType.DXA }, borders: { top: NONE, bottom: NONE, left: NONE, right: NONE },
      shading: { type: ShadingType.CLEAR, fill: C.paleBlue, color: 'auto' }, margins: { top: 80, bottom: 80, left: 160, right: 160 },
      children: [P('QRGBoxNote', segs)],
    })] })],
  }), new Paragraph({ style: 'QRGSpacer' })];
}

function descriptionBox(width, segs = ['[What the task achieves and when the reader uses it, in two or three sentences. Put the key terms in ', 'b:bold', '.]']) {
  return new Table({
    width: { size: width, type: WidthType.DXA }, columnWidths: [width], layout: TableLayoutType.FIXED,
    rows: [new TableRow({ children: [new TableCell({
      width: { size: width, type: WidthType.DXA },
      shading: { type: ShadingType.CLEAR, fill: C.subtle, color: 'auto' },
      borders: { top: hair(), bottom: hair(), left: hair(), right: hair() },
      margins: { top: 160, bottom: 160, left: 220, right: 220 },
      children: [
        P('QRGBoxText', ['k:Description'], { spacing: { after: 60 } }),
        P('QRGBoxText', segs),
      ],
    })] })],
  });
}

function heading(num, title) {
  return new Paragraph({ style: 'QRGHeading1', children: [new TextRun({ text: num + '  ', style: 'QRGSectionNumber' }), new TextRun(title)] });
}

function fieldTable(width, head, rows) {
  const w1 = 1900, w2 = width - w1;
  const cell = (w, kids, shade) => new TableCell({
    width: { size: w, type: WidthType.DXA }, children: kids,
    shading: shade ? { type: ShadingType.CLEAR, fill: shade, color: 'auto' } : undefined,
    borders: { top: hair(), bottom: hair(), left: hair(), right: hair() },
    margins: { top: 20, bottom: 20, left: 140, right: 140 },
  });
  return new Table({
    width: { size: width, type: WidthType.DXA }, columnWidths: [w1, w2], layout: TableLayoutType.FIXED,
    rows: [
      new TableRow({ tableHeader: true, children: [cell(w1, [P('QRGTableHeader', [head[0]])], C.tableHead), cell(w2, [P('QRGTableHeader', [head[1]])], C.tableHead)] }),
      ...rows.map(([a, b]) => new TableRow({ cantSplit: true, children: [cell(w1, [P('QRGTableText', ['b:' + a])]), cell(w2, [P('QRGTableText', b)])] })),
    ],
  });
}

// steps: array of { text: segs, extra: [Paragraph|Table] }
function stepTable(width, steps) {
  const w1 = 520, w2 = width - w1;
  const b = { top: NONE, left: NONE, right: NONE, bottom: hair() };
  return new Table({
    width: { size: width, type: WidthType.DXA }, columnWidths: [w1, w2], layout: TableLayoutType.FIXED, borders: NO_BORDERS,
    rows: steps.map((s, i) => new TableRow({ cantSplit: true, children: [
      new TableCell({ width: { size: w1, type: WidthType.DXA }, borders: b, margins: { left: 0, right: 80 }, children: [P('QRGStepNumber', [String(i + 1)])] }),
      new TableCell({ width: { size: w2, type: WidthType.DXA }, borders: b, margins: { left: 0, right: 0 }, children: [P('QRGStepText', s.text), ...(s.extra ? s.extra(w2) : [])] }),
    ] })),
  });
}

function screenshot(width, label) {
  return new Table({
    width: { size: width, type: WidthType.DXA }, columnWidths: [width], layout: TableLayoutType.FIXED,
    rows: [new TableRow({ height: { value: 2000, rule: HeightRule.ATLEAST }, children: [new TableCell({
      width: { size: width, type: WidthType.DXA }, verticalAlign: VerticalAlign.CENTER,
      shading: { type: ShadingType.CLEAR, fill: C.subtle, color: 'auto' },
      borders: { top: hair(), bottom: hair(), left: hair(), right: hair() },
      children: [P('QRGCaption', [label], { alignment: AlignmentType.CENTER, spacing: { before: 0, after: 0 } })],
    })] })],
  });
}

// ---------- sidebar (page 1) ----------
// c: { who, when, where: segs; help: TextRun/link children; watch: segs or null to leave Watch out out; links: [children] }
const SIDEBAR_PROMPTS = {
  who: ['[Role responsible]'], when: ['[Event or condition that starts the task]'], where: ['[Module › Page]'],
  help: () => [new TextRun('[Task-specific contact, if any.] Something missing in D365? '), link('Raise a D365 support ticket', FORM, 'QRGSidebarLink'), new TextRun('.')],
  watch: ['[Optional. The one trap the reader must avoid. Delete this section if there is none.]'],
  links: () => [[runs(['[Other link: guide, template or page]'])[0]]],
};
function sidebar(pageH, sideW, c = SIDEBAR_PROMPTS) {
  const linksH = 1900;
  const cell = (kids, extra = {}) => new TableCell({
    width: { size: sideW, type: WidthType.DXA }, children: kids, borders: { top: NONE, bottom: NONE, left: NONE, right: NONE },
    shading: { type: ShadingType.CLEAR, fill: C.navy, color: 'auto' }, margins: { left: 440, right: 360, top: 0, bottom: 0 }, ...extra,
  });
  const main = [
    new Paragraph({ spacing: { before: 520, after: 120 }, children: [new ImageRun({ type: 'png', data: LOGO_W, transformation: { width: 120, height: 37 }, altText: { title: 'WiseTech Global', description: 'WiseTech Global logo', name: 'Logo' } })] }),
    P('QRGSidebarLabel', ['Who']), P('QRGSidebarText', c.who),
    P('QRGSidebarLabel', ['When']), P('QRGSidebarText', c.when),
    P('QRGSidebarLabel', ['Where']), P('QRGSidebarText', c.where),
    P('QRGSidebarDivider', ['']),
    P('QRGSidebarLabelHelp', ['Need help?']),
    new Paragraph({ style: 'QRGSidebarText', children: c.help() }),
    ...(c.watch ? [P('QRGSidebarLabelWatch', ['Watch out']), P('QRGSidebarText', c.watch)] : []),
  ];
  const links = [
    P('QRGSidebarLabel', ['Links'], { spacing: { before: 0, after: 60 } }),
    new Paragraph({ style: 'QRGSidebarText', children: [link('Procedure Guides', PGLIB, 'QRGSidebarLink')] }),
    new Paragraph({ style: 'QRGSidebarText', children: [link('Raise a D365 support ticket', FORM, 'QRGSidebarLink')] }),
    ...c.links().map((kids) => new Paragraph({ style: 'QRGSidebarText', children: kids })),
  ];
  return new Table({
    width: { size: sideW, type: WidthType.DXA }, columnWidths: [sideW], layout: TableLayoutType.FIXED, borders: NO_BORDERS,
    rows: [
      new TableRow({ height: { value: pageH - linksH, rule: HeightRule.EXACT }, children: [cell(main)] }),
      new TableRow({ height: { value: linksH, rule: HeightRule.EXACT }, children: [cell(links)] }),
    ],
  });
}

// ---------- page-2 band (header of later pages) ----------
function band(pageW, margin, code = 'Q[CODE]', title = '[Task title]') {
  const logoW = 3000, txtW = pageW - logoW;
  const cell = (w, kids, ml) => new TableCell({
    width: { size: w, type: WidthType.DXA }, children: kids, verticalAlign: VerticalAlign.CENTER,
    borders: { top: NONE, bottom: NONE, left: NONE, right: NONE },
    shading: { type: ShadingType.CLEAR, fill: C.navy, color: 'auto' }, margins: { left: ml, right: 200, top: 0, bottom: 0 },
  });
  return new Table({
    width: { size: pageW, type: WidthType.DXA }, columnWidths: [logoW, txtW], layout: TableLayoutType.FIXED, borders: NO_BORDERS,
    rows: [new TableRow({ height: { value: 1000, rule: HeightRule.EXACT }, children: [
      cell(logoW, [new Paragraph({ spacing: { before: 0, after: 0, line: 240, lineRule: 'auto' }, children: [new ImageRun({ type: 'png', data: LOGO_W, transformation: { width: 92, height: 28 }, altText: { title: 'WiseTech Global', description: 'WiseTech Global logo', name: 'Logo' } })] })], margin),
      cell(txtW, [P('QRGBandLine', ['Quick Reference Guide · ' + code]), P('QRGBandTitle', [title])], 200),
    ] })],
  });
}

function footer(textW, code = 'Q[CODE]', version = 'V0.1') {
  return new Footer({ children: [new Paragraph({ style: 'QRGFooter', tabStops: [{ type: 'right', position: textW }], children: [
    new TextRun('For internal use only · © 2026 WiseTech Global'),
    new TextRun({ children: [new Tab()] }),
    new TextRun({ text: code + ' · ' + version + ' · ', font: MONO }),
    new TextRun({ children: [PageNumber.CURRENT], font: MONO }),
    new TextRun({ text: ' / ', font: MONO }),
    new TextRun({ children: [PageNumber.TOTAL_PAGES], font: MONO }),
  ] })] });
}

// ---------- document ----------
const A4W = 11906, A4H = 16838;
const LAYOUT = { sideW: 3400, gap: 640, right: 680, top: 640, bottom: 860, m2: 680 };
// Main text widths (DXA) for page 1 and for later pages.
function widths(landscape) {
  const pageW = landscape ? A4H : A4W, L = LAYOUT;
  return { w1: pageW - L.sideW - L.gap - L.right, w2: pageW - 2 * L.m2 };
}

// spec: { docTitle, docDescription, code, version, bandTitle, sidebar (see sidebar()), page1: (w1) => [...], page2: (w2) => [...] }
function qrgDocument(landscape, spec) {
  const pageW = landscape ? A4H : A4W, pageH = landscape ? A4W : A4H;
  const { sideW, gap, right, top, bottom, m2 } = LAYOUT;
  const { w1, w2 } = widths(landscape);
  const size = { width: A4W, height: A4H, orientation: landscape ? PageOrientation.LANDSCAPE : PageOrientation.PORTRAIT };
  return new Document({
    creator: 'PG Builder', title: spec.docTitle, description: spec.docDescription,
    styles,
    sections: [
      { properties: { page: { size, margin: { top, bottom, left: sideW + gap, right, header: 0, footer: 360 } } }, headers: { default: new Header({ children: [sidebar(pageH, sideW, spec.sidebar), new Paragraph({})] }) }, footers: { default: footer(w1, spec.code, spec.version) }, children: spec.page1(w1) },
      { properties: { type: SectionType.NEXT_PAGE, page: { size, margin: { top: 1000 + 440, bottom, left: m2, right: m2, header: 0, footer: 360 } } },
        headers: { default: new Header({ children: [band(pageW, m2, spec.code, spec.bandTitle), new Paragraph({ spacing: { after: 0 } })] }) },
        footers: { default: footer(w2, spec.code, spec.version) }, children: spec.page2(w2) },
    ],
  });
}

// The master template: every value is a prompt in square brackets.
function build(landscape) {
  return qrgDocument(landscape, {
    docTitle: 'QRG master template', docDescription: 'Quick Reference Guide master template, release 1.0',
    code: 'Q[CODE]', version: 'V0.1', bandTitle: '[Task title]', sidebar: SIDEBAR_PROMPTS,
    page1: (w1) => [
        P('QRGTopLine', ['Quick Reference Guide · Q[CODE] · [Stream]']),
        P('QRGTitle', ['[Task title: verb first, sentence case]']),
        descriptionBox(w1),
        heading('01', '[Section title]'),
        stepTable(w1, [
          { text: ['v:Check', ' the ', 'b:Entity', ', then ', 'v:click', ' ', 'b:Modules', ' › ', 'b:[Module]', ' › ', 'b:[Menu]', ' › ', 'b:[Page]', '.'] },
          { text: ['In ', 'b:[Area]', ', ', 'v:click', ' ', 'b:[Control label]', '.'] },
          { text: ['v:Enter', ' the ', 'b:[Field label]', '.'], extra: (w) => [
            ...box(w, ['k:Example', '  [Example value or format]']),
            ...box(w, ['k:Note', '  [Short note that belongs to this step.]']),
          ] },
          { text: ['v:Enter', ' the ', 'b:[Group]', ' fields.'], extra: (w) => [
            fieldTable(w, ['Field', 'What to do'], [['[Field]', ['[Value, or the rule for choosing it]']], ['[Field]', ['v:Leave the default', '.']]]),
            new Paragraph({ spacing: { after: 80 } }),
          ] },
          { text: ['v:Confirm', ' the ', 'b:[action]', '. ', 'a:[Label not in the source: item Q[CODE]-01]'] },
        ]),
        new Paragraph({ spacing: { before: 200 } }),
        screenshot(Math.round(w1 * 0.8), '[Screenshot: crop to the controls the steps use]'),
        P('QRGCaption', ['[Caption: what the screenshot shows, with the ', 'b:screen labels', '.]']),
    ],
    page2: (w2) => [
        heading('02', '[Section title]'),
        stepTable(w2, [
          { text: ['v:Open', ' the ', 'b:[Page]', '.'] },
          { text: ['v:Check', ' the ', 'b:[Result]', '.'] },
        ]),
        heading('03', 'Final check'),
        fieldTable(w2, ['Check', 'Confirm'], [['[Check]', ['[What the reader confirms]']], ['[Check]', ['[What the reader confirms]']]]),
        new Paragraph({ style: 'QRGSpacer', spacing: { before: 200 } }),
        ...box(w2, ['k:Need help?', '  [Help that belongs to this page.] Something missing in D365? ', new ExternalHyperlink({ link: FORM, children: [new TextRun({ text: 'Raise a D365 support ticket', style: 'QRGLink' })] }), '.']),
        ...box(w2, ['k:Watch out', '  [Optional. A trap that belongs to this page.]']),
    ],
  });
}

module.exports = { qrgDocument, widths, runs, P, link, box, descriptionBox, heading, fieldTable, stepTable, screenshot, FORM, PGLIB, C, Packer, Paragraph, TextRun, ImageRun, ExternalHyperlink, AlignmentType };

if (require.main === module) {
  (async () => {
    const out = process.argv[2] || __dirname;
    for (const [land, name] of [[false, 'QRG_Word_Template-MASTER TEMPLATE.docx'], [true, 'QRG_Word_Template-MASTER TEMPLATE (Landscape).docx']]) {
      fs.writeFileSync(path.join(out, name), await Packer.toBuffer(build(land)));
      console.log('wrote', name);
    }
  })();
}
