"""The mechanical checks behind /final-check (PG-Rules rule 10, D-114).

  python3 tools/pg_check.py "<guide>.docx"                 draft level: notes to the author and comments allowed
  python3 tools/pg_check.py "<guide>.docx" --level final   before sign-off or publication: none allowed
  python3 tools/pg_check.py "<guide>.docx" --json

Each check gives PASS, WARN or FAIL with where and the fix. Judgement checks (nothing invented, one action per
row, the navigation pattern, no Locate steps, Part 3 kept brief) are read by Claude, not by this script.
"""
import argparse, json, os, re, sys, zipfile
from lxml import etree

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
def q(t): return '{%s}%s' % (W, t)
def text(el): return ''.join(t.text or '' for t in el.iter(q('t')))
def pstyle(p):
    s = p.find(q('pPr') + '/' + q('pStyle')); return s.get(q('val')) if s is not None else ''

ACTION_STYLES = ('ACTIONREVIEWREQUIREMENT',)
HEAD_BREAK = ('Heading2', 'Heading3', 'Heading4', 'PGFurtherSubdivision')


class Guide:
    def __init__(self, path):
        self.path = path; self.name = os.path.basename(path)
        z = zipfile.ZipFile(path)
        self.doc = etree.fromstring(z.read('word/document.xml')); self.body = self.doc.find(q('body'))
        self.styles = etree.fromstring(z.read('word/styles.xml'))
        self.comments = etree.fromstring(z.read('word/comments.xml')) if 'word/comments.xml' in z.namelist() else None
        rels = etree.fromstring(z.read('word/_rels/document.xml.rels'))
        self.links = {r.get('Id'): r.get('Target') for r in rels}
        self.style_names = {s.get(q('styleId')): (s.find(q('name')).get(q('val')) if s.find(q('name')) is not None else '') for s in self.styles.iter(q('style'))}
        self.break_styles = {s.get(q('styleId')) for s in self.styles.iter(q('style')) if s.find('.//' + q('pageBreakBefore')) is not None}

    def paragraphs(self): return list(self.body.iter(q('p')))

    def char_action(self, r):
        rs = r.find(q('rPr') + '/' + q('rStyle'))
        return rs is not None and rs.get(q('val'), '').startswith('ACTIONREVIEWREQUIREMENT')

    def reader_text(self):
        """Text the reader sees: not the version history table, not notes to the author."""
        out = []
        hist = self.history_table()
        for p in self.paragraphs():
            if hist is not None and hist in p.iterancestors(): continue
            if pstyle(p) in ACTION_STYLES: continue
            out.append(''.join(text(r) for r in p.iter(q('r')) if not self.char_action(r)))
        return out

    def history_table(self):
        for t in self.body.iter(q('tbl')):
            rows = t.findall(q('tr'))
            if rows and 'Description of change' in text(rows[0]): return t
        return None


def checks(g, level):
    res = []
    def add(status, name, detail='', fix=''): res.append({'status': status, 'check': name, 'detail': detail, 'fix': fix})
    final = level == 'final'
    paras = g.paragraphs(); reader = g.reader_text(); body = '\n'.join(reader)

    # File name and version (5.3, 5.5)
    m = re.match(r'^(?:CLAUDE-|REVIEW COPY-)?((?:\d{3})|(?:O-\d{4})|TBC)-(.+) PG v(\d+\.\d+)\.docx$', g.name)
    if not m: add('FAIL', 'File name (5.3)', g.name, 'Rename to CLAUDE-<code>-<Title> PG v<x.y>.docx')
    else:
        code, ver = m.group(1), m.group(3)
        if code == 'TBC': add('FAIL' if final else 'WARN', 'Code (5.2)', 'The guide has no confirmed code (TBC).', 'Get a code with tools/pg_number.py; the PG Admin confirms it.')
        else: add('PASS', 'File name (5.3)', g.name)
        hist = g.history_table()
        if hist is None: add('FAIL', 'Version history (5.5)', 'No version history table found.', 'Keep the template\'s version history table.')
        else:
            rows = [[text(c).strip() for c in r.findall(q('tc'))] for r in hist.findall(q('tr'))[1:]]
            rows = [r for r in rows if any(r)]
            last = rows[-1] if rows else []
            if last and last[0].lstrip('v') != ver: add('FAIL', 'Version history (5.5)', 'Last row is %s, the file is v%s.' % (last[0], ver), 'Add a row for v%s, or fix the file name.' % ver)
            elif last and len(last) > 4 and len(last[4]) > 60: add('WARN', 'Version history (5.5)', 'Description of change is %d characters.' % len(last[4]), 'Keep it to a few words; the detail goes in the register.')
            else: add('PASS', 'Version history (5.5)', 'Last row %s.' % (last[0] if last else '-'))

    # Lists (3.3)
    cw = [text(p)[:60] for p in paras if pstyle(p) == 'CWBullet1']
    add('FAIL' if cw else 'PASS', 'List styles (3.3)', '%d paragraphs in CW_Bullet 1%s' % (len(cw), (': ' + cw[0]) if cw else ''), 'Use Bullet 1.2, or Bullet-nav for navigation paths.' if cw else '')

    # Nested tables (3.6)
    nested = [t for t in g.body.iter(q('tbl')) if any(a.tag == q('tc') for a in t.iterancestors())]
    bad = []
    for t in nested:
        st = t.find(q('tblPr') + '/' + q('tblStyle')); sid = st.get(q('val')) if st is not None else ''
        rows = t.findall(q('tr')); head = [text(c).strip() for c in rows[0].findall(q('tc'))] if rows else []
        kind_ok = bool(head) and (head[0] in ('Field', 'Option', 'Code') or (head[0].rstrip('.…') == 'If' and len(head) > 1 and head[1].rstrip('.…') == 'Then'))
        if head[:1] == ['Action'] or (head and head[0].lower().startswith('step')): bad.append('holds steps (%s)' % ' | '.join(head))
        elif sid != 'PGNestedTable': bad.append('style %s (%s)' % (g.style_names.get(sid, sid or 'none'), ' | '.join(head)))
        elif not kind_ok: bad.append('header %s' % ' | '.join(head))
        if any(any(a.tag == q('tc') for a in tt.iterancestors()) for tt in t.iter(q('tbl')) if tt is not t): bad.append('a table nested two levels')
    if not nested: add('PASS', 'Nested tables (3.6)', 'None in the guide.')
    else: add('FAIL' if bad else 'PASS', 'Nested tables (3.6)', '%d nested tables%s' % (len(nested), ('; ' + '; '.join(bad[:4])) if bad else ''), 'PG Nested Table style; Field | What to do, Option | Meaning or If… | Then…; numbered steps instead of a table of steps.' if bad else '')
    vague = sorted({m.group(0) for t in nested for m in re.finditer(r'(?i)\b(select|choose) the (appropriate|relevant|correct) [^.\n]{0,40}', text(t))})
    if vague: add('WARN', 'Values in nested tables (3.6)', '; '.join(vague[:3]), 'Give the value or the rule for choosing it.')

    # Page breaks (2.3): Parts, and every topic and subtopic in Part 2
    missing, manual = [], []; prev = None; part = 0
    def breaks_before(el, prv):
        if el.find(q('pPr') + '/' + q('pageBreakBefore')) is not None or pstyle(el) in g.break_styles: return 'set'
        if prv is not None and (prv.find('.//' + q('sectPr')) is not None or any(b.get(q('type')) == 'page' for b in prv.iter(q('br')))): return 'manual'
        return ''
    for el in g.body:
        if el.tag != q('p'):
            if el.tag == q('tbl'): prev = el
            continue
        s, t = pstyle(el), text(el).strip()
        if s == 'Heading2' and re.match(r'Part (\d)', t): part = int(re.match(r'Part (\d)', t).group(1))
        check = (s == 'Heading2' and t.startswith('Part')) or (part == 2 and s in ('Heading3', 'Heading4', 'PGFurtherSubdivision'))
        if check and t:
            follows_head = prev is not None and prev.tag == q('p') and pstyle(prev) in HEAD_BREAK + ('Heading1',)
            b = breaks_before(el, prev if prev is not None and prev.tag == q('p') else None)
            if b == 'manual' and s != 'Heading2': manual.append(t[:50])
            elif not b and not follows_head: missing.append(t[:50])
        if t or el.find('.//' + q('sectPr')) is not None or any(x.get(q('type')) == 'page' for x in el.iter(q('br'))): prev = el
    if missing: add('FAIL', 'Page breaks (2.3)', '%d headings without a page break: %s' % (len(missing), '; '.join(missing[:4])), 'Set Page break before on the heading.')
    else: add('PASS', 'Page breaks (2.3)', 'Every Part, topic and subtopic starts on a new page%s.' % (' (%d through a manual break, which is allowed, D-115)' % len(manual) if manual else ''))

    # Heading spacing (2.2, D-132): the template's empty paragraph before each Heading 4 and Heading 5 that does not start a page
    def blank(el): return el is not None and el.tag == q('p') and not text(el).strip() and el.find('.//' + q('drawing')) is None
    tight, prev = [], None
    for el in g.body:
        if el.tag == q('p') and pstyle(el) in ('Heading4', 'Heading5') and text(el).strip():
            starts_page = el.find(q('pPr') + '/' + q('pageBreakBefore')) is not None or pstyle(el) in g.break_styles
            after_box = prev is not None and prev.tag == q('p') and pstyle(prev) in ('PGOffSystemBox', 'PGOff-SystemBox', 'PGCalloutBox')   # as the template's off-system topic
            if not starts_page and not after_box and not blank(prev): tight.append(text(el).strip()[:40])
        prev = el
    if tight: add('FAIL' if final else 'WARN', 'Heading spacing (2.2)', '%d headings without the empty paragraph before them: %s' % (len(tight), '; '.join(tight[:4])), 'Add an empty paragraph before each Heading 4 and Heading 5, as the master template has.')
    else: add('PASS', 'Heading spacing (2.2)', 'Every Heading 4 and Heading 5 has the template\'s space before it.')

    # Off-system topics (3.8): written as procedures
    sections, cur, part = [], None, 0
    for el in g.body:
        if el.tag == q('p'):
            s, t = pstyle(el), text(el).strip()
            if s == 'Heading2' and re.match(r'Part (\d)', t):
                part = int(re.match(r'Part (\d)', t).group(1)); cur = None; continue
            if part == 2 and s in ('Heading3', 'Heading4', 'PGFurtherSubdivision') and t:
                cur = [t, []]; sections.append(cur); continue
        if cur is not None: cur[1].append(el)
    def cells(row): return [text(c).strip() for c in row.findall(q('tc'))]
    off, off_bad = 0, []
    for title, els in sections:
        if not any(e.tag == q('p') and (pstyle(e) == 'PGOffSystemBox' or re.match(r'(?i)off-system\s*:', text(e).strip())) for e in els): continue
        off += 1; why = []
        h5 = [text(e).strip() for e in els if e.tag == q('p') and pstyle(e) == 'Heading5']
        procs = [e for e in els if e.tag == q('tbl') and e.findall(q('tr')) and cells(e.findall(q('tr'))[0])[:2] == ['Action', 'Description']]
        rows = [r for tb in procs for r in tb.findall(q('tr'))]
        if any(cells(r)[:1] == ['Activity summary'] for r in rows): why.append('an Activity summary row')
        if any(h in ('Summary', 'Task Overview') for h in h5): why.append('a summary section')
        if any(e.tag == q('p') and text(e).strip().upper().startswith('TEMPLATE:') for e in els): why.append('a separate template box')
        numbered = any(r.findall(q('tc')) and r.findall(q('tc'))[0].find('.//' + q('numPr')) is not None for r in rows)
        if not numbered and 'Topic Overview' not in h5: why.append('no numbered steps')
        if why: off_bad.append('%s (%s)' % (title[:45], ', '.join(why)))
    if off_bad: add('FAIL', 'Off-system topics (3.8)', '%d of %d not written as procedures: %s' % (len(off_bad), off, '; '.join(off_bad[:3])), 'Procedure table: PROCESS START with Responsibility, numbered steps, the file linked in its step, STEP COMPLETE with Continue to.')
    else: add('PASS', 'Off-system topics (3.8)', '%d off-system topic%s, each written as a procedure.' % (off, '' if off == 1 else 's') if off else 'No off-system topics.')

    # Topic Overview (3.9): every row ends with an Output line
    tov_rows, tov_bad, h5 = 0, [], ''
    for el in g.body:
        if el.tag == q('p') and pstyle(el) == 'Heading5': h5 = text(el).strip(); continue
        if el.tag == q('p') and text(el).strip() and pstyle(el) not in ('PGBodyText',): h5 = h5 if pstyle(el) == '' else ''
        if el.tag != q('tbl') or h5 != 'Topic Overview': continue
        rows = el.findall(q('tr'))
        if not rows or [text(c).strip() for c in rows[0].findall(q('tc'))][:2] != ['Step', 'Description']: continue
        for r in rows[1:]:
            cs = r.findall(q('tc'))
            if len(cs) < 2 or not text(cs[0]).strip(): continue
            tov_rows += 1
            if not any(re.match(r'Output\s*:', text(p).strip()) for p in cs[1].iter(q('p'))): tov_bad.append(text(cs[0]).strip()[:40])
        h5 = ''
    if not tov_rows: add('PASS', 'Topic Overview (3.9)', 'No Topic Overview tables.')
    elif tov_bad: add('FAIL' if final else 'WARN', 'Topic Overview (3.9)', '%d of %d rows without an Output line: %s' % (len(tov_bad), tov_rows, '; '.join(tov_bad[:3])), 'Say what the user does in the subtopic, in order, then add a line Output: what it produces.')
    else: add('PASS', 'Topic Overview (3.9)', '%d rows, each with an Output line.' % tov_rows)

    # People's names (4.1)
    names = set()
    for f in ('stakeholders/PG_Stakeholder_Register.json',):
        try:
            for p in json.load(open(os.path.join(ROOT, 'standards', f)))['people']: names.add(p['name'])
        except Exception: pass
    hits = sorted(n for n in names if re.search(r'\b%s\b' % re.escape(n), body))
    add('FAIL' if hits else 'PASS', "People's names (4.1)", ', '.join(hits) if hits else 'No registered name in reader-facing text.', 'Name the role instead (stakeholder register).' if hits else '')

    # Security roles and support (4.2)
    sec = sorted({m.group(0) for m in re.finditer(r'(?i)\b(security role|security group|user group)s?\b', body)})
    add('FAIL' if sec else 'PASS', 'Security roles (4.2)', ', '.join(sec) if sec else 'No security role or user group named.', 'Name the role responsible; access: the manager requests the D365 profile.' if sec else '')
    if re.search(r'(?i)BAU Support', body) and not re.search(r'(?i)issue form|D365 support ticket', body):
        add('WARN', 'Support route (4.2)', 'BAU Support team named without the support route.', 'Say: raise a D365 support ticket with the BAU Support team (D-130).')

    # Favorites (4.3)
    fav = [l.strip()[:80] for l in reader if re.search(r'(?i)(from|in|via) (your )?favou?rites', l)]
    own = re.search(r'Getting Started', g.name)
    if fav and not own: add('FAIL', 'Favorites reminders (4.3)', fav[0], 'Remove the reminder; give the navigation path only.')
    else: add('PASS', 'Favorites reminders (4.3)', 'None outside the Getting Started guide.')

    # Notes to the author and comments (6.2, 6.3, 9.1)
    notes = [p for p in paras if pstyle(p) in ACTION_STYLES]
    phrases = [r for r in g.body.iter(q('r')) if g.char_action(r) and text(r).strip()]
    ncom = len(g.comments.findall(q('comment'))) if g.comments is not None else 0
    if final:
        add('FAIL' if notes or phrases else 'PASS', 'Notes to the author (9.1)', '%d notes, %d phrases' % (len(notes), len(phrases)), 'Resolve and remove every note, closing its item.' if notes or phrases else '')
        add('FAIL' if ncom else 'PASS', 'Review comments (9.1)', '%d comments' % ncom, 'Resolve and remove every comment.' if ncom else '')
    else:
        add('PASS', 'Notes to the author (6.2)', '%d notes, %d phrases; each keeps its comment and item.' % (len(notes), len(phrases)))
        add('PASS' if ncom else 'WARN', 'Review comments (6.3)', '%d comments; compare with the open items in the register.' % ncom)

    # Template prompts left (9.1)
    prompts = sorted({m.group(0) for m in re.finditer(r'\[(?:[A-Z][a-z]+(?: [A-Za-z/]+){0,6}|Process Name|Role [A-Z])\]', body)})
    if prompts: add('FAIL' if final else 'WARN', 'Template prompts (9.1)', ', '.join(prompts[:5]), 'Replace or remove every bracketed prompt.')
    else: add('PASS', 'Template prompts (9.1)', 'None left.')

    # Links (3.5)
    try:
        import pg_links
        s = pg_links.summary(g.path)
        miss = s.get('pgMissing', 0)
        add('FAIL' if miss else 'PASS', 'Links to other guides (3.5)', '%d references to other guides, %d without a Training Hub link.' % (s.get('pgRefs', 0), miss), 'Run tools/pg_links.py --fix, or raise an item for the PG owner.' if miss else '')
    except Exception as e:
        add('WARN', 'Links to other guides (3.5)', 'pg_links.py could not run: %s' % e, 'Run tools/pg_links.py by hand.')
    linked = set()
    for h in g.body.iter(q('hyperlink')):
        if h.get('{%s}id' % R): linked.add(re.sub(r'\s+', ' ', text(h).replace('\xa0', ' ')).strip())
    # The support form is 'Raise a D365 support ticket' from template release 2.4 (D-130); guides built earlier say 'D365 issue form'.
    need = [('D365 issue form', 'Raise a D365 support ticket'), ('Atlas D365 User Support Hub',), ('AVA - Atlas Virtual Assistant',), ('Procedure Guides',), ('Atlas Training Hub',)]
    gone = [k[0] for k in need if not any(any(a in l for a in k) for l in linked)]
    add('FAIL' if gone else 'PASS', 'Additional Resources (3.5)', ('Missing links: ' + ', '.join(gone)) if gone else 'All five template links present.', 'Keep the template\'s Additional Resources links.' if gone else '')
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('docx'); ap.add_argument('--level', choices=('draft', 'final'), default='draft'); ap.add_argument('--json', action='store_true')
    a = ap.parse_args()
    res = checks(Guide(a.docx), a.level)
    if a.json: print(json.dumps({'file': os.path.basename(a.docx), 'level': a.level, 'results': res}, indent=1)); return
    print('%s  (%s level)' % (os.path.basename(a.docx), a.level))
    for r in res:
        print('%-4s  %-34s %s%s' % (r['status'], r['check'], r['detail'], ('  ->  ' + r['fix']) if r['fix'] else ''))
    n = {k: sum(r['status'] == k for r in res) for k in ('PASS', 'WARN', 'FAIL')}
    print('\n%d pass, %d warn, %d fail' % (n['PASS'], n['WARN'], n['FAIL']))
    sys.exit(1 if n['FAIL'] else 0)


if __name__ == '__main__':
    main()
