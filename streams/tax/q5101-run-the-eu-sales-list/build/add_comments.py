"""comments.py <docx> <json: [[action_text, comment_text], ...]>  -- add Claude review comments anchored on ACTION runs."""
import sys, json, os, re, shutil, subprocess, tempfile, zipfile
docx, items = sys.argv[1], json.load(open(sys.argv[2]))
work = tempfile.mkdtemp()
with zipfile.ZipFile(docx) as z: z.extractall(work)
for i, (_, text) in enumerate(items):
    subprocess.run(['python3', '/mnt/skills/public/docx/scripts/comment.py', work, text, '--id', str(i), '--author', 'Claude', '--initials', 'C'], check=True,
                   cwd='/mnt/skills/public/docx/scripts')
p = os.path.join(work, 'word', 'document.xml'); s = open(p, encoding='utf-8').read()
for i, (anchor, _) in enumerate(items):
    m = re.search(r'<w:r>(?:(?!<w:r>).)*?<w:t[^>]*>' + re.escape(anchor) + r'</w:t></w:r>', s, re.S)
    assert m, anchor
    run = m.group(0)
    s = s[:m.start()] + '<w:commentRangeStart w:id="%d"/>' % i + run + '<w:commentRangeEnd w:id="%d"/><w:r><w:rPr><w:rStyle w:val="CommentReference"/></w:rPr><w:commentReference w:id="%d"/></w:r>' % (i, i) + s[m.end():]
open(p, 'w', encoding='utf-8').write(s)
os.remove(docx)
files = ['[Content_Types].xml'] + sorted(os.path.relpath(os.path.join(r, f), work) for r, _, fs in os.walk(work) for f in fs if os.path.relpath(os.path.join(r, f), work) != '[Content_Types].xml')
with zipfile.ZipFile(docx, 'w', zipfile.ZIP_DEFLATED) as z:
    for f in files: z.write(os.path.join(work, f), f)
shutil.rmtree(work); print('comments added:', len(items))
