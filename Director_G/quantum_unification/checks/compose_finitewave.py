"""Typeset the working study. Needs Tectonic, ReportLab and PyMuPDF.
Usage from the directory containing FiniteWave.tex:
  python -IBO -X utf8 checks/compose_finitewave.py
No host-specific fonts or pre-existing auxiliary files are assumed.
"""
import sys, os, tempfile, io, re, collections, argparse, subprocess as sp
from pathlib import Path
import pymupdf as fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
root=Path(__file__).resolve().parents[1]
title="How many readings locate hidden changes in spacetime?"
name='Q8B - '+title[:-1]+'.pdf'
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
    text(549,61,'Q8.B    /    WORKING STUDY','Helvetica-Bold',9.25,slate,True)
    line(63,77,549,77)
    text(61,145,'How many readings locate','Times-Bold',37)
    text(61,190,'hidden changes in spacetime?','Times-Bold',37)
    text(63,230,'One prepared field, one final time and a finite set of correlations','Helvetica',13.4,slate)
    warm='#A5492A'
    text(63,280,'UNORDERED PULSES','Helvetica-Bold',9.5,green)
    text(549,280,'Real readings required on families allowing exchanges','Helvetica',9.5,slate,True)
    line(63,292,549,292)
    text(63,313,'Pulses','Helvetica-Bold',9.5,slate)
    text(549,313,'Bounds','Helvetica-Bold',9.5,slate,True)
    def loc(n):return 119+5.78*n
    for j in range(0,61,10):
        u=loc(j)
        text(u-stringWidth(str(j),'Helvetica',9.2)/2,313,str(j),'Helvetica',9.2,slate)
        line(u,322,u,548,'#DFE6E8',.55)
    for k in range(1,9):
        y=336+(k-1)*28.7
        a=8*k-3*k.bit_count()
        b=8*k-3
        text(76,y+3.5,str(k),'Helvetica-Bold',10.5)
        line(loc(0),y,loc(5*k),y,'#BBCECD',2)
        line(loc(5*k),y,loc(a),y,'#749B96',1)
        x=loc(5*k)
        line(x,y-4,x,y+4,slate,1.05)
        if a==b:
            dot(loc(a),y,green,3.8)
            text(549,y+3.5,str(a),'Helvetica-Bold',10.8,green,True)
        else:
            line(loc(a),y,loc(b),y,warm,2.5)
            for v in [a,b]:dot(loc(v),y,warm,2.6)
            text(549,y+3.5,str(a)+' to '+str(b),'Helvetica-Bold',10.5,warm,True)
    dot(68,571,green,3.4)
    text(80,574,'Sharp count','Helvetica',9.9)
    line(176,571,195,571,warm,2.5)
    for xx in [176,195]:dot(xx,571,warm,2.5)
    text(205,574,'Gap between bounds','Helvetica',9.9)
    line(392,571,408,571,'#BBCECD',2)
    line(408,567,408,575,slate,1)
    text(418,574,'Parameter count','Helvetica',9.9)
    text(63,609,'WHY TWO PULSES TAKE THIRTEEN READINGS','Helvetica-Bold',9.5,green)
    line(63,620,549,620)
    text(63,642,'A pulse has five unknowns. Ten readings suffice for two if a fixed projection keeps','Helvetica',11)
    text(63,659,'them apart. Allow the locations to exchange freely and the minimum rises to thirteen.','Helvetica',11)
    text(63,676,'Each reading is an expectation. Its estimation can take many repetitions.','Helvetica',11)
    line(63,704,549,704)
    text(63,725,'Kirtus Justus, program director     /     OpenAI Codex, analysis and verification','Helvetica',9.8,slate)
    text(549,725,'14 December 2026','Helvetica',9.8,slate,True)
    c.showPage()
    c.save()
    return buf.getvalue()
def illustrations(doc):
    """Add three vector diagrams. All coordinates here use an upper-left origin."""
    ink,green,slate,warm,hair='#162B41','#07685C','#475A71','#A5492A','#ACBEBB'
    specs=[(7,521,'What the two waves measure'),(23,498,'When both first positions coincide'),
           (45,548,'Two regular pulses with the same data')]
    for pg,top,label in specs:
        p=doc[pg-1]
        need(label in p.get_text(),('wrong section',pg))
        bs=[b for b in p.get_text('blocks') if 69 <= b[1]<739]
        need(max(b[3] for b in bs)+10<top,('insufficient room',pg))
        dst=io.BytesIO()
        c=canvas.Canvas(dst,pagesize=(612,792),pageCompression=1,invariant=1)
        def text(x,y,s,size=10,font='Helvetica',tone=ink,align='left',end=537):
            w=stringWidth(s,font,size)
            a=x-{'left':0,'right':w,'center':w/2}[align]
            need(73<a and a+w<end+1 and y+top<=712,('label',s,w,pg))
            c.setFillColor(HexColor(tone));c.setFont(font,size)
            c.drawString(a,792-top-y,s)
        def line(x,y,a,b,color=hair,width=.6):
            c.setStrokeColor(HexColor(color));c.setLineWidth(width)
            c.line(x,792-top-y,a,792-top-b)
        def dot(x,y,r,color=green):
            c.setFillColor(HexColor(color));c.circle(x,792-top-y,r,stroke=0,fill=1)
        def rect(x,y,w,h,color):
            c.setFillColor(HexColor(color));c.rect(x,792-top-y-h,w,h,stroke=0,fill=1)
        def head(a,b):
            line(74,0,537,0)
            text(74,17,a,9.7,'Helvetica-Bold',green)
            text(537,17,b,9.7,'Helvetica',slate,'right')
        if pg==7:
            head('WHERE THE SIGNAL ARRIVES','Terminal slice at time 5')
            # The union of spheres from |x|<1, 1<t<3 has radii in (1,5).
            x,y=165,104
            dot(x,y,79,'#EDF2F4')
            dot(x,y,60,'#B0DCD3')
            dot(x,y,12,'#EDF2F4')
            dot(x,y,2,ink)
            dot(x+50,y-56,4.2,warm)
            line(x,y,x+60,y,slate,.8)
            for j in (1,5):
                z=x+12*j
                line(z,y-3,z,y+3,slate,.8)
                text(z,y+15,str(j),9.5,'Helvetica-Bold',ink,'center')
            text(273,48,'Near tests',11,'Helvetica-Bold',green)
            text(273,65,'The green annulus is a section of the spherical')
            text(273,79,'shell in which the final field can change.')
            text(273,107,'Remote reference',11,'Helvetica-Bold',warm)
            text(273,124,'The dot marks a possible aperture outside radius 5.')
            text(273,138,'There the past cone misses the active region.')
            text(273,164,'Distances use the spatial matter coordinates.',9.5,'Helvetica-Oblique',slate)
        elif pg==23:
            head('A PAIR THE REDUCED TESTS CANNOT SEPARATE','Unit weights and w = 0')
            rect(74,34,463,24,'#E8F0EE')
            for l,u in [(98,'List'),(203,'Locations in z'),(315,'[z]'),(372,'[z³]'),(465,'[w³ - z²]')]:
                text(l,50,u,10,'Helvetica-Bold',slate,'center')
            for j,dist in enumerate([1,2]):
                y=80+37*j
                text(98,y+3,'AB'[j],11,'Helvetica-Bold',ink,'center')
                line(148,y,258,y)
                for a in range(-2,3):
                    z=203+24*a
                    line(z,y-3,z,y+3)
                    if j:text(z,y+19,str(a),9.3,'Helvetica',slate,'center')
                for sign in [-1,1]:dot(203+sign*24*dist,y,4.1,green)
                for a in [315,372]:text(a,y+3,'0',10.7,'Helvetica',ink,'center')
                text(465,y+3,str(-2*dist*dist),11,'Helvetica-Bold',warm,'center')
            line(74,151,537,151)
            text(74,170,'Every positive power of w vanishes. The last column retains the second z moment.',10.1)
        elif pg==45:
            head('TWO INPUTS ON OPPOSITE SIDES OF THE TURN','Loss from the peak, in millionths')
            # The maximum occurs at beta/a^2. Scale only the ordinate.
            a=5/256
            beta=1/4096
            mid=beta/a**2
            def xy(r):
                return 105+2350*(r-.56),128-32*1e6*a*a*(r-mid)**2
            for j in range(3):
                y=128-32*j
                line(105,y,481,y,'#D0DCDE',.6)
                text(94,y+3,str(j),9.5,'Helvetica',slate,'right')
            for i in range(5):
                r=.56+i*.04
                z=xy(r)[0]
                line(z,128,z,132)
                text(z,145,f'{r:.2f}',9.5,'Helvetica',slate,'center')
            text(501,145,'r',10,'Helvetica-Oblique')
            path=c.beginPath()
            def plotxy(r):
                x,y=xy(r)
                return x,792-top-y
            path.moveTo(*plotxy(.56))
            for i in range(1,161):path.lineTo(*plotxy(.56+i*.001))
            c.setLineWidth(1.6);c.setStrokeColor(HexColor(green));c.drawPath(path,stroke=1)
            xa,ya=xy(3/5);xb,yb=xy(17/25)
            need(abs(ya-yb)<1e-8 and xa<xy(mid)[0]<xb,'alias geometry')
            line(xa,ya,xb,yb,warm,1.25)
            for z in [xa,xb]:dot(z,ya,3.6,warm)
            text(293,ya-10,'Same reading',10,'Helvetica-Bold',warm,'center')
            text(74,163,'The slope changes sign between the two marked inputs. Neither slope is zero.',9.8,'Helvetica',slate)
        c.showPage();c.save()
        panel=fitz.open(stream=dst.getvalue(),filetype='pdf')
        bounds=fitz.Rect(73,top-1,539,713)
        for shape in panel[0].get_drawings():
            r=shape['rect']
            need(bounds.x0<=r.x0<=r.x1<=bounds.x1 and bounds.y0<=r.y0<=r.y1<=bounds.y1,('figure extent',pg,r))
        p.show_pdf_page(p.rect,panel,0,overlay=False)
        panel.close()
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
            r=sp.run(['tectonic','--keep-logs','--outdir',t,'FiniteWave.tex'],cwd=root,
                     env=env,capture_output=True,timeout=240)
            need(r.returncode==0,(r.stdout+r.stderr).decode(errors='replace')[-800:])
            log=(d/'FiniteWave.log').read_text(encoding='utf-8',errors='replace')
            warnings=[s for s in log.splitlines() if re.search('Warning:|Underfull|Overfull|Missing character|undefined reference',s)]
            need(not warnings,warnings[:10])
            print('Typesetter diagnostics', [s for s in r.stderr.decode(errors='replace').splitlines() if 'error:' in s.lower() or 'warning:' in s.lower()][:3])
        doc=fitz.open(stream=(args.from_body or d/'FiniteWave.pdf').read_bytes(),filetype='pdf')
        toc=doc.get_toc()
        expected=collections.Counter()
        for p in doc:
            for link in p.get_links():
                key=link['uri'] if link['kind']==fitz.LINK_URI else link['page']+1
                expected[key]+=1
        first=fitz.open(stream=cover(),filetype='pdf')
        doc.insert_pdf(first,start_at=0)
        illustrations(doc)
        doc.set_toc([[1,'Cover',1]]+[[l,n,i+1] for l,n,i in toc])
        doc.set_metadata({'title':title,'author':'OpenAI Codex, working research supplement',
            'subject':'How exchange symmetry and access to the field determine the number of required measurements. Research program directed by Kirtus Justus.',
            'creator':'ReportLab and Tectonic','creationDate':"D:20261214000000+00'00'"})
        data=doc.tobytes(garbage=3,deflate=True,no_new_id=True)
        final=fitz.open(stream=data,filetype='pdf')
        observed=checkdoc(final)
        need(expected==observed,('link shift',expected-observed,observed-expected))
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_bytes(data)
        print('PASS',len(final),'pages',sum(observed.values()),'links',len(toc)+1,'bookmarks')
if __name__=='__main__':main()
