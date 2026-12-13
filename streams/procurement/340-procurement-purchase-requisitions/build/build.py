"""Build 340 Procurement (Purchase Requisitions) v3.5 on master template release 2.4, with 361 RLPO folded in.

    python3 build.py "<out>.docx"

Keeps the template's cover, Contents, version history, About this guide, Additional Resources and section settings; replaces
Part 1 to Part 3 with content_340.py; carries the 340 screenshots (with their callouts) from the stored v3.5 file, masks the
person's name in one of them, adds two cropped screenshots, the review comments, the numbering and the Contents entries.
Afterwards: tools/question_pages.py --contents --write-contents (page numbers) and tools/pg_links.py --fix (links, D-096).
"""
import sys, os, re, io, copy, zipfile, datetime
from lxml import etree
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
TPL = os.path.join(REPO, 'templates', 'PG_Word_Template-MASTER TEMPLATE.docx')
SRC = os.path.join(HERE, '..', 'CLAUDE-340-Procurement (Purchase Requisitions) PG v3.5.docx')
STORED_AT = '7fa59df'   # the commit that stored the PG Admin's v3.5 file unchanged (9 December 2026): the screenshots come from it
SITE_SOP = os.path.join(HERE, '..', '..', '361-rlpo-reverse-logic-pos', 'sources', 'Suppressing automatic PO email to a vendor - SOP.docx')
ATTN_PNG = os.path.join(REPO, 'streams', 'procurement', 'q3401-add-a-document-reference-to-a-purchase-order', 'screenshots', 'fig1-pr-line-address.png')

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
PR = 'http://schemas.openxmlformats.org/package/2006/relationships'
q = lambda t: '{%s}%s' % (W, t)
NS = ('xmlns:w="%s" xmlns:r="%s" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
      'xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml"' % (W, R))

sys.path.insert(0, HERE)
import pgparts as P
import content_340 as C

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

    # ---------- pictures ----------
    import subprocess
    stored = subprocess.run(['git', '-C', REPO, 'show', STORED_AT + ':streams/procurement/340-procurement-purchase-requisitions/CLAUDE-340-Procurement (Purchase Requisitions) PG v3.5.docx'],
                            capture_output=True, check=True).stdout
    zs = zipfile.ZipFile(io.BytesIO(stored))
    sdoc = etree.fromstring(zs.read('word/document.xml'))
    srels = {r.get('Id'): r.get('Target') for r in etree.fromstring(zs.read('word/_rels/document.xml.rels'))}
    target_rid = {}
    def copy_media(target, data=None):
        if target in target_rid: return target_rid[target]
        name = 'media/g340_' + os.path.basename(target)
        new_media['word/' + name] = data if data is not None else zs.read('word/' + target)
        target_rid[target] = add_rel(name); return target_rid[target]
    def masked_image3():
        im = Image.open(io.BytesIO(zs.read('word/media/image3.png'))).convert('RGBA')
        d = ImageDraw.Draw(im); d.rectangle([338, 126, 592, 164], fill=(216, 228, 251, 255))   # the requester's name (PG-Rules 4.1, 3.7)
        b = io.BytesIO(); im.save(b, 'PNG'); return b.getvalue()
    def src_paragraph(media):
        for blip in sdoc.iter('{%s}blip' % A):
            if srels.get(blip.get('{%s}embed' % R)) == 'media/' + media:
                el = blip; outer = None
                while el is not None:
                    if el.tag == q('p'): outer = el
                    if el.tag in (q('tc'), q('body')): break
                    el = el.getparent()
                pc = copy.deepcopy(outer)
                ppr = pc.find(q('pPr'))
                if ppr is not None:
                    for t in ('numPr', 'pStyle'):
                        x = ppr.find(q(t))
                        if x is not None: ppr.remove(x)
                # drop text runs that sit outside the drawing (e.g. stray callout numbers typed into the paragraph)
                for r_ in list(pc.findall(q('r'))):
                    if r_.find('.//' + q('drawing')) is None and r_.find('.//{http://schemas.openxmlformats.org/markup-compatibility/2006}AlternateContent') is None and r_.find(q('t')) is not None:
                        pc.remove(r_)
                for e in pc.iter():
                    for att in ('{%s}embed' % R, '{%s}link' % R, '{%s}id' % R):
                        v = e.get(att)
                        if v and v in srels:
                            tgt = srels[v]
                            data = masked_image3() if tgt == 'media/image3.png' else None
                            e.set(att, copy_media(tgt, data))
                return etree.tostring(pc).decode()
        raise SystemExit('screenshot not found: ' + media)
    for m in ['image3.png', 'image4.png', 'image5.png', 'image6.png', 'image7.png', 'image8.png', 'image9.png', 'image10.png', 'image11.png', 'image12.png', 'image13.png', 'image14.png']:
        P.IMG['src:' + m[:-4]] = src_paragraph(m)
    # Site = RLPO, cropped from the SOP screenshot to Line details > Inventory dimensions (no names in the crop)
    zsop = zipfile.ZipFile(SITE_SOP)
    im = Image.open(io.BytesIO(zsop.read('word/media/image1.png'))).convert('RGB').crop((36, 1150, 1300, 1592))
    b = io.BytesIO(); im.save(b, 'PNG'); new_media['word/media/g340_site_rlpo.png'] = b.getvalue()
    P.IMG['site_rlpo'] = P.picture(add_rel('media/g340_site_rlpo.png'), *im.size, 'site-rlpo.png', 'Line details, Inventory dimensions tab: Site set to RLPO')
    im = Image.open(ATTN_PNG); data = open(ATTN_PNG, 'rb').read(); new_media['word/media/g340_attention.png'] = data
    P.IMG['attention'] = P.picture(add_rel('media/g340_attention.png'), *im.size, 'attention.png', 'Line details, Address tab: Attention information')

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
    for e in frag(''.join(C.keywords())): sect.addprevious(e)
    # page break before Additional Resources
    ppr = anchor.find(q('pPr')); pst = ppr.find(q('pStyle')); pst.addnext(etree.Element(q('pageBreakBefore')))

    # ---------- text in the kept template parts ----------
    s = etree.tostring(doc).decode()
    s = s.replace('[Process Name]', 'Procurement (Purchase Requisitions)')
    for n_ in [k for k in files if re.match(r'(word/(header|footer)\d*|docProps/core|docProps/app)\.xml$', k)]:
        files[n_] = files[n_].decode().replace('[Process Name]', 'Procurement (Purchase Requisitions)').encode()
    # version history: restarted at v3.5 (PG Admin, 13 December 2026)
    for ph, val in (('Author/s', 'Daniel Moreira'), ('BPO', 'Wayne Louys')):
        s, k = re.subn(r'>\[%s\]</w:t></w:r>.*?\[%s\];</w:t></w:r>' % (re.escape(ph), re.escape(ph)), '>%s</w:t></w:r>' % val, s, count=1, flags=re.S)
        assert k == 1, ph
    repl = [('[ID]', '3.5'), ('[Month Year]', 'December 2026'), ('[Actual change description]', '361 RLPO merged; template 2.4')]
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
