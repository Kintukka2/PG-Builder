# Adds one review comment per open item, anchored round its ACTION run. Usage: addcomments.py <docx> <ID>=<text> ...
import sys, subprocess, zipfile, shutil, os, re, tempfile
docx = sys.argv[1]; pairs = [a.split('=', 1) for a in sys.argv[2:]]
SK = '/mnt/skills/public/docx/scripts'
for i, (iid, text) in enumerate(pairs):
    subprocess.run([sys.executable, f'{SK}/comment.py', docx, text, '--id', str(i), '--author', 'Claude', '--initials', 'C', '-o', docx], check=True, cwd=SK, capture_output=True)
tmp = tempfile.mkdtemp()
with zipfile.ZipFile(docx) as z: z.extractall(tmp); names = z.namelist()
p = os.path.join(tmp, 'word/document.xml'); x = open(p, encoding='utf-8').read()
for i, (iid, _) in enumerate(pairs):
    m = re.search(r'<w:r>(?:(?!<w:r>).)*?ACTIONREVIEWREQUIREMENTChar(?:(?!</w:r>).)*?item ' + re.escape(iid) + r'\]</w:t></w:r>', x, re.S)
    assert m, iid
    run = m.group(0)
    x = x.replace(run, f'<w:commentRangeStart w:id="{i}"/>{run}<w:commentRangeEnd w:id="{i}"/><w:r><w:rPr><w:rStyle w:val="CommentReference"/></w:rPr><w:commentReference w:id="{i}"/></w:r>', 1)
open(p, 'w', encoding='utf-8').write(x)
os.remove(docx)
with zipfile.ZipFile(docx, 'w', zipfile.ZIP_DEFLATED) as z:
    for n in names: z.write(os.path.join(tmp, n), n)
shutil.rmtree(tmp); print('anchored', [a for a, _ in pairs])
