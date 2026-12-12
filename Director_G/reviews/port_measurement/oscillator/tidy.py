"""Check the (4) to (5) delta and both standalone PDFs. No persistent PDF edits.
Usage: python -BO tidy.py old.zip new.zip timed.pdf static.pdf
Requires PyMuPDF, NumPy and SciPy. Only the pinned validator runs in a temporary directory.
"""
from pathlib import Path as P
import hashlib, json, os, re, sys, subprocess, tempfile, zipfile
import pymupdf as pdf
from guard4 import audit,require
def sha(a):return hashlib.sha256(a).hexdigest()
glyphs={'parenleftbig':40,'parenrightbig':41,'parenleftBig':40,'parenrightBig':41,
    'parenleftbigg':40,'parenrightbigg':41,'parenleftBigg':40,'parenrightBigg':41,
    'bracketleftbig':91,'bracketrightbig':93,'vextendsingle':0x23D0,'vextenddouble':0x2016,
    'summationtext':0x2211,'summationdisplay':0x2211,'producttext':0x220F,'productdisplay':0x220F,
    'integraltext':0x222B,'integraldisplay':0x222B,
    'radicalbig':0x221A,'radicalBig':0x221A,'radicalbigg':0x221A,'radicalBigg':0x221A}
def inspect(data):
    doc=pdf.open(stream=data,filetype='pdf')
    def controls(f):
        out={}
        for p in f:
            bad=[ord(c) for b in p.get_text('dict')['blocks'] for line in b.get('lines',[])
                 for s in line['spans'] for c in s['text'] if ord(c)<32]
            if bad:out[p.number+1]=bad
        return out
    def raster(f):return [sha(p.get_pixmap(matrix=pdf.Matrix(1.5,1.5)).samples) for p in f]
    before=raster(doc)
    out=dict(pages=len(doc),sha=sha(data),title=doc.metadata['title'],author=doc.metadata['author'],
             subject=doc.metadata['subject'],controls=controls(doc))
    require(out['author']=='Kirtus Justus' and out['title'] and out['subject'],'metadata')
    ids={font[0] for p in doc for font in p.get_fonts() if 'LMMathExtension' in font[3]}
    require(len(ids)==1,'extension font')
    font=ids.pop()
    def ref(s):return int(doc.xref_get_key(font,s)[1].split()[0])
    fontmap=ref('ToUnicode')
    codes=doc.xref_object(ref('Encoding')).split('/Differences [')[1].split(']')[0].split()
    new=[]
    for s in codes:
        if s.isdigit():k=int(s);continue
        if s[1:] in glyphs:
            new.append(f'<{k:02X}> <{glyphs[s[1:]]:04X}>')
        k+=1
    raw=doc.xref_stream(fontmap).decode()
    require('20 beginbfchar' in raw and len(new)>0,'expected CMap')
    txt=raw.replace('20 beginbfchar',f'{20+len(new)} beginbfchar\n'+'\n'.join(new))
    doc.update_stream(fontmap,txt.encode())
    alt=pdf.open(stream=doc.tobytes(),filetype='pdf')
    out.update(after=controls(alt),pixel_identical=before==raster(alt))
    require(not out['after'] and out['pixel_identical'],'CMap regression')
    return out
def run(old,new,timed,static):
    report=dict(old=sha(old.read_bytes()),new=sha(new.read_bytes()),extractor=pdf.VersionBind)
    require(report['old']=='3bb78b9c4abdabcba3d13bb969ae42a10adc5b19e4bed804bdb914f24f06bf84','original')
    require(report['new']=='c693637a9f79e060bea7c208b0809251a6376b1891eb43ad30af092b79ab5799','tidied')
    with zipfile.ZipFile(old) as y,zipfile.ZipFile(new) as z,tempfile.TemporaryDirectory() as td:
        d=P(td)
        names=z.namelist()
        require(z.testzip() is None and set(names)==set(y.namelist()) and len(names)==len(set(names))==32,'CRC/files')
        manifest=[l.split('  ',1) for l in z.read('SHA256SUMS.txt').decode().splitlines()]
        require(len(manifest)==31 and {n for h,n in manifest}==set(names)-{'SHA256SUMS.txt'},'manifest')
        for h,n in manifest:
            require((d/n).resolve().is_relative_to(d.resolve()) and sha(z.read(n))==h,n)
        diff=[n for n in names if y.read(n)!=z.read(n)]
        report['changed']=diff
        require(len(diff)==5 and 'SHA256SUMS.txt' in diff,'delta count')
        require(sum(n.endswith('.tex') for n in diff)==2 and sum(n.endswith('.pdf') for n in diff)==2,'delta types')
        for n in diff:
            if n.endswith('.tex'):
                bodies=[f.read(n).split(b'\\begin{document}',1)[1] for f in (y,z)]
                require(bodies[0]==bodies[1],n)
            if n.endswith('.pdf'):
                require(z.read(n)==(timed if n.startswith('Port_') else static).read_bytes(),n)
                report[n]=inspect(z.read(n))
        z.extractall(d)
        def validate():
            return subprocess.run([sys.executable,'-BO','verify_packet.py'],cwd=d,capture_output=True,
                    env=dict(os.environ,OPENBLAS_NUM_THREADS='1',PYTHONUTF8='1')).returncode==0
        require(validate(),'validator')
        p=d/'results/two_mode_oscillator_results.json'
        orig=p.read_bytes()
        audit(json.loads(orig))
        report['adverse']={}
        for case in ['empty_ramp','flip35']:
            a=json.loads(orig)
            if case=='empty_ramp':a['steering_and_chsh_H2']['switch_off_ramp_sig010']={}
            else:
                r=a['parity_loss_squeezing_H2']['1.00']['by_loss']['0.35']
                r['B_2mode']=r['B_xonly']
                r['CHSH_2mode']=r['CHSH_xonly']
            p.write_text(json.dumps(a))
            result={'packet_accepted':validate()}
            try:audit(a)
            except RuntimeError as e:result['supplement_rejected']=str(e)
            else:raise RuntimeError(case)
            report['adverse'][case]=result
        print(report['adverse'])
    P('lm-audit.tex').write_text('% Optional after glyphtounicode, before document. Partial glyph coverage.\n'+
        ''.join('\\pdfglyphtounicode{'+k+'}{%04X}\n'%v for k,v in glyphs.items()))
    P('tidy.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':run(*map(P,sys.argv[1:]))
