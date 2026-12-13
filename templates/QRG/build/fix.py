"""Finish the QRG masters after build.js (D-128): wrap the header tables in page-anchored navy shapes.

  python3 templates/QRG/build/fix.py <master.docx> [<master.docx> ...]

The table holding QRG Sidebar styles becomes the page 1 sidebar (3400 x page height, DXA); any other header
table becomes the later-page band (page width x 1000). A file whose name contains "Landscape" is A4 landscape.
"""
import sys,zipfile,re,os
NS=('xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape" '
    'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
    'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"')
def shape(inner,w,h,docid,name):
    cx,cy=w*635,h*635
    return ('<w:p><w:pPr><w:spacing w:after="0"/></w:pPr><w:r><w:drawing>'
     f'<wp:anchor distT="0" distB="0" distL="0" distR="0" simplePos="0" relativeHeight="{251658240+docid}" behindDoc="1" locked="1" layoutInCell="1" allowOverlap="1">'
     '<wp:simplePos x="0" y="0"/><wp:positionH relativeFrom="page"><wp:posOffset>0</wp:posOffset></wp:positionH>'
     '<wp:positionV relativeFrom="page"><wp:posOffset>0</wp:posOffset></wp:positionV>'
     f'<wp:extent cx="{cx}" cy="{cy}"/><wp:effectExtent l="0" t="0" r="0" b="0"/><wp:wrapNone/>'
     f'<wp:docPr id="{docid}" name="{name}"/><wp:cNvGraphicFramePr/>'
     '<a:graphic><a:graphicData uri="http://schemas.microsoft.com/office/word/2010/wordprocessingShape"><wps:wsp><wps:cNvSpPr txBox="1"/>'
     f'<wps:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
     '<a:solidFill><a:srgbClr val="1D1765"/></a:solidFill><a:ln><a:noFill/></a:ln></wps:spPr>'
     f'<wps:txbx><w:txbxContent>{inner}<w:p><w:pPr><w:spacing w:after="0"/><w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p></w:txbxContent></wps:txbx>'
     '<wps:bodyPr rot="0" vert="horz" wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" anchor="t" anchorCtr="0"><a:noAutofit/></wps:bodyPr>'
     '</wps:wsp></a:graphicData></a:graphic></wp:anchor></w:drawing></w:r></w:p>')
for f in sys.argv[1:]:
    land='Landscape' in f
    pageW,pageH=(16838,11906) if land else (11906,16838)
    zin=zipfile.ZipFile(f); tmp=f+'.tmp'; zout=zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED); n=0
    for it in zin.infolist():
        if it.filename.endswith('/'): continue
        data=zin.read(it.filename)
        if it.filename.endswith('.xml') and it.filename.startswith('word/'):
            s=data.decode()
            s=re.sub(r'<w:highlightCs [^>]*/>','',s)
            # A line height with no rule is read as exact by some readers, clipping pictures and wrapped titles: say auto.
            s=re.sub(r'<w:spacing((?:(?!w:lineRule)[^>])*?w:line="\d+"(?:(?!w:lineRule)[^>])*?)/>',r'<w:spacing\1 w:lineRule="auto"/>',s)
            if it.filename.startswith('word/header') and '<w:tbl>' in s:
                a=s.index('<w:tbl>'); b=s.index('</w:tbl>',s.rindex('<w:tbl>') if s.count('<w:tbl>')==1 else a)+8
                # outermost table: find matching end
                depth=0
                for m in re.finditer(r'<(/?)w:tbl>',s[a:]):
                    depth+=-1 if m.group(1) else 1
                    if depth==0: b=a+m.end(); break
                tbl=s[a:b]
                if 'QRGSidebarLabel' in tbl: w,h,name=3400,pageH,'QRG Sidebar'
                else: w,h,name=pageW,1000,'QRG Band'
                s=s[:a]+shape(tbl,w,h,900+n,name)+s[b:]; n+=1
                if 'xmlns:wps=' not in s[:2000]: s=s.replace('<w:hdr ','<w:hdr '+NS+' ',1)
                for pre,uri in [('wp','http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'),('a','http://schemas.openxmlformats.org/drawingml/2006/main')]:
                    if f'xmlns:{pre}=' not in s[:3000]: s=s.replace('<w:hdr ',f'<w:hdr xmlns:{pre}="{uri}" ',1)
            data=s.encode()
        zout.writestr(it,data)
    zout.close(); zin.close(); os.replace(tmp,f); print(f,'shapes',n)
