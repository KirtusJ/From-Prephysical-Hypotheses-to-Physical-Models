"""Typeset the working study. Needs Tectonic, ReportLab and PyMuPDF.
Usage from the directory containing Cones.tex:
  python -IBO -X utf8 checks/compose_cones.py
No host-specific fonts or pre-existing auxiliary files are assumed.
"""
import sys, os, tempfile, io, re, collections, argparse, subprocess as sp
from pathlib import Path
import pymupdf as fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
root=Path(__file__).resolve().parents[1]
title='How fast does vacuum entanglement decay?'
name='Q5 - '+title[:-1]+'.pdf'
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def cover():
    b=io.BytesIO()
    c=canvas.Canvas(b,pagesize=(612,792),pageCompression=1,invariant=1)
    ink='#162B41'
    slate='#475A71'
    hair='#ACBEBB'
    green='#185C86'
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
    text(549,61,'Q5    /    WORKING STUDY','Helvetica-Bold',9.25,slate,True)
    line(63,77,549,77)
    text(61,151,'How fast does vacuum','Times-Bold',40)
    text(61,197,'entanglement decay?','Times-Bold',40)
    text(63,237,'What two separated laboratories can transfer to finite records','Helvetica',13.5,slate)
    text(63,288,'TWO SPACELIKE REGIONS','Helvetica-Bold',9.5,green)
    text(549,288,'Space and time in units of the radius','Helvetica',9.5,slate,True)
    line(63,301,549,301)
    import json
    data=json.loads((root/'checks/diamonds.json').read_text('utf8'))
    rows=data['d=65/8']
    need([r['s'] for r in rows]==[0,1,2],'field order')
    length=8.125
    a=43.5
    x0,y0=306-length*a/2,392
    x1=x0+length*a
    for x in (x0,x1):
        c.setFillColor(HexColor('#DFEFF5'))
        p=c.beginPath()
        p.moveTo(x-a,792-y0)
        for i,j in [(0,-1),(1,0),(0,1),(-1,0)]:p.lineTo(x+a*i,792-y0-a*j)
        c.setStrokeColor(HexColor(green))
        c.setLineWidth(1.25)
        c.drawPath(p,stroke=1,fill=1)
        line(x,y0-a+2,x,y0+a-2,green,.55)
    line(68,y0,544,y0,slate,.65)
    for x in (x0,x1):
        dot(x,y0,ink,2.5)
        line(x,441,x,463,hair,.75)
    line(x0,455,x1,455,green,.85)
    for x,t in [(x0,1),(x1,-1)]:
        for v in [-1,1]:line(x,455,x+t*6,455+v*2.6,green,.85)
    text(x0-22,335,'Laboratory A','Helvetica-Bold',9.2)
    text(x1-22,335,'Laboratory B','Helvetica-Bold',9.2)
    text(207,383,'Equal-time slice through the centers','Helvetica',10.5,slate)
    text(262,474,'8.125 radii apart','Helvetica-Bold',10.6,green)
    text(63,518,'SUPREMUM OF LOGARITHMIC NEGATIVITY','Helvetica-Bold',9.5,green)
    text(549,518,'All channels, rounded','Helvetica',9.5,slate,True)
    line(63,530,549,530)
    for i,(lab,row) in enumerate(zip(['Scalar','Electromagnetic','Free helicity two'],rows)):
        lo,hi=map(float,row['log_negativity'])
        def split(n):return f'{n:.2e}'.split('e')
        need(split(lo)==split(hi),'rounding')
        coef,power=split(lo)
        x=63+i*168
        text(x,553,lab,'Helvetica',10.75,slate)
        v=coef+' × 10'
        text(x,584,v,'Times-Bold',21)
        text(x+stringWidth(v,'Times-Bold',21)+1,575,power,'Times-Bold',12)
    line(63,603,549,603)
    text(63,630,'The two laboratories use only the vacuum of the indicated free massless field.','Times-Roman',13)
    text(63,651,'The values are theoretical suprema over local readouts, in natural logarithms.','Times-Roman',13)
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
            r=sp.run(['tectonic','--keep-logs','--outdir',t,'Cones.tex'],cwd=root,
                     env=env,capture_output=True,timeout=240)
            need(r.returncode==0,(r.stdout+r.stderr).decode(errors='replace')[-800:])
            log=(d/'Cones.log').read_text(encoding='utf-8',errors='replace')
            warnings=[s for s in log.splitlines() if re.search('Warning:|Underfull|Overfull|Missing character|undefined reference',s)]
            need(not warnings,warnings[:10])
            print('Typesetter diagnostics', [s for s in r.stderr.decode(errors='replace').splitlines() if 'error:' in s.lower() or 'warning:' in s.lower()][:3])
        doc=fitz.open(stream=(args.from_body or d/'Cones.pdf').read_bytes(),filetype='pdf')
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
            'subject':'Free massless fields, local quantum records and the distance law for vacuum entanglement. Research program directed by Kirtus Justus.',
            'creator':'ReportLab and Tectonic','creationDate':"D:20261214000000+00'00'"})
        data=doc.tobytes(garbage=3,deflate=True,no_new_id=True)
        final=fitz.open(stream=data,filetype='pdf')
        observed=checkdoc(final)
        need(expected==observed,('link shift',expected-observed,observed-expected))
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_bytes(data)
        print('PASS',len(final),'pages',sum(observed.values()),'links',len(toc)+1,'bookmarks')
if __name__=='__main__':main()
