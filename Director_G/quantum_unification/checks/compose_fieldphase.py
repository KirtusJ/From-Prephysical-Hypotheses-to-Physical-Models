"""Typeset the working study. Needs Tectonic, ReportLab and PyMuPDF.
Usage from the directory containing FieldPhase.tex:
  python -IBO -X utf8 checks/compose_fieldphase.py
No host-specific fonts or pre-existing auxiliary files are assumed.
"""
import sys, os, tempfile, io, re, collections, argparse, subprocess as sp
from pathlib import Path
import pymupdf as fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
root=Path(__file__).resolve().parents[1]
title="What does a phase change cost in field energy?"
name='Q10C - '+title[:-1]+'.pdf'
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
    text(549,61,'Q10C    /    WORKING STUDY','Helvetica-Bold',9.25,slate,True)
    line(63,77,549,77)
    text(61,142,'What does a phase change','Times-Bold',36.7)
    text(61,185,'cost in field energy?','Times-Bold',36.7)
    text(63,221,'Sharp thresholds, large readings and the price of an accurate state','Helvetica',13,slate)
    warm='#A13D24'
    text(63,266,'AFTER A FOURTH-POWER PHASE','Helvetica-Bold',9.7,green)
    text(549,266,'Two real fields on a circle','Helvetica',10,slate,True)
    line(63,278,549,278)
    def X(a):return 101+106*a
    def Y(b):return 519-158*b
    def segment(a,b,u,v,col,w=.66):line(X(a),Y(b),X(u),Y(v),col,w)
    text(63,301,'Output moment order, s','Helvetica',10.4,slate)
    p=c.beginPath()
    p.moveTo(X(0),792-Y(0))
    for x,y in [(3,1),(4,1),(4,0)]:p.lineTo(X(x),792-Y(y))
    p.close()
    c.setFillColor(HexColor('#D8F0E8'));c.drawPath(p,stroke=0,fill=1)
    for a in [1,2,3,4]:segment(a,0,a,1.29,'#C0CFCD',.48)
    for b,txt in [(0,'0'),(1/3,'1/3'),(2/3,'2/3'),(1,'1')]:
        segment(0,b,4,b,hair,.48)
        text(91,Y(b)+3.6,txt,'Helvetica',10,slate,True)
    for a in range(5):
        line(X(a),519,X(a),523,slate,.75)
        text(X(a)-2.8,538,str(a),'Helvetica',10,slate)
    segment(0,0,0,1.29,slate,.75);segment(0,0,4,0,slate,.75)
    segment(0,0,3,1,green,2.1)
    c.setDash(4,3)
    segment(0,1,4,1,warm,1.35)
    c.setDash()
    dot(X(3),Y(1),warm,4.1);dot(X(3),Y(1),'#FFFFFF',2.65)
    dot(X(1),Y(1/3),green,4.15)
    text(116,344,'Mean energy already diverges on the vacuum','Helvetica',10.8,warm)
    text(113,393,'Some inputs','Helvetica-Bold',11.25,slate)
    text(113,408,'give divergence','Helvetica',10.5,slate)
    text(312,452,'Finite for every allowed input','Helvetica-Bold',11.2,green)
    text(312,472,'Solid boundary included','Helvetica',10.3,slate)
    text(244,560,'Input moment order, r','Helvetica',10.4,slate)
    line(63,580,549,580)
    text(63,607,'The dot marks the guarantee for an input with finite mean energy.','Times-Roman',13.4)
    text(63,626,'After the phase, the cube root of the measured energy still has a finite','Times-Roman',13.4)
    text(63,645,'mean. No larger power has that guarantee.','Times-Roman',13.4)
    text(63,677,'The open circle is excluded, even for the free vacuum.','Helvetica-Bold',11.3,ink)
    line(63,704,549,704)
    text(63,725,'Kirtus Justus, program director     /     OpenAI Codex, analysis and verification','Helvetica',9.8,slate)
    text(549,725,'14 December 2026','Helvetica',9.8,slate,True)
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
            env=dict(os.environ,SOURCE_DATE_EPOCH='1797206400')
            if sys.platform=="win32" and "FONTCONFIG_FILE" not in env:
                config=d/'fonts.conf'
                config.write_text('<?xml version="1.0"?><fontconfig><cachedir prefix="relative">cache</cachedir></fontconfig>',encoding='utf-8')
                env["FONTCONFIG_FILE"]=str(config)
            r=sp.run(['tectonic','--keep-logs','--outdir',t,'FieldPhase.tex'],cwd=root,
                     env=env,capture_output=True,timeout=240)
            need(r.returncode==0,(r.stdout+r.stderr).decode(errors='replace')[-800:])
            log=(d/'FieldPhase.log').read_text(encoding='utf-8',errors='replace')
            warnings=[s for s in log.splitlines() if re.search('Warning:|Underfull|Overfull|Missing character|undefined reference',s)]
            need(not warnings,warnings[:10])
            print('Typesetter diagnostics', [s for s in r.stderr.decode(errors='replace').splitlines() if 'error:' in s.lower() or 'warning:' in s.lower()][:3])
        doc=fitz.open(stream=(args.from_body or d/'FieldPhase.pdf').read_bytes(),filetype='pdf')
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
            'subject':'Energy tails and the cost of polynomial phase operations on an odd scalar field. Research program directed by Kirtus Justus.',
            'creator':'ReportLab and Tectonic','creationDate':"D:20261214000000+00'00'"})
        data=doc.tobytes(garbage=3,deflate=True,no_new_id=True)
        final=fitz.open(stream=data,filetype='pdf')
        observed=checkdoc(final)
        need(expected==observed,('link shift',expected-observed,observed-expected))
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_bytes(data)
        print('PASS',len(final),'pages',sum(observed.values()),'links',len(toc)+1,'bookmarks')
if __name__=='__main__':main()
