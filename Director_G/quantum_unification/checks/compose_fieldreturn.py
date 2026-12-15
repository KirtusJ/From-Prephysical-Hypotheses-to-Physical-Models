"""Typeset the working study. Needs Tectonic, ReportLab and PyMuPDF.
Usage from the directory containing FieldReturn.tex:
  python -IBO -X utf8 checks/compose_fieldreturn.py
No host-specific fonts or pre-existing auxiliary files are assumed.
"""
import sys, os, tempfile, io, re, collections, argparse, subprocess as sp
from pathlib import Path
import pymupdf as fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
root=Path(__file__).resolve().parents[1]
title="Can a field mediate a gate and return intact?"
name='Q11B - '+title[:-1]+'.pdf'
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def cover():
    buf=io.BytesIO()
    c=canvas.Canvas(buf,pagesize=(612,792),pageCompression=1,invariant=1)
    ink='#162B41'
    slate='#475A71'
    hair='#ACBEBB'
    green='#07685C'
    def text(x,y,s,font='Helvetica',size=11,tone=ink,right=False,limit=None):
        w=stringWidth(s,font,size)
        need(w<=(limit or (x-55 if right else 557-x)),(s,w))
        c.setFillColor(HexColor(tone))
        c.setFont(font,size)
        (c.drawRightString if right else c.drawString)(x,792-y,s)
    def line(x,y,a,z,tone=hair,width=.65):
        c.setLineWidth(width)
        c.setStrokeColor(HexColor(tone))
        c.line(x,792-y,a,792-z)
    def dot(x,y,tone=ink,r=3):
        c.setFillColor(HexColor(tone))
        c.circle(x,792-y,r,stroke=0,fill=1)
    text(63,61,'FROM PREPHYSICAL HYPOTHESES TO PHYSICAL MODELS','Helvetica-Bold',9.25,green)
    text(549,61,'Q11B    /    WORKING STUDY','Helvetica-Bold',9.25,slate,True)
    line(63,77,549,77)
    text(61,143,'Can a field mediate a gate','Times-Bold',37)
    text(61,186,'and return intact?','Times-Bold',37)
    text(63,222,'Six contacts, an unknown interaction strength and a clock test','Helvetica',13.2,slate)
    warm='#A13D24'
    text(63,268,'SIX STEPS IN THE DISPLACEMENT PLANE','Helvetica-Bold',10.05,green)
    text(549,268,'Theorem 1','Helvetica',10.4,slate,True)
    line(63,281,549,281)
    def arrow(x,y,dx,dy,tone):
        a,b=x+.55*dx,y+.55*dy
        L=(dx*dx+dy*dy)**.5
        line(x,y,x+dx,y+dy,tone,1.85)
        for sign in (1,-1):
            line(a,b,a-(6*dx+sign*3*dy)/L,b-(6*dy-sign*3*dx)/L,tone,1.7)
    line(298,307,298,554,hair,.65)
    text(72,320,'Common force','Helvetica-Bold',12,ink)
    text(321,320,'Signed force','Helvetica-Bold',12,ink)
    for k,base in enumerate((122,365)):
        a=101 if not k else 72
        H=77
        y=472 if not k else 435
        line(base-22,y,base+(k+1)*a+22,y,hair,.55)
        line(base,y+(k*H)+21,base,y-H-21,hair,.55)
        if not k:
            for X,Y,DX,DY,j in [(0,0,1,0,1),(1,0,-1,0,2),(0,0,0,1,3),(0,1,1,0,4),(1,1,-1,0,5),(0,1,0,-1,6)]:
                x0=base+X*a-3.8*DY
                y0=y-Y*H+3.8*DX
                arrow(x0,y0,DX*a,-DY*H,green if j<=3 else warm)
                text(x0+DX*a*.5-3-11*DY,y0-DY*H*.5+11*DX+3,str(j),'Helvetica',10.6,slate)
            for x0 in (base,base+a):
                for y0 in (y,y-H):dot(x0,y0,ink,3.2)
        else:
            for sign,tone in [(1,green),(-1,warm)]:
                for X,Y,DX,DY in [(2,0,0,1),(2,1,-1,0),(1,1,-1,0),(0,1,0,-1)]:
                    arrow(base+X*a,y-sign*Y*H,a*DX,-sign*H*DY,tone)
                for X in (0,1,2):dot(base+X*a,y-sign*H,tone,2.85)
            for X in (0,1):arrow(base+X*a,y,a,0,ink)
            for X in (0,1,2):dot(base+X*a,y,ink,3)
            text(base+24,y-36,'Equal signs','Helvetica-Bold',11,green)
            text(base+18,y+43,'Opposite signs','Helvetica-Bold',11,warm)
        text(base-21,y+19,'0','Helvetica',10.5,slate)
    text(72,554,'Each segment is retraced.','Helvetica',11,slate)
    text(321,554,'The area changes sign.','Helvetica',11,slate)
    line(63,579,549,579)
    text(63,610,'Both paths close, so the oscillators have no record of the qubit signs.','Times-Roman',13.1)
    text(63,630,'The enclosed area still supplies a phase. The two axes are the real and','Times-Roman',13.1)
    text(63,650,'imaginary displacement coefficients in units of a single contact.','Times-Roman',13.1)
    text(63,681,'The diagram uses perpendicular phases and exact free-rotation cancellation.','Helvetica-Bold',10.6,ink)
    line(63,704,549,704)
    text(63,725,'Kirtus Justus, program director     /     OpenAI Codex, analysis and verification','Helvetica',9.8,slate)
    text(549,725,'15 December 2026','Helvetica',9.8,slate,True)
    c.showPage()
    c.save()
    return buf.getvalue()
def checkdoc(pdf):
    links=collections.Counter()
    for i,p in enumerate(pdf):
        txt=p.get_text()
        need('??' not in txt and '\ufffd' not in txt,('bad text',i+1))
        need(len(txt)>310,('short page',i+1))
        need(abs(p.rect.width-612)<1 and abs(p.rect.height-792)<1,('page format',i))
        if i:need(str(i+1) in txt.splitlines()[-4:],('page label',i+1,txt.splitlines()[-4:]))
        for a in p.get_links():
            if a['kind']==fitz.LINK_URI:
                need(a['uri'].startswith('https://'),'URI')
                links[a['uri']]+=1
            else:
                need(a['kind'] in (fitz.LINK_GOTO,fitz.LINK_NAMED) and 0<=a['page']<len(pdf),('unresolved',a))
                links[a['page']]+=1
    return links
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',type=Path,default=root/'output/pdf'/name)
    ap.add_argument('--from-body',type=Path,help='precompiled local body for layout checks only')
    args=ap.parse_args()
    with tempfile.TemporaryDirectory() as t:
        d=Path(t)
        if not args.from_body:
            env=dict(os.environ,SOURCE_DATE_EPOCH='1797292800')
            if sys.platform=="win32" and "FONTCONFIG_FILE" not in env:
                config=d/'fonts.conf'
                config.write_text('<?xml version="1.0"?><fontconfig><cachedir prefix="relative">cache</cachedir></fontconfig>',encoding='utf-8')
                env["FONTCONFIG_FILE"]=str(config)
            r=sp.run(['tectonic','--keep-logs','--outdir',t,'FieldReturn.tex'],cwd=root,
                     env=env,capture_output=True,timeout=240)
            need(r.returncode==0,(r.stdout+r.stderr).decode(errors='replace')[-800:])
            log=(d/'FieldReturn.log').read_text(encoding='utf-8',errors='replace')
            warnings=[s for s in log.splitlines() if re.search('Warning:|Underfull|Overfull|Missing character|undefined reference',s)]
            need(not warnings,warnings[:10])
            print('Typesetter diagnostics', [s for s in r.stderr.decode(errors='replace').splitlines() if 'error:' in s.lower() or 'warning:' in s.lower()][:3])
        doc=fitz.open(stream=(args.from_body or d/'FieldReturn.pdf').read_bytes(),filetype='pdf')
        toc=doc.get_toc()
        expected=collections.Counter()
        for p in doc:
            for link in p.get_links():
                key=link['uri'] if link['kind']==fitz.LINK_URI else link['page']+1
                expected[key]+=1
        first=fitz.open(stream=cover(),filetype='pdf')
        doc.insert_pdf(first,start_at=0)
        doc.set_toc([[1,'Cover',1]]+[[l,n,i+1] for l,n,i in toc])
        doc.set_metadata({'title':title,'author':'OpenAI Codex, working research supplement',
            'subject':'Quantum controls, coordinate coherence and a field return test. Research program directed by Kirtus Justus.',
            'creator':'ReportLab and Tectonic','creationDate':"D:20261215000000+00'00'"})
        data=doc.tobytes(garbage=3,deflate=True,no_new_id=True)
        final=fitz.open(stream=data,filetype='pdf')
        observed=checkdoc(final)
        need(expected==observed,('link shift',expected-observed,observed-expected))
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_bytes(data)
        print('PASS',len(final),'pages',sum(observed.values()),'links',len(toc)+1,'bookmarks')
if __name__=='__main__':main()
