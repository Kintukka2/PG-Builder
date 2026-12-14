"""Build 360 Purchase Order Amendments and Maintenance v0.1 on master template release 2.4.

    python3 build.py "<out>.docx"

Takes the template's cover, Contents, version history, About this guide, Additional Resources and footers; replaces
Part 1 to Part 3 with content_360.py; adds the review comments, the numbering and the Contents entries. v0.1 has no
screenshots: the SOPs did not embed theirs (register, screenshots to capture).
Afterwards: tools/pg_links.py --fix and tools/question_pages.py --contents --write-contents.
"""
import sys, os, re, io, copy, zipfile, datetime
from lxml import etree
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
TPL = os.path.join(REPO, 'templates', 'PG_Word_Template-MASTER TEMPLATE.docx')

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
PR = 'http://schemas.openxmlformats.org/package/2006/relationships'
q = lambda t: '{%s}%s' % (W, t)
NS = ('xmlns:w="%s" xmlns:r="%s" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
      'xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml"' % (W, R))

sys.path.insert(0, HERE)
import pgparts as P
import content_360 as C

def frag(xml):
    root = etree.fromstring(f'<root {NS}>{xml}</root>')
    return list(root)

def main(out):
    zt = zipfile.ZipFile(TPL)
    files = {n: zt.read(n) for n in zt.namelist()}
    doc = etree.fromstring(files['word/document.xml'])
    body = doc.find(q('body'))
    rels = etree.fromstring(files['word/_rels/document.xml.rels'])
    new_media = {}       # zip name -> bytes
    rid_n = [500]
    def add_rel(target, typ='image'):
        rid_n[0] += 1; rid = f'rId{rid_n[0]}'
        el = etree.SubElement(rels, '{%s}Relationship' % PR); el.set('Id', rid)
        el.set('Type', f'http://schemas.openxmlformats.org/officeDocument/2006/relationships/{typ}'); el.set('Target', target)
        return rid

    # the approval thresholds list (Employee Resource Center), used as [[ext:rIdERC1|...]] in the content
    el = etree.SubElement(rels, '{%s}Relationship' % PR); el.set('Id', 'rIdERC1'); el.set('TargetMode', 'External')
    el.set('Type', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink')
    el.set('Target', 'https://wisetechglobal.sharepoint.com/sites/o-employeeresourcecentre/Employee%20Resources/D365%20PO%20Financial%20Approval%20Thresholds_Approvers_Cost%20Centers.pdf')

    # ---------- content ----------
    C.preregister()
    xml = ''.join(C.part1() + C.part2() + C.part3())
    new = frag(xml)

    # ---------- assemble the body ----------
    kids = list(body)
    def ptext(e): return ''.join(t.text or '' for t in e.iter(q('t')))
    def is_h2(e, start): return e.tag == q('p') and e.find(q('pPr') + '/' + q('pStyle')) is not None and e.find(q('pPr') + '/' + q('pStyle')).get(q('val')) == 'Heading2' and ptext(e).startswith(start)
    i1 = next(i for i, e in enumerate(kids) if is_h2(e, 'Part 1'))
    i3 = next(i for i, e in enumerate(kids) if is_h2(e, 'Additional'))
    for e in kids[i1:i3]: body.remove(e)
    anchor = kids[i3]
    for e in new: anchor.addprevious(e)
    sect = body[-1]
    pass
    # page break before Additional Resources
    ppr = anchor.find(q('pPr')); pst = ppr.find(q('pStyle')); pst.addnext(etree.Element(q('pageBreakBefore')))

    # ---------- text in the kept template parts ----------
    s = etree.tostring(doc).decode()
    s = s.replace('[Process Name]', 'Purchase Order Amendments and Maintenance')
    for n_ in [k for k in files if re.match(r'(word/(header|footer)\d*|docProps/core|docProps/app)\.xml$', k)]:
        files[n_] = files[n_].decode().replace('[Process Name]', 'Purchase Order Amendments and Maintenance').encode()
    # version history: the first draft
    for ph, val in (('Author/s', 'Daniel Moreira'), ('BPO', 'Wayne Louys')):
        s, k = re.subn(r'>\[%s\]</w:t></w:r>.*?\[%s\];</w:t></w:r>' % (re.escape(ph), re.escape(ph)), '>%s</w:t></w:r>' % val, s, count=1, flags=re.S)
        assert k == 1, ph
    repl = [('[ID]', '0.1'), ('[Month Year]', 'December 2026'), ('[Actual change description]', 'First draft')]
    for a, b_ in repl:
        assert s.count(a) == 1, (a, s.count(a)); s = s.replace(a, b_)
    assert '[Process Name]' not in s
    doc = etree.fromstring(s.encode())
    body = doc.find(q('body'))

    # ---------- Contents ----------
    sdt = body.find(q('sdt')); content = sdt.find(q('sdtContent'))
    paras = content.findall(q('p'))
    toc_ps = [p_ for p_ in paras if p_.find(q('pPr') + '/' + q('pStyle')) is not None and p_.find(q('pPr') + '/' + q('pStyle')).get(q('val')).startswith('TOC')]
    first, rest = toc_ps[0], toc_ps[1:]
    proto = {}
    for tp in toc_ps:
        proto.setdefault(tp.find(q('pPr') + '/' + q('pStyle')).get(q('val')), tp)
    entries = [(2, '_Toc241664363', 'About this guide')] + P.D.toc + [(2, '_Toc241664375', 'Additional Resources')]
    begin_runs = etree.tostring(first).decode()
    m = re.search(r'(<w:r[ >](?:(?!</w:r>).)*?fldCharType="begin".*?fldCharType="separate"/></w:r>)', begin_runs, re.S)
    field_begin = m.group(1)
    def entry(level, anc, text, with_begin):
        style = 'TOC%d' % level
        ppr_xml = etree.tostring(proto.get(style, proto['TOC2']).find(q('pPr'))).decode()
        ppr_xml = re.sub(r' xmlns:\w+="[^"]*"', '', ppr_xml)
        return (f'<w:p>{ppr_xml}{field_begin if with_begin else ""}<w:hyperlink w:anchor="{anc}" w:history="1"><w:r><w:rPr><w:rStyle w:val="Hyperlink"/></w:rPr>'
                f'<w:t xml:space="preserve">{P.esc(text)}</w:t></w:r><w:r><w:tab/></w:r><w:r><w:fldChar w:fldCharType="begin"/></w:r>'
                f'<w:r><w:instrText xml:space="preserve"> PAGEREF {anc} \\h </w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r>'
                f'<w:r><w:t>0</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:hyperlink></w:p>')
    new_entries = frag(''.join(entry(l, a, t, k == 0) for k, (l, a, t) in enumerate(entries)))
    for e in new_entries: first.addprevious(e)
    for tp in toc_ps: content.remove(tp)

    # ---------- unique drawing ids ----------
    n = 1
    for e in doc.iter('{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}docPr'):
        e.set('id', str(n)); n += 1

    files['word/document.xml'] = etree.tostring(doc, xml_declaration=True, encoding='UTF-8', standalone=True)

    # ---------- numbering: one restarted list per procedure ----------
    num = files['word/numbering.xml'].decode()
    add = ''.join(f'<w:num w:numId="{k}"><w:abstractNumId w:val="66"/><w:lvlOverride w:ilvl="0"><w:startOverride w:val="1"/></w:lvlOverride></w:num>' for k in P.D.nums)
    num = num.replace('</w:numbering>', add + '</w:numbering>')
    files['word/numbering.xml'] = num.encode()

    # ---------- comments ----------
    date = '2026-12-14T00:00:00Z'
    cx = ''.join(f'<w:comment w:id="{i}" w:author="Validation register" w:date="{date}" w:initials="VR"><w:p><w:pPr><w:pStyle w:val="CommentText"/></w:pPr>'
                 f'<w:r><w:rPr><w:rStyle w:val="CommentReference"/></w:rPr><w:annotationRef/></w:r><w:r><w:t xml:space="preserve">{P.esc(t)}</w:t></w:r></w:p></w:comment>'
                 for i, t in P.D.comments)
    files['word/comments.xml'] = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:comments xmlns:w="{W}" xmlns:r="{R}">{cx}</w:comments>').encode()
    add_rel('comments.xml', 'comments')
    ct = files['[Content_Types].xml'].decode()
    if 'comments.xml' not in ct:
        ct = ct.replace('</Types>', '<Override PartName="/word/comments.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.comments+xml"/></Types>')
    files['[Content_Types].xml'] = ct.encode()
    files['word/_rels/document.xml.rels'] = etree.tostring(rels, xml_declaration=True, encoding='UTF-8', standalone=True)
    files.update(new_media)

    tmp = out + '.tmp'
    with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as zo:
        for n_, data in files.items(): zo.writestr(n_, data)
    os.replace(tmp, out)
    print('built', out, '| comments', len(P.D.comments), '| procedures', len(P.D.nums), '| contents entries', len(entries))

if __name__ == '__main__':
    main(sys.argv[1])
