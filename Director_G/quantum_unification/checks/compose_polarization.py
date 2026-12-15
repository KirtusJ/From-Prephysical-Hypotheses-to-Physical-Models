"""Typeset the working study. Needs Tectonic, ReportLab and PyMuPDF.
Usage from the directory containing Polarization.tex:
  python -IBO -X utf8 checks/compose_polarization.py
No host-specific fonts or pre-existing auxiliary files are assumed.
"""
import sys, os, tempfile, io, re, collections, argparse, subprocess as sp
from pathlib import Path
import pymupdf as fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
root=Path(__file__).resolve().parents[1]
title="How much wave energy hides entanglement?"
name='Q12 - '+title[:-1]+'.pdf'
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
    text(549,61,'Q12    /    WORKING STUDY','Helvetica-Bold',9.25,slate,True)
    line(63,77,549,77)
    text(61,143,'How much wave energy','Times-Bold',38)
    text(61,186,'hides entanglement?','Times-Bold',38)
    text(63,222,'Polarization counts and unread modes in a model of gravity','Helvetica',13.2,slate)
    warm='#A13D24'
    faint='#BBCBCF'
    text(63,268,'WHEN THE COUNT TEST FALLS SILENT','Helvetica-Bold',10,green)
    text(549,268,'Eight quanta per direction   /   Theorem 7','Helvetica',10.4,slate,True)
    line(63,281,549,281)
    import json
    data=json.loads((root/'checks'/'polar.json').read_bytes())
    denom=data['denominator']
    entry=lambda v:sum(v)/(2*denom)
    vacuum=entry(data['vacuum_score'])
    slope=entry(data['loss_per_k'])
    intercept=entry(data['first_miss_in_units_of_k'])
    points=sorted((2*max(min(l,32-l),min(r,32-r)),entry(v)) for l,r,v in data['scores'])
    need(len(points)==512 and 1.0339<intercept<1.034 and abs(vacuum-slope*intercept)<5e-15,'count inputs')
    for l,r,(_,hi) in data['scores']:
        charge=2*max(min(l,32-l),min(r,32-r))
        need(hi>=data['vacuum_score'][0]-data['loss_per_k'][1]*charge,'loss envelope')
    x=lambda n:111+422*n/32
    y=lambda score:332-510*score
    text(64,305,'Mean score','Helvetica-Bold',10,ink)
    dot(296,301,slate,2.25)
    text(304,305,'Single charge pair','Helvetica',9.8,slate)
    line(400,301,417,301,warm,1.8)
    text(423,305,'Lowest score up to 16k','Helvetica',9.8,warm)
    for v in [.0,-.1,-.2,-.3]:
        text(96,y(v)+3,format(v,'.1f').replace('0.0','0'),'Helvetica',9.8,slate,True)
        line(x(0),y(v),x(32),y(v),ink if v==0 else faint,.85 if v==0 else .48)
    line(x(0),y(.037),x(0),y(-.376),hair,.7)
    line(x(0),y(-.376),x(32),y(-.376),hair,.7)
    for n in range(0,33,4):
        line(x(n),y(-.376),x(n),y(-.376)+4,hair,.65)
        text(x(n)-2.65*len(str(n)),y(-.376)+18,str(n),'Helvetica',9.8,slate)
    text(244,568,'Unread energy in units of k','Helvetica-Bold',10.8,ink)
    for n,v in sorted(set(points)):dot(x(n),y(v),slate,1.74)
    line(x(0),y(vacuum),x(16),y(vacuum-16*slope),warm,1.85)
    for n in (0,intercept,16):dot(x(n),y(vacuum-slope*n),warm,3.3)
    line(x(intercept)+3,y(0)-3,137,315,warm,.8)
    text(141,316,'First zero at 1.034','Helvetica-Bold',10.1,warm)
    line(63,587,549,587)
    text(63,614,'A small chance of a large unread charge can defeat this count test. The','Times-Roman',13.1)
    text(63,633,'line mixes the vacuum with a charge of eight in each direction. Each point','Times-Roman',13.1)
    text(63,652,'uses the least energy for its charge class. Equal scores can overlap.','Times-Roman',13.1)
    text(63,682,'Making the full state separable costs at least 21.25 times the lowest unread frequency k.','Helvetica-Bold',10.45,ink)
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
            r=sp.run(['tectonic','--keep-logs','--outdir',t,'Polarization.tex'],cwd=root,
                     env=env,capture_output=True,timeout=240)
            need(r.returncode==0,(r.stdout+r.stderr).decode(errors='replace')[-800:])
            log=(d/'Polarization.log').read_text(encoding='utf-8',errors='replace')
            warnings=[s for s in log.splitlines() if re.search('Warning:|Underfull|Overfull|Missing character|undefined reference',s)]
            need(not warnings,warnings[:10])
            print('Typesetter diagnostics', [s for s in r.stderr.decode(errors='replace').splitlines() if 'error:' in s.lower() or 'warning:' in s.lower()][:3])
        doc=fitz.open(stream=(args.from_body or d/'Polarization.pdf').read_bytes(),filetype='pdf')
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
            'subject':'Entanglement, polarization counts and unobserved modes in a reduced torus model. Research program directed by Kirtus Justus.',
            'creator':'ReportLab and Tectonic','creationDate':"D:20261215000000+00'00'"})
        data=doc.tobytes(garbage=3,deflate=True,no_new_id=True)
        final=fitz.open(stream=data,filetype='pdf')
        observed=checkdoc(final)
        need(expected==observed,('link shift',expected-observed,observed-expected))
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_bytes(data)
        print('PASS',len(final),'pages',sum(observed.values()),'links',len(toc)+1,'bookmarks')
if __name__=='__main__':main()
