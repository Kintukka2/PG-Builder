"""Build 398 RCTI and RCI or 399 Customer and Supplier Netting v1.1 on master template release 2.4.

    python3 build.py 398 "<out>.docx"
    python3 build.py 399 "<out>.docx"

Takes the template's cover, Contents, version history, About this guide, Additional Resources and footers, replaces
Part 1 to Part 3 with the guide's content module (content_398.py here, content_399.py in the 399 folder's build/),
and adds the review comments, the numbering, the Contents entries and the version history rows.
Afterwards: tools/pg_links.py --fix, tools/question_pages.py --contents --write-contents, tools/pg_check.py.
Adapted from the 360 builder.
"""
import sys, os, re, zipfile, importlib
from lxml import etree

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
TPL = os.path.join(REPO, 'templates', 'PG_Word_Template-MASTER TEMPLATE.docx')
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
PR = 'http://schemas.openxmlformats.org/package/2006/relationships'
q = lambda t: '{%s}%s' % (W, t)
NS = ('xmlns:w="%s" xmlns:r="%s" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
      'xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml"' % (W, R))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(REPO, 'streams', 'p2p', '399-customer-and-supplier-netting', 'build'))
import pgparts as P

def frag(xml):
    return list(etree.fromstring(f'<root {NS}>{xml}</root>'))

def main(code, out):
    C = importlib.import_module('content_' + code)
    zt = zipfile.ZipFile(TPL)
    files = {n: zt.read(n) for n in zt.namelist()}
    doc = etree.fromstring(files['word/document.xml'])
    body = doc.find(q('body'))
    rels = etree.fromstring(files['word/_rels/document.xml.rels'])
    for rid, url in getattr(C, 'EXT_LINKS', {}).items():
        el = etree.SubElement(rels, '{%s}Relationship' % PR); el.set('Id', rid); el.set('TargetMode', 'External')
        el.set('Type', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink'); el.set('Target', url)

    C.preregister()
    new = frag(''.join(C.part1() + C.part2() + C.part3()))
    kids = list(body)
    def ptext(e): return ''.join(t.text or '' for t in e.iter(q('t')))
    def is_h2(e, start):
        st = e.find(q('pPr') + '/' + q('pStyle')) if e.tag == q('p') else None
        return st is not None and st.get(q('val')) == 'Heading2' and ptext(e).startswith(start)
    i1 = next(i for i, e in enumerate(kids) if is_h2(e, 'Part 1'))
    i3 = next(i for i, e in enumerate(kids) if is_h2(e, 'Additional'))
    for e in kids[i1:i3]: body.remove(e)
    anchor = kids[i3]
    for e in new: anchor.addprevious(e)
    ppr = anchor.find(q('pPr')); ppr.find(q('pStyle')).addnext(etree.Element(q('pageBreakBefore')))

    # ---------- text in the kept template parts ----------
    s = etree.tostring(doc).decode()
    s = s.replace('[Process Name]', C.PROCESS)
    for n_ in [k for k in files if re.match(r'(word/(header|footer)\d*|docProps/core|docProps/app)\.xml$', k)]:
        files[n_] = files[n_].decode().replace('[Process Name]', C.PROCESS).encode()
    # version history: one row per entry of C.HISTORY (ID, date, authors, BPO, description)
    m = re.search(r'<w:tr\b(?:(?!<w:tr\b).)*?\[ID\].*?</w:tr>', s, re.S)
    row = m.group(0)
    def fill(r, h):
        r = re.sub(r'>\[Author/s\]</w:t></w:r>.*?\[Author/s\];</w:t></w:r>', '>%s</w:t></w:r>' % P.esc(h[2]), r, count=1, flags=re.S)
        r = re.sub(r'>\[BPO\]</w:t></w:r>.*?\[BPO\];</w:t></w:r>', '>%s</w:t></w:r>' % P.esc(h[3]), r, count=1, flags=re.S)
        for a, b in (('[ID]', h[0]), ('[Month Year]', h[1]), ('[Actual change description]', h[4])):
            assert r.count(a) == 1, a; r = r.replace(a, P.esc(b))
        assert '[' not in re.sub(r'<[^>]+>', '', r), 'placeholder left in the history row'
        return r
    s = s.replace(row, ''.join(fill(row, h) for h in C.HISTORY))
    assert '[Process Name]' not in s
    doc = etree.fromstring(s.encode()); body = doc.find(q('body'))

    # ---------- Contents ----------
    content = body.find(q('sdt')).find(q('sdtContent'))
    toc_ps = [p_ for p_ in content.findall(q('p')) if p_.find(q('pPr') + '/' + q('pStyle')) is not None
              and p_.find(q('pPr') + '/' + q('pStyle')).get(q('val')).startswith('TOC')]
    first = toc_ps[0]; proto = {}
    for tp in toc_ps: proto.setdefault(tp.find(q('pPr') + '/' + q('pStyle')).get(q('val')), tp)
    entries = [(2, '_Toc241664363', 'About this guide')] + P.D.toc + [(2, '_Toc241664375', 'Additional Resources')]
    field_begin = re.search(r'(<w:r[ >](?:(?!</w:r>).)*?fldCharType="begin".*?fldCharType="separate"/></w:r>)', etree.tostring(first).decode(), re.S).group(1)
    def entry(level, anc, text, with_begin):
        ppr_xml = re.sub(r' xmlns:\w+="[^"]*"', '', etree.tostring(proto.get('TOC%d' % level, proto['TOC2']).find(q('pPr'))).decode())
        return (f'<w:p>{ppr_xml}{field_begin if with_begin else ""}<w:hyperlink w:anchor="{anc}" w:history="1"><w:r><w:rPr><w:rStyle w:val="Hyperlink"/></w:rPr>'
                f'<w:t xml:space="preserve">{P.esc(text)}</w:t></w:r><w:r><w:tab/></w:r><w:r><w:fldChar w:fldCharType="begin"/></w:r>'
                f'<w:r><w:instrText xml:space="preserve"> PAGEREF {anc} \\h </w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r>'
                f'<w:r><w:t>0</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:hyperlink></w:p>')
    for e in frag(''.join(entry(l, a, t, k == 0) for k, (l, a, t) in enumerate(entries))): first.addprevious(e)
    for tp in toc_ps: content.remove(tp)

    n = 1
    for e in doc.iter('{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}docPr'):
        e.set('id', str(n)); n += 1
    files['word/document.xml'] = etree.tostring(doc, xml_declaration=True, encoding='UTF-8', standalone=True)

    # ---------- numbering: one restarted list per procedure ----------
    num = files['word/numbering.xml'].decode()
    add = ''.join(f'<w:num w:numId="{k}"><w:abstractNumId w:val="66"/><w:lvlOverride w:ilvl="0"><w:startOverride w:val="1"/></w:lvlOverride></w:num>' for k in P.D.nums)
    files['word/numbering.xml'] = num.replace('</w:numbering>', add + '</w:numbering>').encode()

    # ---------- comments ----------
    if P.D.comments:
        date = '2026-12-21T00:00:00Z'
        cx = ''.join(f'<w:comment w:id="{i}" w:author="Validation register" w:date="{date}" w:initials="VR"><w:p><w:pPr><w:pStyle w:val="CommentText"/></w:pPr>'
                     f'<w:r><w:rPr><w:rStyle w:val="CommentReference"/></w:rPr><w:annotationRef/></w:r><w:r><w:t xml:space="preserve">{P.esc(t)}</w:t></w:r></w:p></w:comment>'
                     for i, t in P.D.comments)
        files['word/comments.xml'] = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:comments xmlns:w="{W}" xmlns:r="{R}">{cx}</w:comments>').encode()
        el = etree.SubElement(rels, '{%s}Relationship' % PR); el.set('Id', 'rId601'); el.set('Target', 'comments.xml')
        el.set('Type', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/comments')
        ct = files['[Content_Types].xml'].decode()
        if 'comments.xml' not in ct:
            ct = ct.replace('</Types>', '<Override PartName="/word/comments.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.comments+xml"/></Types>')
        files['[Content_Types].xml'] = ct.encode()
    files['word/_rels/document.xml.rels'] = etree.tostring(rels, xml_declaration=True, encoding='UTF-8', standalone=True)

    tmp = out + '.tmp'
    with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as zo:
        for n_, data in files.items(): zo.writestr(n_, data)
    os.replace(tmp, out)
    print('built', out, '| comments', len(P.D.comments), '| procedures', len(P.D.nums), '| contents entries', len(entries))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
