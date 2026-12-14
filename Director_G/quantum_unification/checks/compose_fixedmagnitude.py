"""Typeset the working study. Needs Tectonic, ReportLab and PyMuPDF.
Usage from the directory containing FixedMagnitude.tex:
  python -IBO -X utf8 checks/compose_fixedmagnitude.py
No host-specific fonts or pre-existing auxiliary files are assumed.
"""
import sys, os, tempfile, io, re, collections, argparse, subprocess as sp
from pathlib import Path
import pymupdf as fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
root=Path(__file__).resolve().parents[1]
title="How much can a field hide at fixed magnitude?"
name='Q8C - '+title[:-1]+'.pdf'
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
    text(549,61,'Q8.C    /    WORKING STUDY','Helvetica-Bold',9.25,slate,True)
    line(63,77,549,77)
    text(61,143,'How much can a field hide','Times-Bold',37.5)
    text(61,186,'at fixed magnitude?','Times-Bold',37.5)
    text(63,225,'Smooth preparations, finite space and the cost of resolving one more bit','Helvetica',12.9,slate)
    warm='#A5492A'
    text(63,269,'FOUR SMOOTH REGIONS','Helvetica-Bold',9.75,green)
    text(549,269,'One periodic line in dimensionless units','Helvetica',9.75,slate,True)
    line(63,281,549,281)
    import math
    starts=[4,27.5,48.5,79]
    widths=[18,15,25,17]
    peaks=[90,80,78,90]
    second=[1,-1,-1,1]
    need(sum(w*a*b for w,a,b in zip(widths,peaks,second))==0,'balanced integral')
    def loc(x):return 67+4.78*x
    for name0,y,signs,power,label in [
       ('Velocity A',360,[1]*4,1,'Positive spatial mean'),
       ('Velocity B',462,second,1,'Zero spatial mean'),
       ('Common energy density',586,[1]*4,2,'Half the squared velocity')]:
        text(63,y-55,name0,'Helvetica-Bold',10.8,ink)
        text(549,y-55,label,'Helvetica',10.3,slate,True)
        line(loc(0),y,loc(100),y,slate,.65)
        for i,a in enumerate(starts):
            shade=(green if signs[i]>0 else warm) if power==1 else ink
            c.setStrokeColor(HexColor(shade))
            c.setFillColor(HexColor(shade))
            c.setLineWidth(1.35)
            path=c.beginPath()
            path.moveTo(loc(a),792-y)
            for j in range(1,161):
                z=(j-80)/80
                value=0 if j==160 else (peaks[i]/100)*math.exp(1-1/(1-z*z))
                path.lineTo(loc(a+widths[i]*j/160),792-y+signs[i]*(value**power)*42)
            c.saveState()
            c.setFillAlpha(.14)
            c.drawPath(path,stroke=0,fill=1)
            c.restoreState()
            c.drawPath(path,stroke=1,fill=0)
    for x,s in [(0,'0'),(25,'0.25'),(50,'0.50'),(75,'0.75'),(100,'1')]:
        line(loc(x),586,loc(x),591,slate)
        text(loc(x)-stringWidth(s,'Helvetica',9.2)/2,605,s,'Helvetica',9.2,slate)
    text(306-stringWidth('Position','Helvetica',9.5)/2,624,'Position','Helvetica',9.5,slate)
    text(63,658,'Reversing the two middle regions cancels the mean velocity.','Times-Roman',13.3)
    text(63,677,'At every position the energy reading stays the same. The energy row has a separate vertical scale.','Times-Roman',12.0)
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
            r=sp.run(['tectonic','--keep-logs','--outdir',t,'FixedMagnitude.tex'],cwd=root,
                     env=env,capture_output=True,timeout=240)
            need(r.returncode==0,(r.stdout+r.stderr).decode(errors='replace')[-800:])
            log=(d/'FixedMagnitude.log').read_text(encoding='utf-8',errors='replace')
            warnings=[s for s in log.splitlines() if re.search('Warning:|Underfull|Overfull|Missing character|undefined reference',s)]
            need(not warnings,warnings[:10])
            print('Typesetter diagnostics', [s for s in r.stderr.decode(errors='replace').splitlines() if 'error:' in s.lower() or 'warning:' in s.lower()][:3])
        doc=fitz.open(stream=(args.from_body or d/'FixedMagnitude.pdf').read_bytes(),filetype='pdf')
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
            'subject':'How a derivative bound controls the information in the signs of a smooth real field. Research program directed by Kirtus Justus.',
            'creator':'ReportLab and Tectonic','creationDate':"D:20261214000000+00'00'"})
        data=doc.tobytes(garbage=3,deflate=True,no_new_id=True)
        final=fitz.open(stream=data,filetype='pdf')
        observed=checkdoc(final)
        need(expected==observed,('link shift',expected-observed,observed-expected))
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_bytes(data)
        print('PASS',len(final),'pages',sum(observed.values()),'links',len(toc)+1,'bookmarks')
if __name__=='__main__':main()
