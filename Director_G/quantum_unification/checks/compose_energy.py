"""Typeset the working study. Needs Tectonic, ReportLab and PyMuPDF.
Usage from the directory containing Energy.tex:
  python -IBO -X utf8 checks/compose_energy.py
No host-specific fonts or pre-existing auxiliary files are assumed.
"""
import sys, os, tempfile, io, re, collections, argparse, subprocess as sp
from pathlib import Path
import pymupdf as fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
root=Path(__file__).resolve().parents[1]
title='How much field energy does a vacuum detector need?'
name='Q7 - '+title[:-1]+'.pdf'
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
    text(549,61,'Q7    /    WORKING STUDY','Helvetica-Bold',9.25,slate,True)
    line(63,77,549,77)
    text(61,145,'How much field energy does','Times-Bold',37)
    text(61,190,'a vacuum detector need?','Times-Bold',37)
    text(63,231,'A sharp limit on entanglement transfer by controlled displacements','Helvetica',13.1,slate)
    warm='#A5492A'
    text(63,282,'SHARE OF THE AVAILABLE SIGNAL','Helvetica-Bold',9.5,green)
    text(549,282,'Large separation, free massless fields','Helvetica',9.5,slate,True)
    line(63,295,549,295)
    import json,math
    rows=json.loads((root/'guest/logs/EnergyCost.json').read_text('utf8'))['payload']
    labels=[int(v.split()[-1]) for v in rows if ' percent ' in v]
    xs=[int(v.split()[-1])/1e5 for v in rows if ' lower ' in v]
    need(labels==[10,25,50,75,90,99] and len(xs)==6,'brackets')
    def fraction(b):
        q=math.sqrt(b/(2+b))
        return 2*b*math.exp(-2*math.atanh(q)/q)
    def pt(b):return 103+(math.log10(b)+1)*108
    def yp(f):return 523-f*198
    for share in [0,25,50,75,100]:
        y=yp(share/100)
        text(94,y+3,str(share)+'%','Helvetica',9.5,slate,True)
        line(103,y,535,y,hair,.65)
    for g in [.1,1,10,100,1000]:
        x=pt(g)
        line(x,325,x,523,hair,.4)
        t=str(g)
        text(x-stringWidth(t,'Helvetica',9.6)/2,539,t,'Helvetica',9.6,slate)
    p=c.beginPath()
    for j in range(601):
        b=10**(-1+j/150)
        (p.lineTo if j else p.moveTo)(pt(b),792-yp(fraction(b)))
    c.setStrokeColor(HexColor(green))
    c.setLineWidth(2.4)
    c.drawPath(p)
    for q,b in zip(labels,xs):
        need(fraction(b)<q/100<fraction(b+.00001),'threshold')
        x,y=pt(b),yp(q/100)
        dot(x,y,'#FFFFFF',5.2)
        dot(x,y,warm,3.5)
        if q in (50,90,99):
            tx=x-16 if q==50 else x-50 if q==90 else x-7
            ty=y-14 if q==50 else y-13 if q==90 else y+22
            label=f'{b:.2f}' if q<99 else f'{b:.1f}'
            text(tx,ty,label,'Helvetica-Bold',10.3,warm,q==99)
    text(203,562,'Scaled field energy per channel  (log scale)','Helvetica-Bold',10)
    text(63,607,'THE PRICE OF THE LAST FEW PERCENT','Helvetica-Bold',9.5,green)
    line(63,619,549,619)
    text(63,642,'Half the available signal costs about 4.32 units. Reaching 99% costs about 838.','Times-Roman',12.7)
    text(63,660,'Each unit itself grows with separation. The calculation leaves out the apparatus.','Times-Roman',12.7)
    line(63,704,549,704)
    text(63,725,'Kirtus Justus, program director     /     OpenAI Codex, analysis and verification','Helvetica',9.8,slate)
    text(549,725,'14 December 2026','Helvetica',9.8,slate,True)
    c.showPage()
    c.save()
    # Check the painted path in PDF page coordinates against all bracket markers.
    pdf=fitz.open(stream=buf.getvalue(),filetype="pdf")
    [curve]=[d['items'] for d in pdf[0].get_drawings() if len(d['items'])==600]
    for t,a,b in curve:
        need(t=='l' and 102.99<=a.x<b.x<=535.01 and 325<=b.y<a.y<=523,'direction')
    for q,b in zip(labels,xs):
        x=pt(b)
        _,v,w=next(p for p in curve if p[1].x<=x<=p[2].x)
        need(abs(v.y+(w.y-v.y)*(x-v.x)/(w.x-v.x)-yp(q/100))<0.002,'curve vs marker')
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
            r=sp.run(['tectonic','--keep-logs','--outdir',t,'Energy.tex'],cwd=root,
                     env=env,capture_output=True,timeout=240)
            need(r.returncode==0,(r.stdout+r.stderr).decode(errors='replace')[-800:])
            log=(d/'Energy.log').read_text(encoding='utf-8',errors='replace')
            warnings=[s for s in log.splitlines() if re.search('Warning:|Underfull|Overfull|Missing character|undefined reference',s)]
            need(not warnings,warnings[:10])
            print('Typesetter diagnostics', [s for s in r.stderr.decode(errors='replace').splitlines() if 'error:' in s.lower() or 'warning:' in s.lower()][:3])
        doc=fitz.open(stream=(args.from_body or d/'Energy.pdf').read_bytes(),filetype='pdf')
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
            'subject':'Optimal vacuum entanglement transfer at finite field energy. Research program directed by Kirtus Justus.',
            'creator':'ReportLab and Tectonic','creationDate':"D:20261214000000+00'00'"})
        data=doc.tobytes(garbage=3,deflate=True,no_new_id=True)
        final=fitz.open(stream=data,filetype='pdf')
        observed=checkdoc(final)
        need(expected==observed,('link shift',expected-observed,observed-expected))
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_bytes(data)
        print('PASS',len(final),'pages',sum(observed.values()),'links',len(toc)+1,'bookmarks')
if __name__=='__main__':main()
