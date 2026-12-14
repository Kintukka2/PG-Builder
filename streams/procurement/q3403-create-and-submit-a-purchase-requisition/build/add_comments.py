"""Add review comments anchored round ACTION runs.
usage: python3 add_comments.py <docx> <json file: [[marker, text], ...]>
Each marker is text inside one ACTION run (e.g. 'item Q3403-01]')."""
import json, re, subprocess, sys, zipfile, os, shutil

docx, spec = sys.argv[1], json.load(open(sys.argv[2]))
COMMENT = '/mnt/skills/public/docx/scripts/comment.py'
for i, (marker, text) in enumerate(spec):
    subprocess.run([sys.executable, COMMENT, docx, text, '--id', str(i), '--author', 'Claude', '--initials', 'C'], check=True)

zin = zipfile.ZipFile(docx)
xml = zin.read('word/document.xml').decode('utf8')
for i, (marker, _) in enumerate(spec):
    # find the run <w:r>...</w:r> containing the marker
    pos = xml.find(marker)
    assert pos > 0, marker
    start = xml.rfind('<w:r>', 0, pos)
    start2 = xml.rfind('<w:r ', 0, pos)
    start = max(start, start2)
    end = xml.find('</w:r>', pos) + len('</w:r>')
    run = xml[start:end]
    assert 'ACTIONREVIEWREQUIREMENTChar' in run, run
    new = (f'<w:commentRangeStart w:id="{i}"/>' + run + f'<w:commentRangeEnd w:id="{i}"/>'
           f'<w:r><w:rPr><w:rStyle w:val="CommentReference"/></w:rPr><w:commentReference w:id="{i}"/></w:r>')
    xml = xml[:start] + new + xml[end:]
tmp = docx + '.tmp'
zout = zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED)
for it in zin.infolist():
    data = xml.encode('utf8') if it.filename == 'word/document.xml' else zin.read(it.filename)
    zout.writestr(it, data)
zout.close(); zin.close(); shutil.move(tmp, docx)
print('anchored', len(spec), 'comments')
