"""Typeset the working study. Needs Tectonic, ReportLab and PyMuPDF.
Usage from the directory containing ScalarGeometry.tex:
  python -IBO -X utf8 checks/compose_scalargeometry.py
No host-specific fonts or pre-existing auxiliary files are assumed.
"""
import sys, os, tempfile, io, re, collections, argparse, subprocess as sp
from pathlib import Path
import pymupdf as fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
root=Path(__file__).resolve().parents[1]
title="How many scalar fields can a metric distinguish?"
name='Q8D - '+title[:-1]+'.pdf'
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
    text(549,61,'Q8.D    /    WORKING STUDY','Helvetica-Bold',9.25,slate,True)
    line(63,77,549,77)
    text(61,143,'How many scalar fields can','Times-Bold',37.5)
    text(61,186,'a metric distinguish?','Times-Bold',37.5)
    text(63,225,'When the same expanding universe admits different matter histories','Helvetica',13.0,slate)
    warm='#AD4928'
    text(63,269,'ONE INITIAL VELOCITY, 25 LOCATIONS','Helvetica-Bold',9.75,green)
    text(549,269,'Each square covers one spatial period','Helvetica',9.75,slate,True)
    line(63,281,549,281)
    def middle(x,y,s,font='Helvetica',size=10,tone=ink):
        text(x-stringWidth(s,font,size)/2,y,s,font,size,tone)
    for base,mode,heading,caption in [
        (81,((5,0),(0,5)),'Five rows of five','Step by (5, 0)'),
        (337,((3,4),(-4,3)),'One cycle of length 25','Step by (3, 4)')]:
        unit=7.85
        cx=base+unit*12.5
        cy=428
        def p(a,b):return (cx+unit*a,cy-unit*b)
        def mark(a,b,c,d,tone=hair,w=.65):line(*p(a,b),*p(c,d),tone,w)
        middle(cx,311,heading,'Helvetica-Bold',11.4,ink)
        for edge in (-12.5,12.5):
            mark(edge,-12.5,edge,12.5)
            mark(-12.5,edge,12.5,edge)
        mark(0,-12.5,0,12.5,'#CDD9DB',.52)
        mark(-12.5,0,12.5,0,'#CDD9DB',.52)
        jump=mode[0]
        def reduce(x):return (x+12)%25-12
        origin={(reduce(k*jump[0]),reduce(k*jump[1])) for k in range(25)}
        points={(i,j) for i in range(-12,13) for j in range(-12,13)
                if all((u*i+v*j)%25==0 for u,v in mode)}
        need(len(points)==25 and origin<=points,'level set')
        for a,b in sorted(points):
            dot(*p(a,b),green if (a,b) in origin else '#96A6B1',3.0)
        mark(0,0,*jump,warm,1.35)
        dot(*p(0,0),warm,3.45)
        dot(*p(*jump),warm,3.45)
        middle(cx,546,caption,'Helvetica-Bold',10,slate)
        middle(cx,562,f'{len(origin)} of the 25 locations reached','Helvetica',10,green)
    text(63,600,'The dots mark all positions with the same initial velocity as the center.','Times-Roman',13)
    text(63,618,'Repeat the orange step, wrapping at each edge. Green marks the other sites reached.','Times-Roman',13)
    text(63,636,'A step unit is one twenty-fifth of a period. The third coordinate is arbitrary.','Times-Roman',13)
    text(63,678,'The two preparations have the same metric for their entire future.','Helvetica-Bold',11.85,ink)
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
            r=sp.run(['tectonic','--keep-logs','--outdir',t,'ScalarGeometry.tex'],cwd=root,
                     env=env,capture_output=True,timeout=240)
            need(r.returncode==0,(r.stdout+r.stderr).decode(errors='replace')[-800:])
            log=(d/'ScalarGeometry.log').read_text(encoding='utf-8',errors='replace')
            warnings=[s for s in log.splitlines() if re.search('Warning:|Underfull|Overfull|Missing character|undefined reference',s)]
            need(not warnings,warnings[:10])
            print('Typesetter diagnostics', [s for s in r.stderr.decode(errors='replace').splitlines() if 'error:' in s.lower() or 'warning:' in s.lower()][:3])
        doc=fitz.open(stream=(args.from_body or d/'ScalarGeometry.pdf').read_bytes(),filetype='pdf')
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
            'subject':'Scalar field recovery in Einstein gravity and its limitations. Research program directed by Kirtus Justus.',
            'creator':'ReportLab and Tectonic','creationDate':"D:20261214000000+00'00'"})
        data=doc.tobytes(garbage=3,deflate=True,no_new_id=True)
        final=fitz.open(stream=data,filetype='pdf')
        observed=checkdoc(final)
        need(expected==observed,('link shift',expected-observed,observed-expected))
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_bytes(data)
        print('PASS',len(final),'pages',sum(observed.values()),'links',len(toc)+1,'bookmarks')
if __name__=='__main__':main()
