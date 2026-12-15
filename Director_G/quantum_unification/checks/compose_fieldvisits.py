"""Typeset the working study. Needs Tectonic, ReportLab and PyMuPDF.
Usage from the directory containing FieldVisits.tex:
  python -IBO -X utf8 checks/compose_fieldvisits.py
No host-specific fonts or pre-existing auxiliary files are assumed.
"""
import sys, os, tempfile, io, re, collections, argparse, subprocess as sp
from pathlib import Path
import pymupdf as fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
root=Path(__file__).resolve().parents[1]
title="How many visits does a field-mediated gate need?"
name='Q11 - '+title[:-1]+'.pdf'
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
    text(549,61,'Q11    /    WORKING STUDY','Helvetica-Bold',9.25,slate,True)
    line(63,77,549,77)
    text(61,143,'How many visits does a','Times-Bold',38)
    text(61,186,'field-mediated gate need?','Times-Bold',38)
    text(63,222,'Two qubits, a band of oscillators and a clock of uncertain accuracy','Helvetica',13.2,slate)
    warm='#A13D24'
    text(63,268,'THE PRICE OF A COMMON CLOCK ERROR','Helvetica-Bold',10.05,green)
    text(549,268,'Theorem 3','Helvetica',10.4,slate,True)
    line(63,281,549,281)
    text(63,309,'Rate of error suppression','Helvetica',10.35,slate)
    def X(b):return 101+1182*b
    def Y(r):return 528-519*r
    for z,s in [(0,'0'),(1/7,'1/7'),(.2,'1/5'),(1/3,'1/3')]:
        line(X(0),Y(z),X(.37),Y(z),hair,.55)
        text(91,Y(z)+3.25,s,'Helvetica',10,slate,True)
    for z,s in [(0,'0'),(.05,'1/20'),(.1,'1/10'),(1/6,'1/6'),(.25,'1/4'),(1/3,'1/3')]:
        line(X(z),Y(.358),X(z),Y(0),hair,.43)
        line(X(z),528,X(z),532,slate,.7)
        text(X(z)-stringWidth(s,'Helvetica',10)/2,547,s,'Helvetica',10,slate)
    line(101,341,101,528,slate,.7)
    line(101,528,X(.37),528,slate,.7)
    for q,col in [(2,green),(1,warm)]:
        abscissae=sorted({0,.37}|{1/(q*j*(2*j+h)) for j in range(1,600)
                                     for h in (1,3) if 1/(q*j*(2*j+h))<=.37})
        def val(x):
            if not x:return 0
            j=max(1,int(((1+8/(q*x))**.5-1)/4))
            return max(min(1/(2*k+1),q*k*x) for k in (j,j+1))
        def step(p,x,first=False):
            (p.moveTo if first else p.lineTo)(X(x),792-Y(val(x)))
        if q==1:c.setDash(5,3)
        p=c.beginPath()
        for j,z in enumerate(abscissae):step(p,z,j==0)
        c.setStrokeColor(HexColor(col));c.setLineWidth(2 if q==1 else 2.15)
        c.drawPath(p,stroke=1,fill=0)
        c.setDash()
        dot(X(1/(3*q)),Y(1/3),col,3.5)
    text(303,343,'Infidelity','Helvetica-Bold',11,green)
    text(373,467,'Diamond distance','Helvetica-Bold',11,warm)
    line(405,452,411,399,warm,.64)
    text(221,568,'Rate of clock calibration','Helvetica',10.8,slate)
    line(63,587,549,587)
    text(63,614,'Both scales show the negative logarithm of an error divided by N log N,','Times-Roman',13.15)
    text(63,633,'in the limit of many visits. The horizontal scale uses the fractional clock','Times-Roman',13.15)
    text(63,652,'tolerance. The vertical scale uses the best worst-case gate error.','Times-Roman',13.15)
    text(63,681,'A fixed clock tolerance permits power-law accuracy. See Theorem 4.','Helvetica-Bold',11.25,ink)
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
            r=sp.run(['tectonic','--keep-logs','--outdir',t,'FieldVisits.tex'],cwd=root,
                     env=env,capture_output=True,timeout=240)
            need(r.returncode==0,(r.stdout+r.stderr).decode(errors='replace')[-800:])
            log=(d/'FieldVisits.log').read_text(encoding='utf-8',errors='replace')
            warnings=[s for s in log.splitlines() if re.search('Warning:|Underfull|Overfull|Missing character|undefined reference',s)]
            need(not warnings,warnings[:10])
            print('Typesetter diagnostics', [s for s in r.stderr.decode(errors='replace').splitlines() if 'error:' in s.lower() or 'warning:' in s.lower()][:3])
        doc=fitz.open(stream=(args.from_body or d/'FieldVisits.pdf').read_bytes(),filetype='pdf')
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
            'subject':'Visit counts and clock uncertainty in a two-qubit gate coupled to a continuum. Research program directed by Kirtus Justus.',
            'creator':'ReportLab and Tectonic','creationDate':"D:20261215000000+00'00'"})
        data=doc.tobytes(garbage=3,deflate=True,no_new_id=True)
        final=fitz.open(stream=data,filetype='pdf')
        observed=checkdoc(final)
        need(expected==observed,('link shift',expected-observed,observed-expected))
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_bytes(data)
        print('PASS',len(final),'pages',sum(observed.values()),'links',len(toc)+1,'bookmarks')
if __name__=='__main__':main()
