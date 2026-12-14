"""Typeset the working study. Needs Tectonic, ReportLab and PyMuPDF.
Usage from the directory containing Layer.tex:
  python -IBO -X utf8 checks/compose_layer.py
No host-specific fonts or pre-existing auxiliary files are assumed.
"""
import sys, os, tempfile, io, re, collections, argparse, subprocess as sp
from pathlib import Path
import pymupdf as fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
root=Path(__file__).resolve().parents[1]
title='How many coherent settings does a detector need?'
name='Q6 - '+title[:-1]+'.pdf'
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def cover():
    b=io.BytesIO()
    c=canvas.Canvas(b,pagesize=(612,792),pageCompression=1,invariant=1)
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
    text(549,61,'Q6    /    WORKING STUDY','Helvetica-Bold',9.25,slate,True)
    line(63,77,549,77)
    text(61,145,'How many coherent settings','Times-Bold',37)
    text(61,190,'does a detector need?','Times-Bold',37)
    text(63,231,'Energy, binary interactions and the cost of a quiet quantum register','Helvetica',13.1,slate)
    warm='#A5492A'
    text(63,286,'FALSE COUNTS ON VACUUM INPUT','Helvetica-Bold',9.5,green)
    text(549,286,'Six rings, equal numbers of angles','Helvetica',9.5,slate,True)
    line(63,298,549,298)
    import json,math
    data=json.loads((root/'checks/layer.json').read_text('utf8'))
    rows=data['false_excitation_by_angles']
    flags=data['PPT_by_weight_angles_44_to_64']['3']
    need(len(rows)==len(flags)==11,'fixtures')
    text(64,323,'Log probability (base 10)','Helvetica',9.2,slate)
    for v in (24,28,32,36,40):
        ypos=340+(v-24)*10.3
        text(87,ypos+3,'-'+str(v),'Helvetica',9.5,slate,True)
        line(96,ypos,543,ypos,'#D1E0E0',.65)
    for i,(a,flag) in enumerate(zip(range(44,65,2),flags)):
        x=110+42*i
        y=340+(-math.log10(float(rows[str(a)][0]))-24)*10.3
        tone=warm if flag=='PPT' else green
        need(335<y<520 and flag in ('PPT','NPT'),'point')
        text(x-5.3,539,str(a),'Helvetica',9.5,slate)
        dot(x,y,tone,4.0)
        if flag=='PPT':dot(x,y,'#FFFFFF',2.35)
    line(96,523,543,523,slate,.65)
    text(280,559,'Angles per ring','Helvetica-Bold',10)
    dot(320,320,warm,3.4)
    dot(320,320,'#FFFFFF',1.85)
    text(329,323,'Separable output','Helvetica',9.4,ink)
    dot(433,320,green,3.4)
    text(442,323,'Entangled output','Helvetica',9.4,ink)
    text(63,606,'ONE HELICITY-TWO MODE PAIR','Helvetica-Bold',9.5,green)
    text(549,606,'Center distance of 8.125 radii','Helvetica',9.5,slate,True)
    line(63,618,549,618)
    text(63,641,'At 48 angles the false counts still obscure the correlations. At 50 the qubits','Times-Roman',12.7)
    text(63,659,'are entangled in the model. Each dot represents a distinct detector design.','Times-Roman',12.7)
    line(63,704,549,704)
    text(63,725,'Kirtus Justus, program director     /     OpenAI Codex, analysis and verification','Helvetica',9.8,slate)
    text(549,725,'14 December 2026','Helvetica',9.8,slate,True)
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
            r=sp.run(['tectonic','--keep-logs','--outdir',t,'Layer.tex'],cwd=root,
                     env=env,capture_output=True,timeout=240)
            need(r.returncode==0,(r.stdout+r.stderr).decode(errors='replace')[-800:])
            log=(d/'Layer.log').read_text(encoding='utf-8',errors='replace')
            warnings=[s for s in log.splitlines() if re.search('Warning:|Underfull|Overfull|Missing character|undefined reference',s)]
            need(not warnings,warnings[:10])
            print('Typesetter diagnostics', [s for s in r.stderr.decode(errors='replace').splitlines() if 'error:' in s.lower() or 'warning:' in s.lower()][:3])
        doc=fitz.open(stream=(args.from_body or d/'Layer.pdf').read_bytes(),filetype='pdf')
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
            'subject':'Energy and finite controlled displacements for a local quantum detector. Research program directed by Kirtus Justus.',
            'creator':'ReportLab and Tectonic','creationDate':"D:20261214000000+00'00'"})
        data=doc.tobytes(garbage=3,deflate=True,no_new_id=True)
        final=fitz.open(stream=data,filetype='pdf')
        observed=checkdoc(final)
        need(expected==observed,('link shift',expected-observed,observed-expected))
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_bytes(data)
        print('PASS',len(final),'pages',sum(observed.values()),'links',len(toc)+1,'bookmarks')
if __name__=='__main__':main()
