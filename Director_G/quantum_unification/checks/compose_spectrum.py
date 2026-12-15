"""Typeset the working study. Needs Tectonic, ReportLab and PyMuPDF.
Usage from the directory containing Spectrum.tex:
  python -IBO -X utf8 checks/compose_spectrum.py
No host-specific fonts or pre-existing auxiliary files are assumed.
"""
import sys, os, tempfile, io, re, collections, argparse, subprocess as sp
from pathlib import Path
import pymupdf as fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
root=Path(__file__).resolve().parents[1]
title="When does an energy bound guarantee recovery?"
name='Q13B - '+title[:-1]+'.pdf'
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
    text(549,61,'Q13.B  /    WORKING STUDY','Helvetica-Bold',9.25,slate,True)
    line(63,77,549,77)
    text(61,141,'When does an energy bound','Times-Bold',36)
    text(61,182,'guarantee recovery?','Times-Bold',36)
    text(63,221,'The cost of hiding a relative sign in a free quantum field','Helvetica',13,slate)
    warm='#A13D24'
    text(63,267,'WHERE DO CORRELATIONS END?','Helvetica-Bold',10,green)
    text(549,267,'Exact example on a 17-site ring','Helvetica',10.4,slate,True)
    line(63,280,549,280)
    import json
    data=json.loads((root/'checks'/'profiles.json').read_bytes())
    rows=data['signed_numerators']
    need(data['ring']==17 and [row[3] for row in rows]==[0,37,-296],'cover example')
    def x(i):return 190+42*i
    text(63,310,'Distance in sites','Helvetica-Bold',10.3,slate)
    for i in range(9):
        text(x(i)+3,310,str(i),'Helvetica-Bold',10.3,slate,True)
    for i,(row,label,den) in enumerate(zip(rows,['Position','Mixed','Momentum'],data['doubled_denominators'])):
        y=354+70*i
        text(63,y+2,label,'Helvetica-Bold',11,ink)
        text(63,y+18,'divide by '+format(den,','),'Helvetica',9.4,slate)
        for j,v in enumerate(row):
            tone=green if v>0 else warm if v<0 else '#7E929A'
            if v:
                dot(x(j),y-1,tone,6.9)
                line(x(j)-3.1,y-1,x(j)+3.1,y-1,'#FFFFFF',1.15)
                if v>0:line(x(j),y-4.1,x(j),y+2.1,'#FFFFFF',1.15)
            else:
                c.setStrokeColor(HexColor('#ADBCBF'))
                c.setLineWidth(.9)
                c.circle(x(j),792-y+1,4.5,fill=0,stroke=1)
            s=str(v)
            text(x(j)+stringWidth(s,'Helvetica',9.6)/2,y+19,s,'Helvetica',9.6,ink if v else tone,True)
        if i<2:line(63,y+35,549,y+35,'#D9E1E2',.5)
    text(63,557,'Signed numerators of twice the symmetric covariance. Each row has its own divisor.','Helvetica',10.6,slate)
    line(63,579,549,579)
    text(63,609,'The position correlation vanishes at distance three and returns at four.','Times-Roman',13.3)
    text(63,629,'The other entries reach even farther. A single zero cannot tell us where the','Times-Roman',13.3)
    text(63,649,'correlations end or how many observations it takes to cross the ring.','Times-Roman',13.3)
    text(63,681,'This finite calculation illustrates the algebra. The field argument is in Section 19.','Helvetica-Bold',10.55,ink)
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
            r=sp.run(['tectonic','--keep-logs','--outdir',t,'Spectrum.tex'],cwd=root,
                     env=env,capture_output=True,timeout=240)
            need(r.returncode==0,(r.stdout+r.stderr).decode(errors='replace')[-800:])
            log=(d/'Spectrum.log').read_text(encoding='utf-8',errors='replace')
            warnings=[s for s in log.splitlines() if re.search('Warning:|Underfull|Overfull|Missing character|undefined reference',s)]
            need(not warnings,warnings[:10])
            print('Typesetter diagnostics', [s for s in r.stderr.decode(errors='replace').splitlines() if 'error:' in s.lower() or 'warning:' in s.lower()][:3])
        doc=fitz.open(stream=(args.from_body or d/'Spectrum.pdf').read_bytes(),filetype='pdf')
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
            'subject':'Spectral moment thresholds for recovery at one time. Research program directed by Kirtus Justus.',
            'creator':'ReportLab and Tectonic','creationDate':"D:20261215000000+00'00'"})
        data=doc.tobytes(garbage=3,deflate=True,no_new_id=True)
        final=fitz.open(stream=data,filetype='pdf')
        observed=checkdoc(final)
        need(expected==observed,('link shift',expected-observed,observed-expected))
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_bytes(data)
        print('PASS',len(final),'pages',sum(observed.values()),'links',len(toc)+1,'bookmarks')
if __name__=='__main__':main()
