"""Typeset the working study. Needs Tectonic, ReportLab and PyMuPDF.
Usage from the directory containing Capture.tex:
  python -IBO -X utf8 checks/compose_gravity.py
No host-specific fonts or pre-existing auxiliary files are assumed.
"""
import sys, os, tempfile, io, re, collections, argparse, subprocess as sp
from pathlib import Path
import pymupdf as fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
root=Path(__file__).resolve().parents[1]
title='Can two qutrits capture Gaussian entanglement?'
name='Q4 - '+title[:-1]+'.pdf'
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def cover():
    b=io.BytesIO()
    c=canvas.Canvas(b,pagesize=(612,792),pageCompression=1,invariant=1)
    ink='#162F3C'
    slate='#465D69'
    hair='#ACBEBB'
    green='#006959'
    terra='#A64B2B'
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
    text(549,61,'Q4    /    WORKING STUDY','Helvetica-Bold',9.25,slate,True)
    line(63,77,549,77)
    text(61,151,'Can two qutrits capture','Times-Bold',40)
    text(61,197,'Gaussian entanglement?','Times-Bold',40)
    text(63,237,'A test over one phase and a finite experiment on two local detectors','Helvetica',13.4,slate)
    text(63,289,'A FOUR-MODE OPTICAL COVARIANCE    /    SECTION 8','Helvetica-Bold',9.5,green)
    line(63,301,549,301)
    from fractions import Fraction
    import json
    record=json.loads((root/'checks/angle.json').read_text('utf8'))
    a0,a1,a2=[float(Fraction(v)) for v in record['polynomial'][-1]]
    def q(t):return a0+t*(a1+t*a2)
    def plot(x0,w,left,right,lo,hi,xticks,yticks,caption):
        X=lambda t:x0+(t-left)*w/(right-left)
        Y=lambda t:496-(t-lo)*129/(hi-lo)
        text(x0,334,caption,'Helvetica-Bold',10.2)
        text(x0,352,'Constant coefficient','Helvetica',9,slate)
        for y,t in yticks:
            text(x0-6,Y(y)+3,t,'Helvetica',8,slate,True)
            line(x0,Y(y),x0+w,Y(y),slate if not y else hair,.55)
        for x,t in xticks:
            line(X(x),498,X(x),502,slate,.65)
            text(X(x)-stringWidth(t,'Helvetica',8)/2,514,t,'Helvetica',8,slate)
        text(x0+w/2-29,533,'Cosine of phase','Helvetica',8.6,slate)
        for n in range(360):
            u=left+n*(right-left)/360
            v=left+(n+1)*(right-left)/360
            line(X(u),Y(q(u)),X(v),Y(q(v)),green if q((u+v)/2)>=0 else terra,1.55)
        for t in (-1,0,1):
            if left<=t<=right:dot(X(t),Y(q(t)),green,3.2)
    plot(95,181,-1,1,-.02,.22,[(-1,'-1'),(0,'0'),(1,'1')],
        [(0,'0'),(.1,'0.1'),(.2,'0.2')],'Full interval')
    plot(359,184,-.8,.05,-.012,.015,[(-.8,'-0.8'),(-.4,'-0.4'),(0,'0')],
        [(-.01,'-0.01'),(0,'0'),(.01,'0.01')],'Closer view of the negative region')
    x=-5/13
    xx=359+(x+.8)*184/.85
    yy=496-(q(x)+.012)*129/.027
    dot(xx,yy,terra,3.4)
    line(xx,yy-6,xx,yy-24,terra,.7)
    text(xx-18,yy-29,'-5/13','Helvetica-Bold',9.5,terra)
    line(63,554,549,554)
    text(63,585,'Three sampled angles pass. A phase between them detects entanglement.','Times-Bold',13.3)
    text(63,609,'The curves use the reported matrix from DiGuglielmo (2010), p. 92.','Times-Roman',12.6)
    text(63,629,'The detector predictions assume specified controls on the optical modes.','Times-Roman',12.6)
    text(63,659,'Mathematical analysis and computational checks. No detector data were collected.','Helvetica',10.6,slate)
    line(63,683,549,683)
    text(63,706,'Research program directed by Kirtus Justus','Helvetica-Bold',10.5)
    text(63,725,'Working analysis by OpenAI Codex','Helvetica',10.3,slate)
    text(549,725,'14 DECEMBER 2026','Helvetica-Bold',9.3,green,True)
    c.showPage()
    c.save()
    return b.getvalue()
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
            r=sp.run(['tectonic','--keep-logs','--outdir',t,'Capture.tex'],cwd=root,
                     env=env,capture_output=True,timeout=240)
            need(r.returncode==0,(r.stdout+r.stderr).decode(errors='replace')[-800:])
            log=(d/'Capture.log').read_text(encoding='utf-8',errors='replace')
            warnings=[s for s in log.splitlines() if re.search('Warning:|Underfull|Overfull|Missing character|undefined reference',s)]
            need(not warnings,warnings[:10])
            print('Typesetter diagnostics', [s for s in r.stderr.decode(errors='replace').splitlines() if 'error:' in s.lower() or 'warning:' in s.lower()][:3])
        doc=fitz.open(stream=(args.from_body or d/'Capture.pdf').read_bytes(),filetype='pdf')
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
            'subject':'Gaussian states, channels, qutrit probes and a uniform moment guarantee. Research program directed by Kirtus Justus.',
            'creator':'ReportLab and Tectonic','creationDate':"D:20261214000000+00'00'"})
        data=doc.tobytes(garbage=3,deflate=True,no_new_id=True)
        final=fitz.open(stream=data,filetype='pdf')
        observed=checkdoc(final)
        need(expected==observed,('link shift',expected-observed,observed-expected))
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_bytes(data)
        print('PASS',len(final),'pages',sum(observed.values()),'links',len(toc)+1,'bookmarks')
if __name__=='__main__':main()
