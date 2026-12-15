"""Typeset the working study. Needs Tectonic, ReportLab and PyMuPDF.
Usage from the directory containing Duration.tex:
  python -IBO -X utf8 checks/compose_duration.py
No host-specific fonts or pre-existing auxiliary files are assumed.
"""
import sys, os, tempfile, io, re, collections, argparse, subprocess as sp
from pathlib import Path
import pymupdf as fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
root=Path(__file__).resolve().parents[1]
title="What can a short observation reveal?"
name='Q13C - '+title[:-1]+'.pdf'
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
    text(549,61,'Q13.C  /    WORKING STUDY','Helvetica-Bold',9.25,slate,True)
    line(63,77,549,77)
    text(61,141,'What can a short','Times-Bold',38)
    text(61,182,'observation reveal?','Times-Bold',38)
    text(63,221,'Energy, duration and the number of points in a stress correlation','Helvetica',13,slate)
    warm='#A13D24'
    text(63,267,'CAN A THIRD EVENT SPOIL THE TEST?','Helvetica-Bold',10,green)
    text(549,267,'Spatial view  /  one tick = 0.1','Helvetica',10.4,slate,True)
    line(63,280,549,280)
    # A=(-2,0), B=(2,0), M=(0,0), C=(0,h) in ticks.
    # A, B and C are simultaneous. M is delayed by 31/16 ticks.
    # Disk on initial slice = points lightlike or timelike to M.
    unit=23
    delay=31/16
    need(1 < delay < 2 and 2*2+1 < 25 <= 2*2+5*5,'geometry')
    for x,h,label in [(173,1,'Too close'),(439,5,'Spacelike')]:
        y=447
        r=delay*unit
        color=warm if h==1 else green
        cy=y-h*unit
        c.setFillColor(HexColor('#F6E5DB'))
        c.setStrokeColor(HexColor('#C88468'))
        c.setLineWidth(.65)
        c.circle(x,792-y,r,stroke=1,fill=1)
        line(x-unit*2,y,x+unit*2,y,slate,.85)
        c.setDash(2,2)
        line(x-unit*2,y,x,cy,'#5F747F',.9)
        line(x+unit*2,y,x,cy,'#5F747F',.9)
        c.setDash()
        for sign,name0 in ((-1,'A'),(1,'B')):
            sx=x+sign*2*unit
            dot(sx,y,ink,3.8)
            text(sx+sign*8,y+4,name0,'Helvetica-Bold',11.2,ink,sign<0)
        dot(x,y,ink,3.8)
        text(x-5,y+18,'M','Helvetica-Bold',11.3,ink)
        dot(x,cy,color,4.3)
        text(x-4,cy-10,'C','Helvetica-Bold',11.3,color)
        txt=label+'   /   MC = '+str(h)
        text(x-stringWidth(txt,'Helvetica-Bold',11.5)/2,521,txt,'Helvetica-Bold',11.5,color)
    line(306,306,306,531,'#D0DBDC',.6)
    dot(67,553,'#C88468',3.8)
    text(79,557,'The shaded disk marks the causal past of M on the initial plane.','Helvetica',10.8,slate)
    line(63,579,549,579)
    text(63,609,'A, B and C occur together. Place M halfway from A to B in space, just','Times-Roman',13.1)
    text(63,628,'under two ticks later. M is spacelike to A and B. Whether all four events','Times-Roman',13.1)
    text(63,647,'can be used together depends on where C lies.','Times-Roman',13.1)
    text(63,681,'AB = 4 ticks. The delay is 31/16 ticks. Section 4 gives the general test.','Helvetica-Bold',10.5,ink)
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
            r=sp.run(['tectonic','--keep-logs','--outdir',t,'Duration.tex'],cwd=root,
                     env=env,capture_output=True,timeout=240)
            need(r.returncode==0,(r.stdout+r.stderr).decode(errors='replace')[-800:])
            log=(d/'Duration.log').read_text(encoding='utf-8',errors='replace')
            warnings=[s for s in log.splitlines() if re.search('Warning:|Underfull|Overfull|Missing character|undefined reference',s)]
            need(not warnings,warnings[:10])
            print('Typesetter diagnostics', [s for s in r.stderr.decode(errors='replace').splitlines() if 'error:' in s.lower() or 'warning:' in s.lower()][:3])
        doc=fitz.open(stream=(args.from_body or d/'Duration.pdf').read_bytes(),filetype='pdf')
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
            'subject':'Stress correlation order with unbounded resolution in a short time interval. Research program directed by Kirtus Justus.',
            'creator':'ReportLab and Tectonic','creationDate':"D:20261215000000+00'00'"})
        data=doc.tobytes(garbage=3,deflate=True,no_new_id=True)
        final=fitz.open(stream=data,filetype='pdf')
        observed=checkdoc(final)
        need(expected==observed,('link shift',expected-observed,observed-expected))
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_bytes(data)
        print('PASS',len(final),'pages',sum(observed.values()),'links',len(toc)+1,'bookmarks')
if __name__=='__main__':main()
