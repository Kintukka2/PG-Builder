"""Create a new guide's folder from the master template (PG-Rules 2.2, 5.1, 5.3; D-114).

  python3 tools/pg_new.py --stream o2c --code 222 --title "Customer Refunds"
  python3 tools/pg_new.py --stream general --code TBC --title "D365 Finance Basics"
  python3 tools/pg_new.py ... --version 0.1 --ticket 16993 --owner "Ken Lee" --bpo "Christopher Clarke" --approver "Maria Pabalan"
  python3 tools/pg_new.py ... --root <dir>     build somewhere else (a scratch test); nothing in streams/ changes
  python3 tools/pg_new.py ... --dry-run        print what would be created

Creates streams/<stream>/<code>-<slug>/ (or <slug> while the code is TBC) holding:
  CLAUDE-<code>-<Title> PG v<x.y>.docx    a copy of the master template
  <code>-<Title>-Validation.md            the validation register, from templates/Validation-Register-TEMPLATE.md
  PG-<code>-<Title>-DRAFT.md              the Markdown preview, from templates/Preview-TEMPLATE.md
and prints the paths as JSON. It refuses to overwrite an existing folder. It does not touch the
numbering register (pg_number.py --record does) or the board (Claude does, in the same turn).
"""
import argparse, datetime, json, os, re, shutil, sys
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATES = os.path.join(ROOT, 'templates')
MASTER = os.path.join(TEMPLATES, 'PG_Word_Template-MASTER TEMPLATE.docx')


def hyphen(title):
    """Title words joined by hyphens, as register and preview names use: 'D365 F&O Getting Started' -> 'D365-FO-Getting-Started'."""
    return '-'.join(re.sub(r'[^A-Za-z0-9 ]', '', title).split())


def names(code, title, version):
    h = hyphen(title)
    stem = h if code == 'TBC' else '%s-%s' % (code, h)
    return {
        'folder': stem.lower(),
        'word': 'CLAUDE-%s-%s PG v%s.docx' % (code, title, version),
        'register': '%s-Validation.md' % stem,
        'preview': 'PG-%s-DRAFT.md' % stem,
    }


def fill(path, values):
    with open(path, encoding='utf-8') as f:
        text = f.read()
    for k, v in values.items():
        text = text.replace('{{%s}}' % k, v)
    left = sorted(set(re.findall(r'\{\{(\w+)\}\}', text)))
    if left:
        sys.exit('Unfilled placeholders in %s: %s' % (os.path.basename(path), ', '.join(left)))
    return text


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--stream', required=True, help='stream folder under streams/, for example o2c, r2r, p2p, general')
    ap.add_argument('--code', required=True, help='the guide code, an O-number, or TBC')
    ap.add_argument('--title', required=True)
    ap.add_argument('--version', default='0.1')
    ap.add_argument('--prefix', help='register item prefix (default G<code>, or the title initials while TBC)')
    ap.add_argument('--ticket', default='TBC')
    ap.add_argument('--owner', default='TBC', help='the PG owner')
    ap.add_argument('--bpo', default='TBC')
    ap.add_argument('--approver', default='TBC')
    ap.add_argument('--sme', default='TBC')
    ap.add_argument('--root', help='folder to build in instead of streams/ (for a scratch test)')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()

    code = a.code.strip().upper() if a.code.strip().upper().startswith(('O-', 'TBC')) else a.code.strip()
    if not re.fullmatch(r'\d{3}|O-\d{4}|TBC', code):
        sys.exit('Code must be three digits, O-NNNN or TBC: %r' % a.code)
    if not re.fullmatch(r'\d+\.\d+', a.version):
        sys.exit('Version must look like 0.1: %r' % a.version)
    title = ' '.join(a.title.split())
    n = names(code, title, a.version)
    base = a.root or os.path.join(ROOT, 'streams')
    folder = os.path.join(base, a.stream.lower(), n['folder'])
    prefix = a.prefix or ('G%s' % code.replace('O-', 'O') if code != 'TBC' else ''.join(w[0] for w in hyphen(title).split('-') if w[0].isalpha()).upper()[:4])
    today = datetime.date.today()
    values = {
        'TITLE': title, 'CODE': code, 'VERSION': a.version, 'STREAM': a.stream.upper(),
        'WORD': n['word'], 'WORD_URL': quote(n['word']), 'PREVIEW': n['preview'], 'REGISTER': n['register'],
        'TICKET': a.ticket, 'OWNER': a.owner, 'BPO': a.bpo, 'APPROVER': a.approver, 'SME': a.sme,
        'PREFIX': prefix, 'DATE': today.isoformat(), 'MONTH': today.strftime('%B %Y'),
    }
    out = {'folder': folder, 'word': os.path.join(folder, n['word']), 'register': os.path.join(folder, n['register']),
           'preview': os.path.join(folder, n['preview']), 'prefix': prefix}
    if a.dry_run:
        print(json.dumps(out, indent=1)); return
    if os.path.exists(folder):
        sys.exit('Folder already exists: %s' % folder)
    if not os.path.isdir(os.path.join(base, a.stream.lower())):
        print('Note: new stream folder %s (add its README and Decisions.md)' % a.stream.lower(), file=sys.stderr)
    os.makedirs(folder)
    shutil.copyfile(MASTER, out['word'])
    for key, tpl in (('register', 'Validation-Register-TEMPLATE.md'), ('preview', 'Preview-TEMPLATE.md')):
        with open(out[key], 'w', encoding='utf-8') as f:
            f.write(fill(os.path.join(TEMPLATES, tpl), values))
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
