"""Turn the PG Rules into the data the board's PG Rules tab shows (D-068, D-109).

  python3 tools/board_rules.py                 print the JSON
  python3 tools/board_rules.py --out rules.json

Reads standards/rules/PG-Rules.md and writes one JSON document: the version, the introduction and one
entry per section (## heading), each a list of blocks (rule, paragraph, list, checklist, table, code).
Inline Markdown (bold, italic, code, links) stays in the text; links to repository files become
GitHub links, and links to a section stay as #anchors. Claude saves it to the board's meta/rules
whenever PG-Rules.md changes, so the tab always shows the current rules without a page change.
"""
import argparse, datetime, json, os, posixpath, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RULES = os.path.join(ROOT, 'standards', 'rules', 'PG-Rules.md')
REPO = 'https://github.com/Kintukka2/PG-Builder/blob/main/'


def slug(text):
    """GitHub's heading anchors: lower case, punctuation dropped, spaces to hyphens."""
    return re.sub(r'\s', '-', re.sub(r'[^\w\- ]', '', text.lower()).strip())


def fix_links(text):
    def repl(m):
        label, href = m.group(1), m.group(2)
        if href.startswith(('http://', 'https://', '#')):
            return '[%s](%s)' % (label, href)
        path = posixpath.normpath(posixpath.join('standards/rules', href.split('#')[0]))
        frag = '#' + href.split('#', 1)[1] if '#' in href else ''
        return '[%s](%s%s%s)' % (label, REPO, path, frag)
    return re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', repl, text)


def cells(line):
    return [c.strip().replace('\\|', '|') for c in re.split(r'(?<!\\)\|', line.strip().strip('|'))]


def blocks(lines):
    out, i = [], 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip() or line.strip() == '---':
            i += 1; continue
        if line.startswith('```'):
            j = i + 1; code = []
            while j < len(lines) and not lines[j].startswith('```'):
                code.append(lines[j].rstrip('\n')); j += 1
            out.append({'type': 'code', 'text': '\n'.join(code)}); i = j + 1; continue
        if line.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                if not re.match(r'^\|[\s\-:|]+\|$', lines[i].strip()):
                    rows.append([fix_links(c) for c in cells(lines[i])])
                i += 1
            out.append({'type': 'table', 'head': rows[0], 'rows': rows[1:]}); continue
        if re.match(r'^- \[[ x]\] ', line):
            items = []
            while i < len(lines) and re.match(r'^- \[[ x]\] ', lines[i]):
                items.append(fix_links(lines[i][6:].strip())); i += 1
            out.append({'type': 'checklist', 'items': items}); continue
        if line.startswith('- '):
            items = []
            while i < len(lines) and lines[i].startswith('- '):
                items.append(fix_links(lines[i][2:].strip())); i += 1
            out.append({'type': 'list', 'items': items}); continue
        text = line.strip()
        m = re.match(r'^\*\*(\d+\.\d+) (.+?)\*\*\s*(.*)$', text)
        if m:
            rest = m.group(3)
            d = re.match(r'^\(((?:D-\d{3}(?:, )?)+)\)\.?\s*', rest)
            out.append({'type': 'rule', 'n': m.group(1), 'title': m.group(2).rstrip('.'), 'id': 'rule-' + m.group(1).replace('.', '-'),
                        'decisions': d.group(1).split(', ') if d else [], 'text': fix_links(rest[d.end():] if d else rest)})
        else:
            out.append({'type': 'p', 'text': fix_links(text)})
        i += 1
    return out


def build():
    with open(RULES, encoding='utf-8') as f:
        lines = f.read().split('\n')
    version = ''
    for line in lines:
        m = re.match(r'^\| Version \| ([\d.]+)', line)
        if m: version = m.group(1); break
    first = next(i for i, l in enumerate(lines) if l.startswith('## '))
    intro = [l.replace('this file governs', 'these rules govern').replace('this file', 'these rules') for l in lines[1:first] if l.strip() and not l.startswith('|') and not l.startswith('**Contents:**') and l.strip() != '---']
    sections, cur = [], None
    for line in lines[first:]:
        if line.startswith('## '):
            title = line[3:].strip()
            m = re.match(r'^(\d+)\. (.+)$', title)
            cur = {'id': slug(title), 'n': m.group(1) if m else '', 'title': m.group(2) if m else title, 'lines': []}
            sections.append(cur)
        elif cur is not None:
            cur['lines'].append(line)
    for s in sections:
        s['blocks'] = blocks(s.pop('lines'))
        s['rules'] = sum(1 for b in s['blocks'] if b['type'] == 'rule')
    return {
        'source': 'standards/rules/PG-Rules.md',
        'url': REPO + 'standards/rules/PG-Rules.md',
        'version': version,
        'generatedAt': datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat(),
        'intro': [fix_links(l.strip()) for l in intro],
        'sections': sections,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--out', help='write the JSON here instead of printing it')
    a = ap.parse_args()
    data = json.dumps(build(), indent=1, ensure_ascii=False)
    if a.out:
        with open(a.out, 'w', encoding='utf-8') as f:
            f.write(data + '\n')
        print(a.out)
    else:
        print(data)


if __name__ == '__main__':
    main()
