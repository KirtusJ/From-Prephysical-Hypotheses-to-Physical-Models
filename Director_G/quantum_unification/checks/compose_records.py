"""Typeset the working study. Needs Tectonic, ReportLab and PyMuPDF.
Usage from the directory containing Records.tex:
  python -IBO -X utf8 checks/compose_records.py
No host-specific fonts or pre-existing auxiliary files are assumed.
"""
import sys, os, tempfile, io, re, collections, argparse, subprocess as sp
from pathlib import Path
import pymupdf as fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
root=Path(__file__).resolve().parents[1]
title='How large must a classical record be?'
name='Q2 - '+title[:-1]+'.pdf'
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
    text(549,61,'Q2    /    WORKING STUDY','Helvetica-Bold',9.25,slate,True)
    line(63,77,549,77)
    text(61,153,'How large must a','Times-Bold',42)
    text(61,201,'classical record be?','Times-Bold',42)
    text(63,243,'One preparation, a later choice of measurement and one sample','Helvetica',14,slate)
    text(63,303,'FOUR LEVELS, TWO WAYS TO ASK A YES OR NO QUESTION','Helvetica-Bold',9.5,green)
    line(63,317,549,317)
    text(63,344,'After an arbitrary rotation','Helvetica-Bold',10,slate)
    text(305,344,'Fixed message budget','Helvetica-Bold',10,slate)
    for i,(y,n,answer,tone) in enumerate(((379,1,'No finite budget suffices',terra),(438,2,'Eight bits suffice',green))):
        for j in range(4):
            x=72+33*j
            dot(x,y,green if j<n else slate,6)
            text(x-7,y+21,'Yes' if j<n else 'No','Helvetica',9,green if j<n else slate)
        text(218,y+5,f'{n}  +  {4-n}','Times-Bold',15)
        text(305,y+5,answer,'Times-Bold',16,tone)
    line(275,359,275,462)
    line(63,480,549,480)
    text(63,506,'The receiver always reports one bit. The size of the record sent before the','Times-Roman',13)
    text(63,524,'question depends on how many levels each answer groups together.','Times-Roman',13)
    text(63,586,'WHAT IS COUNTED','Helvetica-Bold',9.4,green)
    text(63,611,'One-way classical communication for exact quantum probabilities.','Helvetica',11.1)
    text(63,628,'Shared randomness and local computation are free. The system has four levels.','Helvetica',11.1)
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
            r=sp.run(['tectonic','--keep-logs','--outdir',t,'Records.tex'],cwd=root,
                     env=env,capture_output=True,timeout=240)
            need(r.returncode==0,(r.stdout+r.stderr).decode(errors='replace')[-800:])
            log=(d/'Records.log').read_text(encoding='utf-8',errors='replace')
            warnings=[s for s in log.splitlines() if re.search('Warning:|Underfull|Overfull|Missing character|undefined reference',s)]
            need(not warnings,warnings[:10])
            print('Typesetter diagnostics', [s for s in r.stderr.decode(errors='replace').splitlines() if 'error:' in s.lower() or 'warning:' in s.lower()][:3])
        doc=fitz.open(stream=(args.from_body or d/'Records.pdf').read_bytes(),filetype='pdf')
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
            'subject':'Delayed readout and the cost of one classical sample. Research program directed by Kirtus Justus.',
            'creator':'ReportLab and Tectonic','creationDate':"D:20261214000000+00'00'"})
        data=doc.tobytes(garbage=3,deflate=True,no_new_id=True)
        final=fitz.open(stream=data,filetype='pdf')
        observed=checkdoc(final)
        need(expected==observed,('link shift',expected-observed,observed-expected))
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_bytes(data)
        print('PASS',len(final),'pages',sum(observed.values()),'links',len(toc)+1,'bookmarks')
if __name__=='__main__':main()
