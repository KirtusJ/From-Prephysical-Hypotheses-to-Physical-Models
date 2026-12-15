"""Build the split assessment and check its layout in a temporary folder."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,os,sys,re,hashlib,argparse,shutil
import pymupdf as fitz
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor as color
root=Path(__file__).resolve().parent
def graphic(path):
    c=Canvas(str(path),pagesize=(468,167),invariant=1)
    navy=color("#162B41")
    jade=color("#03685C")
    rust=color("#AB4822")
    fine=color("#d1dedb")
    c.setFillColor(color("#F6F9F8"))
    c.rect(0,0,468,167,stroke=0,fill=1)
    c.setLineWidth(.5)
    c.setStrokeColor(fine)
    c.line(234,8,234,159)
    for k,(a,b) in enumerate([((5,0),(0,5)),((3,4),(-4,3))]):
        c.saveState()
        c.translate(117+234*k,92)
        r=10
        for t in range(-5,6):
            c.setStrokeColor(color("#96a9ab") if not t else fine)
            c.setLineWidth(.65 if not t else .29)
            c.line(t*r,-54,t*r,54)
            c.line(-54,t*r,54,t*r)
        c.setStrokeColor(color("#8ba39c"))
        c.setLineWidth(.7)
        c.circle(0,0,50)
        for (x,y),ink in zip((a,b),(jade,rust)):
            c.setStrokeColor(ink)
            c.setFillColor(ink)
            c.setLineWidth(2)
            c.line(0,0,9.72*x,9.72*y)
            c.saveState()
            c.transform(x/5,y/5,-y/5,x/5,10*x,10*y)
            p=c.beginPath()
            p.moveTo(0,0)
            p.lineTo(-8,3.5)
            p.lineTo(-6,0)
            p.lineTo(-8,-3.5)
            p.close()
            c.drawPath(p,stroke=0,fill=1)
            c.restoreState()
            c.setFont("Helvetica-Bold",9.6)
            if y==5:c.drawCentredString(0,60,"(0, 5)")
            elif x>0:c.drawString(10*x+8,10*y+1 if y else -3,f"({x}, {y})")
            else:c.drawRightString(10*x-8,10*y+2,f"({x}, {y})")
        c.setFillColor(navy)
        c.circle(0,0,2,stroke=0,fill=1)
        c.setFont("Helvetica-Bold",10)
        c.drawCentredString(0,-77,"P     (5, 0)    (0, 5)" if k==0 else "Q     (3, 4)    (-4, 3)")
        c.restoreState()
    c.showPage()
    c.save()
def build(debug=False):
    with TemporaryDirectory() as tmp:
        d=Path(tmp)
        graphic(d/"Winding.pdf")
        src="Disposition.tex"
        shutil.copyfile(root/src,d/src)
        env=dict(os.environ,SOURCE_DATE_EPOCH='1797292800')
        if sys.platform=="win32" and "FONTCONFIG_FILE" not in env:
            config=d/'fonts.conf'
            config.write_text('<?xml version="1.0"?><fontconfig><cachedir prefix="relative">cache</cachedir></fontconfig>',encoding='utf-8')
            env['FONTCONFIG_FILE']=str(config)
        p=subprocess.run(["tectonic","--keep-logs",src],capture_output=True,env=env,cwd=d,timeout=300)
        if p.returncode:raise RuntimeError((p.stdout+p.stderr).decode(errors="replace")[-1450:])
        log=(d/'Disposition.log').read_text(encoding='utf-8',errors='replace')
        warnings=[s for s in log.splitlines() if re.search('Warning:|Underfull|Overfull|Missing character|undefined reference',s)]
        if warnings:print(warnings[:16])
        buf=(d/'Disposition.pdf').read_bytes()
    pdf=fitz.open(stream=buf,filetype='pdf')
    checks=[]
    targets=set()
    if len(pdf)!=12:checks.append('page count')
    if [q[2] for q in pdf.get_toc()]!=list(range(1,13)):checks.append('bookmarks')
    if debug:print('BOOKMARKS',[(t[:10],n)for _,t,n in pdf.get_toc()])
    for j,p in enumerate(pdf,1):
        blocks=[b for b in p.get_text("blocks") if b[1]>=68 and b[1]<732]
        if debug and blocks:print(j,len(p.get_text()),*[int(v) for v in [min(b[0] for b in blocks),max(b[2] for b in blocks),max(b[3] for b in blocks)]],blocks[0][4][:22].strip(),blocks[-1][4][-22:].strip())
        if any(b[0]<67 or b[2]>545 or b[3]>733 for b in blocks):checks.append((j,'text bounds'))
        for link in p.get_links():
            dest=link.get('uri','')
            if (not dest.startswith('https://') or ' ' in dest or '\\' in dest or 'COMMITID' in dest):checks.append((j,dest))
            targets.add(dest)
    if debug:print('Checks',checks[:10])
    if not debug and (warnings or checks):raise RuntimeError([warnings,checks])
    fn=root/('Disposition-check.pdf' if debug else 'Disposition.pdf')
    fn.write_bytes(buf)
    print(len(pdf),'pages',len(targets),'different targets',len(buf),hashlib.sha256(buf).hexdigest())
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--debug',action='store_true')
    build(parser.parse_args().debug)
