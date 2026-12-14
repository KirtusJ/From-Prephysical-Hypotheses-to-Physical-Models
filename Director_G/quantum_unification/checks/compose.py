"""Typeset the working study. Needs Tectonic, ReportLab and PyMuPDF.
Usage from the directory containing Foundations.tex:
  python -IBO -X utf8 checks/compose.py
No host-specific fonts or pre-existing auxiliary files are assumed.
"""
import sys, os, tempfile, io, re, collections, argparse, subprocess as sp
from pathlib import Path
import pymupdf as fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
root=Path(__file__).resolve().parents[1]
title='Which probabilities survive a change of controls?'
name='Q1 - '+title[:-1]+'.pdf'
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
    text(549,61,'Q1    /    WORKING STUDY','Helvetica-Bold',9.25,slate,True)
    line(63,77,549,77)
    text(61,153,'Which probabilities','Times-Bold',39)
    text(61,198,'survive a change of controls?','Times-Bold',39)
    text(63,240,'Marked routes, finite measurements and sequential memory','Helvetica',15,slate)
    text(63,303,'ONE CIRCUIT, TWO PREDICTIONS','Helvetica-Bold',10,green)
    line(63,317,549,317)
    for x,s in ((65,'Input'),(184,'One mix'),(311,'Two mixes'),(423,'Count'),(508,'Wave')):
        text(x,342,s,'Helvetica-Bold',10,slate)
    for x in (97,227):
        line(x,376,x+72,376,green,1.6)
        line(x,422,x+72,422,terra if x==227 else hair,1.6)
        line(x,376,x+72,422,green,1.6)
        line(x,422,x+72,376,terra if x==227 else hair,1.6)
        for j in (x,x+72):
            dot(j,376,green)
            dot(j,422,hair if j==97 else terra)
    for x,y,t in ((72,382,'1'),(72,428,'0'),(192,382,'1'),(192,428,'1'),(325,382,'2'),(315,428,'1 + t')):
        text(x,y,t,'Times-Italic' if 't' in t else 'Times-Roman',17)
    for x,y,t in ((433,382,'1/2'),(433,428,'1/2'),(520,382,'1'),(520,428,'0')):
        text(x,y,t,'Times-Bold',17,green if y==382 else terra)
    line(390,356,390,441)
    line(63,458,549,458)
    text(63,485,'At the lower exit the two routes differ by a single mark. Counting both gives','Times-Roman',13)
    text(63,503,'one half. Giving the marked route the opposite sign gives zero. Does that','Times-Roman',13)
    text(63,521,'calibration still apply after changing the order of operations?','Times-Roman',13)
    text(63,586,'STATUS','Helvetica-Bold',9.4,green)
    text(63,611,'Conditional mathematical results with finite computational checks.','Helvetica',11.1)
    text(63,628,'The physical origin of the controls and the selection of outcomes remain open.','Helvetica',11.1)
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
            r=sp.run(['tectonic','--keep-logs','--outdir',t,'Foundations.tex'],cwd=root,
                     env=env,capture_output=True,timeout=240)
            need(r.returncode==0,(r.stdout+r.stderr).decode(errors='replace')[-800:])
            log=(d/'Foundations.log').read_text(encoding='utf-8',errors='replace')
            warnings=[s for s in log.splitlines() if re.search('Warning:|Underfull|Overfull|Missing character|undefined reference',s)]
            need(not warnings,warnings[:10])
            print('Typesetter diagnostics', [s for s in r.stderr.decode(errors='replace').splitlines() if 'error:' in s.lower() or 'warning:' in s.lower()][:3])
        doc=fitz.open(stream=(args.from_body or d/'Foundations.pdf').read_bytes(),filetype='pdf')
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
            'subject':'Record probabilities and sequential memory. Research program directed by Kirtus Justus.',
            'creator':'ReportLab and Tectonic','creationDate':"D:20261214000000+00'00'"})
        data=doc.tobytes(garbage=3,deflate=True,no_new_id=True)
        final=fitz.open(stream=data,filetype='pdf')
        observed=checkdoc(final)
        need(expected==observed,('link shift',expected-observed,observed-expected))
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_bytes(data)
        print('PASS',len(final),'pages',sum(observed.values()),'links',len(toc)+1,'bookmarks')
if __name__=='__main__':main()
