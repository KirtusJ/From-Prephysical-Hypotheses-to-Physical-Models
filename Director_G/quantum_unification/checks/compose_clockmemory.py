"""Typeset the working study. Needs Tectonic, ReportLab, python-flint and PyMuPDF.
Usage from the directory containing ClockMemory.tex:
  python -IBO -X utf8 checks/compose_clockmemory.py
No host-specific fonts or pre-existing auxiliary files are assumed.
"""
import sys, os, tempfile, io, re, collections, argparse, subprocess as sp
from pathlib import Path
import pymupdf as fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
root=Path(__file__).resolve().parents[1]
title="How much memory does a slower quantum clock need?"
name='Q10B - '+title[:-1]+'.pdf'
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
    text(549,61,'Q10B    /    WORKING STUDY','Helvetica-Bold',9.25,slate,True)
    line(63,77,549,77)
    from flint import arb,ctx
    ctx.dps=65
    text(61,143,'How much memory does a','Times-Bold',37.0)
    text(61,187,'slower quantum clock need?','Times-Bold',37.0)
    text(63,222,'Converting a state at an unknown time to the state at half that time','Helvetica',13,slate)
    warm='#AD4928'
    text(63,268,'SPECTRAL DENSITY','Helvetica-Bold',9.7,green)
    line(274,264,292,264,green,2.3)
    text(298,268,'Original clock','Helvetica',10,ink)
    line(395,264,413,264,warm,2.3)
    text(419,268,'Half speed, aligned','Helvetica',10,ink)
    line(63,281,549,281)
    def X(t):return 97+(t+4)*(438/10)
    def Y(t):return 512-t*292
    for val in [0,.2,.4,.6]:
        line(97,Y(val),535,Y(val),hair if val else slate,.48 if val else .72)
        text(89,Y(val)+3,str(val),'Helvetica',9.5,slate,True)
    for tick in [-4,-2,0,2,4,6]:
        line(X(tick),512,X(tick),516,slate,.68)
        label=str(tick)
        text(X(tick)-stringWidth(label,'Helvetica',10)/2,531,label,'Helvetica',10,slate)
    line(X(0),311,X(0),512,hair,.55)
    text(255,552,'Value of the generator','Helvetica',10.5,slate)
    cshift=arb(120209464)/10**8
    alpha=2*(arb(1).digamma()-2*arb(2).log()).exp()
    def dens(t):
        z=alpha*(-t).exp()
        return 0 if z>36 else float(2*z*z.bessel_k(0)/arb.pi())
    for b,col in [(1,green),(2,warm)]:
        p=c.beginPath()
        for j in range(501):
            t=arb(j)/50-4
            y=Y(b*dens(b*t+(cshift if b==2 else 0)))
            need(302<y<513,'chart bounds')
            if j==0:p.moveTo(X(float(t)),792-y)
            else:p.lineTo(X(float(t)),792-y)
        c.setStrokeColor(HexColor(col));c.setLineWidth(2);c.drawPath(p,stroke=1,fill=0)
    text(63,592,'The optimal shift brings the peaks closer. The narrower curve still puts','Times-Roman',13.4)
    text(63,611,'more weight near the center. With no system to discard, the best mean','Times-Roman',13.4)
    text(63,630,'fidelity over a long time window is 82.49%.','Times-Roman',13.4)
    text(63,675,'A two-dimensional environment already allows more than 94.90%.','Helvetica-Bold',11.8,ink)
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
            r=sp.run(['tectonic','--keep-logs','--outdir',t,'ClockMemory.tex'],cwd=root,
                     env=env,capture_output=True,timeout=240)
            need(r.returncode==0,(r.stdout+r.stderr).decode(errors='replace')[-800:])
            log=(d/'ClockMemory.log').read_text(encoding='utf-8',errors='replace')
            warnings=[s for s in log.splitlines() if re.search('Warning:|Underfull|Overfull|Missing character|undefined reference',s)]
            need(not warnings,warnings[:10])
            print('Typesetter diagnostics', [s for s in r.stderr.decode(errors='replace').splitlines() if 'error:' in s.lower() or 'warning:' in s.lower()][:3])
        doc=fitz.open(stream=(args.from_body or d/'ClockMemory.pdf').read_bytes(),filetype='pdf')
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
            'subject':'Timing fidelity, spectral matching and the required dimension of a discarded environment. Research program directed by Kirtus Justus.',
            'creator':'ReportLab and Tectonic','creationDate':"D:20261214000000+00'00'"})
        data=doc.tobytes(garbage=3,deflate=True,no_new_id=True)
        final=fitz.open(stream=data,filetype='pdf')
        observed=checkdoc(final)
        need(expected==observed,('link shift',expected-observed,observed-expected))
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_bytes(data)
        print('PASS',len(final),'pages',sum(observed.values()),'links',len(toc)+1,'bookmarks')
if __name__=='__main__':main()
