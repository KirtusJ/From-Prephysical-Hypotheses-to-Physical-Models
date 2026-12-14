"""Typeset the working study. Needs Tectonic, ReportLab and PyMuPDF.
Usage from the directory containing Hidden.tex:
  python -IBO -X utf8 checks/compose_hidden.py
No host-specific fonts or pre-existing auxiliary files are assumed.
"""
import sys, os, tempfile, io, re, collections, argparse, subprocess as sp
from pathlib import Path
import pymupdf as fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
root=Path(__file__).resolve().parents[1]
title="Which waves reveal a hidden change in spacetime?"
name='Q8 - '+title[:-1]+'.pdf'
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
    text(549,61,'Q8    /    WORKING STUDY','Helvetica-Bold',9.25,slate,True)
    line(63,77,549,77)
    text(61,145,'Which waves reveal a hidden','Times-Bold',36)
    text(61,188,'change in spacetime?','Times-Bold',36)
    text(63,230,'An exterior recovery theorem for a scalar field in four dimensions','Helvetica',13,slate)
    warm='#A5492A'
    text(63,281,'WHEN DOES AN EXTERIOR READING REACH THE CENTER?','Helvetica-Bold',9.5,green)
    line(63,294,549,294)
    def block(x,wait,label):
        a=70
        y=439
        def pt(q,t):
            return (x+a*q,792-y+a*t)
        c.setFillColor(HexColor('#E7F3EF'))
        c.rect(*pt(-1,-1.25),2*a,1.25*a,stroke=0,fill=1)
        if wait<1:
            q=1-wait
            p=c.beginPath()
            p.moveTo(*pt(-q,0))
            p.lineTo(*pt(0,-q))
            p.lineTo(*pt(q,0))
            p.close()
            c.setFillColor(HexColor('#F2C7AB'))
            c.drawPath(p,stroke=0,fill=1)
        for u in [-1,1]:
            line(x+u*a,y,x+u*a,y+1.25*a,green,.75)
            line(x+u*a,y-wait*a,x+u*1.52*a,y-wait*a,ink,3.3)
            line(x+u*a,y-wait*a,x,y+(1-wait)*a,warm,1.2)
            c.setDash(2,3)
            line(x+u*a,y-wait*a,x+u*a,y,hair)
            c.setDash()
        line(x-a,y,x+a,y,green,.8)
        line(x-a,y+1.25*a,x+a,y+1.25*a,green,.8)
        dot(x,y+(1-wait)*a,warm,3)
        text(x-26,y-wait*a+3,'Readout time','Helvetica-Bold',9,ink)
        text(x-29,y+70,'Pulse region','Helvetica',10,green)
        text(x-stringWidth(label,'Helvetica-Bold',10)/2,549,label,'Helvetica-Bold',10)
    block(181,.32,'Early reading')
    block(431,1,'One radius later')
    text(63,321,'Time runs upward. Each panel cuts through the center of a ball.','Helvetica',10,slate)
    text(63,580,'Exterior sensors','Helvetica-Bold',9.6,slate)
    line(152,577,172,577,ink,3.3)
    text(204,580,'Light paths','Helvetica-Bold',9.6,slate)
    line(267,577,288,577,warm,1.2)
    text(322,580,'Beyond reach at readout','Helvetica-Bold',9.6,slate)
    c.setFillColor(HexColor('#F2C7AB'))
    c.rect(448,792-583,23,12,stroke=0,fill=1)
    line(63,607,549,607)
    text(63,634,'A smooth change in the orange region can escape every exterior sensor.','Times-Roman',13)
    text(63,653,'Once the light paths meet at the top of the pulse region, exact calibrated','Times-Roman',13)
    text(63,672,'correlations suffice to recover the entire conformal history in this model.','Times-Roman',13)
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
            r=sp.run(['tectonic','--keep-logs','--outdir',t,'Hidden.tex'],cwd=root,
                     env=env,capture_output=True,timeout=240)
            need(r.returncode==0,(r.stdout+r.stderr).decode(errors='replace')[-800:])
            log=(d/'Hidden.log').read_text(encoding='utf-8',errors='replace')
            warnings=[s for s in log.splitlines() if re.search('Warning:|Underfull|Overfull|Missing character|undefined reference',s)]
            need(not warnings,warnings[:10])
            print('Typesetter diagnostics', [s for s in r.stderr.decode(errors='replace').splitlines() if 'error:' in s.lower() or 'warning:' in s.lower()][:3])
        doc=fitz.open(stream=(args.from_body or d/'Hidden.pdf').read_bytes(),filetype='pdf')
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
            'subject':'Exact Einstein geometries, wave covariances and exterior observability. Research program directed by Kirtus Justus.',
            'creator':'ReportLab and Tectonic','creationDate':"D:20261214000000+00'00'"})
        data=doc.tobytes(garbage=3,deflate=True,no_new_id=True)
        final=fitz.open(stream=data,filetype='pdf')
        observed=checkdoc(final)
        need(expected==observed,('link shift',expected-observed,observed-expected))
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_bytes(data)
        print('PASS',len(final),'pages',sum(observed.values()),'links',len(toc)+1,'bookmarks')
if __name__=='__main__':main()
