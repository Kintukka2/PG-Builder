"""Move a guide's Word file up one minor version and update every link to it (PG-Rules 5.5, D-092).

  python3 tools/pg_bump.py "streams/o2c/220-customer-payments/CLAUDE-220-Customer Payments PG v3.1.docx"
  python3 tools/pg_bump.py "<guide>.docx" --to 4.0      a set version instead of the next minor one
  python3 tools/pg_bump.py "<guide>.docx" --dry-run

Renames the file with git mv (or a plain rename outside git), then rewrites every Markdown, JSON and
HTML file in the repository that names the old file, in plain or URL-encoded form. A file without
the CLAUDE- prefix gets it (rule 5.3). Prints the new path and the files it changed.

The version history row, the register's "Versions of the guide" section and the board card are
not changed here: /apply-answers does those in the same change.
"""
import argparse, json, os, re, subprocess, sys
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {'.git', 'archive', '__pycache__', 'node_modules'}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('docx')
    ap.add_argument('--to', help='the new version, for example 4.0')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()

    path = os.path.abspath(a.docx)
    folder, old = os.path.split(path)
    m = re.fullmatch(r'(?:CLAUDE-)?(.+ PG v)(\d+)\.(\d+)\.docx', old)
    if not m or not os.path.isfile(path):
        sys.exit('Not a guide Word file named "<code>-<Title> PG v<x.y>.docx": %s' % old)
    new_version = a.to or '%s.%d' % (m.group(2), int(m.group(3)) + 1)
    if not re.fullmatch(r'\d+\.\d+', new_version):
        sys.exit('Version must look like 3.2: %r' % new_version)
    new = 'CLAUDE-%s%s.docx' % (m.group(1), new_version)
    if os.path.exists(os.path.join(folder, new)):
        sys.exit('Already exists: %s' % new)

    pairs = [(old, new), (quote(old), quote(new)), (old.replace(' ', '%20'), new.replace(' ', '%20'))]
    changed = []
    for d, dirs, files in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in SKIP]
        for f in files:
            if not f.endswith(('.md', '.json', '.html')):
                continue
            p = os.path.join(d, f)
            with open(p, encoding='utf-8', newline='') as fh:
                text = fh.read()
            upd = text
            for o, n in pairs:
                upd = upd.replace(o, n)
            if upd != text:
                changed.append(os.path.relpath(p, ROOT))
                if not a.dry_run:
                    with open(p, 'w', encoding='utf-8', newline='') as fh:
                        fh.write(upd)
    if not a.dry_run:
        inside = subprocess.run(['git', '-C', folder, 'ls-files', '--error-unmatch', old], capture_output=True).returncode == 0
        if inside:
            subprocess.run(['git', '-C', folder, 'mv', old, new], check=True)
        else:
            os.rename(path, os.path.join(folder, new))
    print(json.dumps({'old': old, 'new': os.path.join(folder, new), 'version': new_version, 'links_updated': changed}, indent=1))


if __name__ == '__main__':
    main()
