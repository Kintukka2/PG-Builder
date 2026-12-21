"""Template 2.4 parts (copied from the 360 builder) for the 398 and 399 builds: each builder copies the XML of a part of the PG master template
(release 2.4), so styles, numbering, borders and shading are the template's own.

Inline markup in text: **bold**  *italic*  [[anchor|text]] link to a heading in this guide  {{text}} ACTION note phrase.
"""
import re, html

def esc(t): return html.escape(t, quote=False)

class Doc:
    def __init__(self):
        self.bm = 9000; self.cid = 0; self.comments = []; self.nums = []; self.next_num = 900
        self.toc = []; self.counters = [0, 0, 0]; self.images = []; self.anchors = {}
    def comment(self, text):
        i = self.cid; self.cid += 1; self.comments.append((i, text)); return i
    def num(self):
        n = self.next_num; self.next_num += 1; self.nums.append(n); return n
    def bmk(self, name):
        i = self.bm; self.bm += 1
        return f'<w:bookmarkStart w:id="{i}" w:name="{name}"/>', f'<w:bookmarkEnd w:id="{i}"/>'

D = Doc()
IMG = {}   # picture key -> paragraph XML, filled by build.py before the content is built
CS = '<w:rFonts w:cs="Segoe UI"/><w:szCs w:val="20"/>'

TOK = re.compile(r'(\*\*.+?\*\*|\*[^*\s][^*]*?\*|\[\[[^\]]+\]\]|\{\{.+?\}\})')
def runs(text, rpr=''):
    out = []
    for part in TOK.split(text):
        if not part: continue
        if part.startswith('**'):
            inner = part[2:-2]
            # italic inside bold is not used; bold text may hold a link-free label
            out.append(f'<w:r><w:rPr><w:b/>{rpr}</w:rPr><w:t xml:space="preserve">{esc(inner)}</w:t></w:r>')
        elif part.startswith('[['):
            a, _, t = part[2:-2].partition('|')
            if a.startswith('ext:'):   # an external link through a relationship of the template, e.g. ext:rId16 (the support form)
                out.append(f'<w:hyperlink r:id="{a[4:]}" w:history="1"><w:r><w:rPr><w:rStyle w:val="Hyperlink"/>{rpr}</w:rPr><w:t xml:space="preserve">{esc(t)}</w:t></w:r></w:hyperlink>'); continue
            out.append(f'<w:hyperlink w:anchor="{a}" w:history="1"><w:r><w:rPr><w:rStyle w:val="Hyperlink"/>{rpr}</w:rPr><w:t xml:space="preserve">{esc(t)}</w:t></w:r></w:hyperlink>')
        elif part.startswith('{{'):
            out.append(f'<w:r><w:rPr><w:rStyle w:val="ACTIONREVIEWREQUIREMENTChar"/>{rpr}</w:rPr><w:t xml:space="preserve">{esc(part[2:-2])}</w:t></w:r>')
        elif part.startswith('*') and part.endswith('*') and len(part) > 2:
            out.append(f'<w:r><w:rPr><w:i/>{rpr}</w:rPr><w:t xml:space="preserve">{esc(part[1:-1])}</w:t></w:r>')
        else:
            out.append(f'<w:r>{"<w:rPr>" + rpr + "</w:rPr>" if rpr else ""}<w:t xml:space="preserve">{esc(part)}</w:t></w:r>')
    return ''.join(out)

def wrap_comment(inner, comment):
    if not comment: return inner
    i = D.comment(comment)
    return (f'<w:commentRangeStart w:id="{i}"/>{inner}<w:commentRangeEnd w:id="{i}"/>'
            f'<w:r><w:rPr><w:rStyle w:val="CommentReference"/></w:rPr><w:commentReference w:id="{i}"/></w:r>')

def p(text='', style=None, ppr='', rpr='', comment=None):
    st = f'<w:pStyle w:val="{style}"/>' if style else ''
    return f'<w:p><w:pPr>{st}{ppr}</w:pPr>{wrap_comment(runs(text, rpr), comment)}</w:p>'

def body(t, comment=None): return p(t, 'PGBodyText', comment=comment)
def lead(t): return p(t, 'PGBodyText', ppr='<w:keepNext/>')
def bullet(t, comment=None): return p(t, 'Bullet12', comment=comment)
def navp(t): return p(t, 'Bullet-nav')
def numbered(t): return p(t, 'Numberedlist11')
def note(t, comment=None): return p('**Note:** ' + t, 'PGNotesBox', comment=comment)
def important(t, comment=None): return p('**Important:** ' + t, 'PGImportantBox', comment=comment)
def offsys(where): return p(f'**Off-system**: this step is completed outside D365, in {where}.', 'PGOffSystemBox')
def action_note(t, comment=None): return p(t, 'ACTIONREVIEWREQUIREMENT', comment=comment)
def tableinfo(t): return p(t, 'Tableinfo')
def blank(): return '<w:p/>'

SPACE = '<w:p><w:pPr><w:pStyle w:val="PGBodyText"/></w:pPr></w:p>'   # the template's empty paragraph before a Heading 4 or 5

def h5(text, anchor=None):
    if not anchor: return SPACE + p(text, 'Heading5')
    s, e = D.bmk(anchor); D.anchors[anchor] = text
    return SPACE + f'<w:p><w:pPr><w:pStyle w:val="Heading5"/></w:pPr>{s}<w:r><w:t xml:space="preserve">{esc(text)}</w:t></w:r>{e}</w:p>'

def part(title, anchor):
    s, e = D.bmk(anchor); t1, t2 = D.bmk('_TocPG' + anchor)
    D.toc.append((2, '_TocPG' + anchor, title)); D.anchors[anchor] = title
    return (f'<w:p><w:pPr><w:pStyle w:val="Heading2"/><w:pageBreakBefore/></w:pPr>{t1}{s}<w:r><w:t xml:space="preserve">{esc(title)}</w:t></w:r>{e}{t2}</w:p>')

def h4plain(title, anchor, pagebreak=True):
    """Part 1 Heading 4 (High-level process, Roles and responsibilities, Key concepts): not numbered."""
    s, e = D.bmk(anchor); t1, t2 = D.bmk('_TocPG' + anchor)
    D.toc.append((4, '_TocPG' + anchor, title)); D.anchors[anchor] = title
    pb = '<w:pageBreakBefore/>' if pagebreak else ''
    return ('' if pagebreak else SPACE) + f'<w:p><w:pPr><w:pStyle w:val="Heading4"/>{pb}</w:pPr>{t1}{s}<w:r><w:t xml:space="preserve">{esc(title)}</w:t></w:r>{e}{t2}</w:p>'

def topic(level, title, anchor, pagebreak=True):
    """Part 2 headings, numbered automatically (numId 71 of the template): level 3 topic, 4 subtopic, 'f' further subdivision.
    Returns the XML and records the number for the Contents and for links."""
    if level == 3: D.counters = [D.counters[0] + 1, 0, 0]; num = f'{D.counters[0]}.'
    elif level == 4: D.counters[1] += 1; D.counters[2] = 0; num = f'{D.counters[0]}.{D.counters[1]}'
    else: D.counters[2] += 1; num = f'{D.counters[0]}.{D.counters[1]}.{D.counters[2]}'
    style = {3: 'Heading3', 4: 'Heading4', 'f': 'PGFurtherSubdivision'}[level]
    ilvl = {3: 0, 4: 1, 'f': 2}[level]
    s, e = D.bmk(anchor); t1, t2 = D.bmk('_TocPG' + anchor)
    D.toc.append(({3: 3, 4: 4, 'f': 4}[level], '_TocPG' + anchor, f'{num} {title}'))
    D.anchors[anchor] = f'{num} {title}'
    pb = '<w:pageBreakBefore/>' if pagebreak else ''
    return (f'<w:p><w:pPr><w:pStyle w:val="{style}"/>{pb}<w:numPr><w:ilvl w:val="{ilvl}"/><w:numId w:val="71"/></w:numPr></w:pPr>'
            f'{t1}{s}<w:r><w:t xml:space="preserve">{esc(title)}</w:t></w:r>{e}{t2}</w:p>')

def link(anchor):
    """[[anchor|number and title]] for a heading already built."""
    return f'[[{anchor}|{D.anchors[anchor]}]]'

# ---------- tables ----------
HDR = '<w:shd w:val="clear" w:color="auto" w:fill="1D1765"/>'
ALLB = ('<w:tcBorders><w:top w:val="single" w:sz="4" w:space="0" w:color="000000" w:themeColor="text1"/><w:left w:val="single" w:sz="4" w:space="0" w:color="000000" w:themeColor="text1"/>'
        '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000" w:themeColor="text1"/><w:right w:val="single" w:sz="4" w:space="0" w:color="000000" w:themeColor="text1"/></w:tcBorders>')
BOT = '<w:tcBorders><w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000" w:themeColor="text1"/></w:tcBorders>'
BLUE = '<w:shd w:val="clear" w:color="auto" w:fill="DEEAF6" w:themeFill="accent5" w:themeFillTint="33"/>'
GREEN = '<w:shd w:val="clear" w:color="auto" w:fill="E2EFD9" w:themeFill="accent6" w:themeFillTint="33"/>'
GRAY = '<w:shd w:val="clear" w:color="auto" w:fill="E7E6E6" w:themeFill="background2"/>'
LOOK = '<w:tblLook w:val="04A0" w:firstRow="1" w:lastRow="0" w:firstColumn="1" w:lastColumn="0" w:noHBand="0" w:noVBand="1"/>'

def tbl(widths, rows, fixed=False, style='TableGrid'):
    grid = ''.join(f'<w:gridCol w:w="{w}"/>' for w in widths)
    lay = '<w:tblLayout w:type="fixed"/>' if fixed else ''
    return (f'<w:tbl><w:tblPr><w:tblStyle w:val="{style}"/><w:tblW w:w="{sum(widths)}" w:type="dxa"/>{lay}{LOOK}</w:tblPr>'
            f'<w:tblGrid>{grid}</w:tblGrid>{"".join(rows)}</w:tbl>')

def tc(w, content, tcpr=''):
    # a cell must end with a paragraph (OOXML): after a nested table, or in an empty cell, add an empty one
    if not content or content.endswith('</w:tbl>'):
        content += '<w:p><w:pPr><w:spacing w:before="0" w:after="0"/><w:rPr><w:sz w:val="8"/></w:rPr></w:pPr></w:p>'
    return f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>{tcpr}</w:tcPr>{content}</w:tc>'

def cp(text, comment=None, bold=False):
    """A plain table-cell paragraph, as the template's cells have it."""
    t = ('**' + text + '**') if bold and '**' not in text else text
    return f'<w:p><w:pPr><w:rPr>{CS}</w:rPr></w:pPr>{wrap_comment(runs(t), comment)}</w:p>'

def header_row(widths, labels, extra=''):
    cells = ''.join(tc(w, p(l, 'Table-Heading'), HDR + extra) for w, l in zip(widths, labels))
    return f'<w:tr><w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>{cells}</w:tr>'

def cell(content, first_bold=False):
    """content: str or list. '- ' Bullet 1.2; '> ' Bullet-nav; ('img', xml) a picture paragraph; ('xml', raw); ('note', t); ('important', t);
    ('nested', kind, rows) a nested table; ('c', text, comment) a paragraph with a review comment."""
    items = content if isinstance(content, list) else [content]
    out = []
    for k, t in enumerate(items):
        if isinstance(t, tuple):
            kind = t[0]
            if kind == 'img': out.append(IMG[t[1]])
            elif kind == 'xml': out.append(t[1])
            elif kind == 'note': out.append(cp('**Note:** ' + t[1], t[2] if len(t) > 2 else None))
            elif kind == 'important': out.append(p('**Important:** ' + t[1], 'PGImportantBox', comment=t[2] if len(t) > 2 else None))
            elif kind == 'action': out.append(p(t[1], 'ACTIONREVIEWREQUIREMENT', comment=t[2] if len(t) > 2 else None))
            elif kind == 'nested': out.append(nested(t[1], t[2]))
            elif kind == 'c': out.append(cp(t[1], t[2]))
            elif kind == 'bullet': out.append(p(t[1], 'Bullet12', comment=t[2] if len(t) > 2 else None))
            continue
        if t.startswith('- '): out.append(p(t[2:], 'Bullet12'))
        elif t.startswith('> '): out.append(p(t[2:], 'Bullet-nav'))
        else: out.append(cp(t, bold=(first_bold and k == 0)))
    return ''.join(out)

def concept_table(headers, rows, widths=None, bold_first=True, comment=None):
    n = len(headers)
    widths = widths or {2: [2425, 6642], 3: [2425, 3382, 3260], 4: [1900, 2389, 2389, 2389]}[n]
    va = '<w:vAlign w:val="center"/>'
    out = [header_row(widths, headers, va)]
    for r in rows:
        cells = ''.join(tc(w, cell(c, first_bold=(bold_first and j == 0))) for j, (w, c) in enumerate(zip(widths, r)))
        out.append(f'<w:tr><w:trPr><w:cantSplit/></w:trPr>{cells}</w:tr>')
    return tbl(widths, out)

def overview_table(rows):
    """rows: (anchor, [what the user does], output)"""
    W = [3312, 5760]
    out = [header_row(W, ['Step', 'Description'])]
    for a, desc, outp in rows:
        c2 = ''.join(cp(d) for d in (desc if isinstance(desc, list) else [desc])) + cp('**Output**: ' + outp)
        out.append(f'<w:tr><w:trPr><w:cantSplit/></w:trPr>{tc(W[0], cp(link(a)))}{tc(W[1], c2)}</w:tr>')
    return tbl(W, out)

def stream_table(stream, area, roles):
    W = [1129, 3996, 4084]
    out = [header_row(W, ['Stream', 'Process Area', 'Key Roles']),
           '<w:tr>' + tc(W[0], cp(stream, bold=True)) + tc(W[1], cp(area)) + tc(W[2], ''.join(bullet(r) for r in roles)) + '</w:tr>']
    return tbl(W, out)

def process_table(rows):
    """rows: (n, anchor, who, when, where)"""
    W = [535, 2070, 2250, 2970, 1242]
    hdr = ''.join(tc(w, p(l, 'Table-Heading'), ALLB + HDR) for w, l in zip(W, ['#', 'Action', 'Who', 'When', 'Where']))
    out = [f'<w:tr><w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>{hdr}</w:tr>']
    for n, a, who, when, where in rows:
        num = f'<w:p><w:pPr><w:jc w:val="center"/><w:rPr>{CS}<w:b/><w:bCs/></w:rPr></w:pPr><w:r><w:t>{n}</w:t></w:r></w:p>'
        title = D.anchors[a].split(' ', 1)[1]
        cells = tc(W[0], num) + tc(W[1], cp(f'[[{a}|{title}]]')) + tc(W[2], cp(who)) + tc(W[3], cp(when)) + tc(W[4], cp(where, bold=True))
        out.append(f'<w:tr><w:trPr><w:cantSplit/></w:trPr>{cells}</w:tr>')
    return tbl(W, out, fixed=True)

def roles_matrix(roles, rows):
    """rows: (anchor, marks) marks a string per role: 'R', 'I' or ''."""
    rw = 1000
    W = [9072 - rw * len(roles)] + [rw] * len(roles)
    hdr = tc(W[0], f'<w:p><w:pPr><w:rPr><w:b/><w:bCs/><w:szCs w:val="20"/></w:rPr></w:pPr><w:r><w:rPr><w:b/><w:szCs w:val="20"/></w:rPr><w:t>Tasks / Business Roles</w:t></w:r></w:p>')
    for w, r in zip(W[1:], roles):
        hdr += tc(w, f'<w:p><w:pPr><w:ind w:left="113" w:right="113"/><w:rPr><w:szCs w:val="20"/></w:rPr></w:pPr><w:r><w:rPr><w:b/><w:szCs w:val="20"/></w:rPr><w:t xml:space="preserve">{esc(r)}</w:t></w:r></w:p>',
                  '<w:textDirection w:val="btLr"/><w:vAlign w:val="center"/>')
    out = [f'<w:tr><w:trPr><w:cantSplit/><w:trHeight w:val="2100"/><w:tblHeader/></w:trPr>{hdr}</w:tr>']
    for a, marks in rows:
        c = tc(W[0], f'<w:p><w:pPr><w:rPr><w:szCs w:val="20"/></w:rPr></w:pPr>{runs(link(a), "<w:szCs w:val=\"20\"/>")}</w:p>')
        for w, m in zip(W[1:], marks):
            c += tc(w, f'<w:p><w:pPr><w:jc w:val="center"/><w:rPr><w:szCs w:val="20"/></w:rPr></w:pPr>' + (f'<w:r><w:rPr><w:szCs w:val="20"/></w:rPr><w:t>{m}</w:t></w:r>' if m else '') + '</w:p>', '' if m else BLUE)
        out.append(f'<w:tr><w:trPr><w:cantSplit/></w:trPr>{c}</w:tr>')
    return tbl(W, out)

def report_table(nav, desc):
    W = [4135, 4937]
    hdr = (tc(W[0], f'<w:p><w:pPr><w:ind w:left="720"/><w:rPr><w:rFonts w:cs="Segoe UI"/><w:b/><w:bCs/></w:rPr></w:pPr><w:r><w:rPr><w:rFonts w:cs="Segoe UI"/><w:b/></w:rPr><w:t>Navigation</w:t></w:r></w:p>', HDR) +
           tc(W[1], f'<w:p><w:pPr><w:rPr><w:rFonts w:cs="Segoe UI"/><w:b/><w:bCs/></w:rPr></w:pPr><w:r><w:rPr><w:rFonts w:cs="Segoe UI"/><w:b/></w:rPr><w:t>Description</w:t></w:r></w:p>', HDR))
    return tbl(W, [f'<w:tr><w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>{hdr}</w:tr>',
                   f'<w:tr><w:trPr><w:cantSplit/></w:trPr>{tc(W[0], "".join(navp(n) for n in nav))}{tc(W[1], cell(desc))}</w:tr>'])

# nested tables (rule 3.6): kinds fields, options, cases
NESTED = {'fields': ('Field', 'What to do', [1800, 4392]), 'options': ('Option', 'Meaning', [1800, 4392]),
          'cases': ('If…', 'Then…', [2160, 4032])}
CNF1 = '<w:cnfStyle w:val="100000000000" w:firstRow="1" w:lastRow="0" w:firstColumn="0" w:lastColumn="0" w:oddVBand="0" w:evenVBand="0" w:oddHBand="0" w:evenHBand="0" w:firstRowFirstColumn="0" w:firstRowLastColumn="0" w:lastRowFirstColumn="0" w:lastRowLastColumn="0"/>'
CNFC = '<w:cnfStyle w:val="001000000000" w:firstRow="0" w:lastRow="0" w:firstColumn="1" w:lastColumn="0" w:oddVBand="0" w:evenVBand="0" w:oddHBand="0" w:evenHBand="0" w:firstRowFirstColumn="0" w:firstRowLastColumn="0" w:lastRowFirstColumn="0" w:lastRowLastColumn="0"/>'
def nested(kind, rows):
    h1, h2, W = NESTED[kind]
    hp = lambda t: f'<w:p><w:pPr><w:pStyle w:val="nested-table-heading"/><w:rPr><w:b/><w:i/></w:rPr></w:pPr><w:r><w:rPr><w:b/><w:i/></w:rPr><w:t xml:space="preserve">{esc(t)}</w:t></w:r></w:p>'
    out = [f'<w:tr><w:trPr>{CNF1}</w:trPr><w:tc><w:tcPr>{CNFC}<w:tcW w:w="{W[0]}" w:type="dxa"/></w:tcPr>{hp(h1)}</w:tc><w:tc><w:tcPr><w:tcW w:w="{W[1]}" w:type="dxa"/></w:tcPr>{hp(h2)}</w:tc></w:tr>']
    for first, second in rows:
        c1 = f'<w:p><w:pPr><w:pStyle w:val="nested-table-line"/><w:rPr><w:i/><w:szCs w:val="20"/></w:rPr></w:pPr>{runs(first)}</w:p>'
        c2 = ''.join(f'<w:p><w:pPr><w:pStyle w:val="nested-table-bullet"/><w:rPr><w:i/></w:rPr></w:pPr>{runs(b, "<w:i/>")}</w:p>'
                     for b in (second if isinstance(second, list) else [second]))
        out.append(f'<w:tr><w:tc><w:tcPr>{CNFC}<w:tcW w:w="{W[0]}" w:type="dxa"/></w:tcPr>{c1}</w:tc><w:tc><w:tcPr><w:tcW w:w="{W[1]}" w:type="dxa"/></w:tcPr>{c2}</w:tc></w:tr>')
    return tbl(W, out, fixed=True, style='PGNestedTable')

PW = [2592, 6480]
def boundary(label, fill, paras):
    return (f'<w:tr><w:trPr><w:cantSplit/></w:trPr>{tc(PW[0], p(label, "PROCESSSTARTENDBody"), BOT + fill)}'
            f'{tc(PW[1], paras, BOT + fill)}</w:tr>')

def procedure(prereqs, resp, steps, end, lead_text=None):
    """steps: list of tuples (action, description[, comment[, 'offsys']]). end: ('complete', [outcomes])
    or ('step', [outputs], anchor)."""
    numid = D.num()
    hc = lambda t, jc: (f'<w:p><w:pPr>{"<w:jc w:val=\"center\"/>" if jc else ""}<w:rPr><w:rFonts w:cs="Segoe UI"/><w:b/><w:bCs/></w:rPr></w:pPr>'
                        f'<w:r><w:rPr><w:rFonts w:cs="Segoe UI"/><w:b/><w:bCs/></w:rPr><w:t>{t}</w:t></w:r></w:p>')
    rows = [f'<w:tr><w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>{tc(PW[0], hc("Action", True))}{tc(PW[1], hc("Description", False))}</w:tr>']
    start = (p('Pre-requisites:', 'PROCESSSTARTENDBody') + ''.join(bullet(x) for x in prereqs) +
             p('Responsibility:', 'PROCESSSTARTENDBody') + ''.join(bullet(x) for x in resp))
    rows.append(boundary('PROCESS START', BLUE, start))
    for st in steps:
        action, desc = st[0], st[1]
        com = st[2] if len(st) > 2 else None
        shade = GRAY if (len(st) > 3 and st[3] == 'offsys') else ''
        ap = (f'<w:p><w:pPr><w:pStyle w:val="ListParagraph"/><w:numPr><w:ilvl w:val="0"/><w:numId w:val="{numid}"/></w:numPr>'
              f'<w:ind w:left="360" w:hanging="360"/><w:rPr>{CS}</w:rPr></w:pPr>{wrap_comment(runs(action), com)}</w:p>')
        rows.append(f'<w:tr><w:trPr><w:cantSplit/></w:trPr>{tc(PW[0], ap, BOT + shade)}{tc(PW[1], cell(desc), BOT + shade)}</w:tr>')
    if end[0] == 'complete':
        rows.append(boundary('PROCESS COMPLETE', GREEN, p('Outcomes:', 'PROCESSSTARTENDBody') + ''.join(bullet(x) for x in end[1])))
    else:
        outs = list(end[1]); who = outs.pop()[:-1] + ': continue to ' if outs and outs[-1].endswith(':') else 'Continue to '
        rows.append(boundary('STEP COMPLETE', BLUE, ''.join(bullet(x) for x in outs) + bullet(who + link(end[2]))))
    out = [lead(lead_text)] if lead_text else []
    return ''.join(out) + tbl(PW, rows, fixed=True)

# ---------- pictures ----------
def picture(rid, w_px, h_px, name, descr, max_w_in=4.3, max_h_in=3.0):
    win = min(max_w_in, w_px / 110.0); hin = win * h_px / w_px
    if hin > max_h_in: hin = max_h_in; win = hin * w_px / h_px
    cx, cy = int(win * 914400), int(hin * 914400)
    n = 8000 + len(D.images); D.images.append(rid)
    A = 'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
    P = 'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"'
    return (f'<w:p><w:pPr><w:keepNext/><w:spacing w:before="60" w:after="60"/><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:noProof/></w:rPr><w:drawing>'
            f'<wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="{n}" name="Picture {n}" descr="{esc(descr)}"/>'
            f'<wp:cNvGraphicFramePr><a:graphicFrameLocks {A} noChangeAspect="1"/></wp:cNvGraphicFramePr>'
            f'<a:graphic {A}><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic {P}>'
            f'<pic:nvPicPr><pic:cNvPr id="{n}" name="{esc(name)}"/><pic:cNvPicPr><a:picLocks noChangeAspect="1"/></pic:cNvPicPr></pic:nvPicPr>'
            f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
            f'<a:ln w="6350"><a:solidFill><a:srgbClr val="BFBFBF"/></a:solidFill></a:ln></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>')
