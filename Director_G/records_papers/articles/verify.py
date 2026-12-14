"""Check the articles, then replay the independent calculations in a temporary folder."""
from pathlib import Path
import subprocess as sp
import sys, csv, hashlib, re, shutil, tempfile, json
import pymupdf as fitz
sys.dont_write_bytecode=True
root=Path(__file__).resolve().parent
def need(b,t):
    if not b:raise ValueError(t)
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
manifest=root/'SHA256SUMS'
need(manifest.is_file(),'missing SHA256SUMS')
if manifest.is_file():
    seen=set()
    for s in manifest.read_text(encoding='utf8').splitlines():
        h,n=s.split('  ',1)
        f=root/n
        need(root in f.resolve().parents and n not in seen and sha(f)==h,n)
        seen.add(n)
    need(seen=={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p!=manifest},'payload list')
    print('Verified',len(seen),'package digests')
def parse_guest(kind,size,app,rows):
    lines=(root/'evidence'/(kind+'_results.txt')).read_text(encoding='utf8').splitlines()
    need(len(lines)==rows+3 and lines[0].startswith('running image ') and
         lines[1].startswith('starting Research ('+str(size)+' bytes, SHA-256 '),'guest header '+kind)
    need(re.findall(r'SHA-256[: ]+([a-f0-9]{64})','\n'.join(lines))==
       ['52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550',app],kind+' guest identity')
    need([i for i,s in enumerate(lines) if s.startswith('Research ended')]==[len(lines)-1]
       and lines[-1].startswith('Research ended DONE: exit 0 after ') and
       not any(s.startswith(('FAIL','KERNEL STOPPED')) for s in lines),'guest status '+kind)
parse_guest('downstream',37688,'0d9fda4653d769130518725058bb9a6f1ca1c8071cac6ea794ebbd8af47fad3f',12)
parse_guest('cross',31680,'e9e8deb70eb7cc5070951ba46ca7f0e3be270eae3120c7e1652804e53b2c4f30',233)
parse_guest('film',16064,'95aa77dce59af8f513cc885664702c5a9190daa353e7057805b818240b9a3ec6',1928)
print('Recorded image, program, unique successful exit and size checked on all three archived runs')
def load(path):return json.loads(path.read_text(encoding='utf8'))
e=root/'evidence'
need(sha(root/'pins.json')=='8e83eee09ceb75966dab4dcee50185aa03b8083ffe44385ff230b27b2a058d2c','reviewed index')
pins=load(root/'pins.json')
need(sha(root/'proofs.json')==pins['proofs.json'],'reviewed inventory')
proof=load(root/'proofs.json')
for src,k,count in [('BlankReturn','blank',6),('ReturnRing','return',17),('InverseBlank',None,3),('Counterfactual',None,8),('Crossed',None,9),('LineRule',None,7),('Witness',None,4),('Identification',None,6),('Boundary',None,5),('Moving',None,3),('EdgeProof',None,4),('DecoderCheck',None,6),('PulseCertificate',None,11),('Allocation',None,11),('LateSign',None,6)]:
    ref=proof[src]
    path=e/(src+'.lean')
    need(sha(path)==ref['sha256'] and ref['mathlib']=='c44e0c8ee63ca166450922a373c7409c5d26b00b' and
         '4.19.0' in ref['lean'],'source or toolchain '+src)
    source=path.read_text(encoding='utf8')
    need(not re.search(r'\b(sorry|axiom|admit|native_decide)\b',source),src)
    if k:
        check=load(e/('check_'+k+'.json'))
        need(check==ref,'recorded proof '+src)
        inv=check['axioms']
    else:
        lines=(e/(src+'.log')).read_text(encoding='utf8').splitlines()
        inv={}
        for s in lines:
            m=re.fullmatch(r"'([^']+)' (?:depends on axioms: \[([^\]]+)\]|does not depend on any axioms)",s)
            need(m and m[1] not in inv,'log syntax or duplicate '+src)
            inv[m[1]]=m[2].split(', ') if m[2] else []
    need(inv==ref['axioms'] and len(inv)==count,'declarations '+src)
    for name,ax in inv.items():
        need(set(ax)<={'propext','Quot.sound','Classical.choice'} and
             re.search(r'\b(?:lemma|theorem)\s+'+re.escape(name.split('.')[-1])+r'\b',source),name)
    print(src,'reviewed names, axioms and bindings',len(inv))
for n,a,b in [('Returning',8,9),('Downstream',8,4),('Memory',21,17)]:
    doc=fitz.open(root/(n+'.pdf'))
    need(len(doc)==a and doc.metadata['author']=='Kirtus Justus',n)
    links=set()
    for p in doc:
        txt=p.get_text()
        need(len(txt)>1350 and 'RECORDS AND MEMORY' in txt and 'WORKING MANUSCRIPT' not in txt and '?.' not in txt and '??' not in txt and '\ufffd' not in txt,(n,p.number))
        for block in p.get_text('blocks'):
            need(block[0]>=34 and block[2]<580 and block[1]>16 and block[3]<778,(n,p.number,block))
        links.update(l['uri'] for l in p.get_links() if 'uri' in l)
    need(len(links)==b and all(l.startswith('https://') for l in links),links)
    print('PDF',n,a,'pages',len(links),'unique reference links')
    if n=='Memory':
        tokens=doc[-2].get_text().split()
        rows=list(csv.reader((root/'evidence/cross_schedule.csv').open(encoding='utf8')))[1:]
        need(len(rows)==36,'schedule length')
        for row in rows:
            key=row[0]+row[1]
            need(tokens.count(key)==1,key)
            i=tokens.index(key)
            need(tokens[i+1:i+7]==row[6:],key)
        print('216 printed centers match the schedule')
    if n=='Downstream':
        t=doc[4].get_text().replace('−','-')
        for r in ['0 0 M0 0 0 0 0 0','0 1 (-1,78,23) 0 0 0 1 1','1 0 M1 1 1 1 1 1','1 1 (1,3,61) 0 1 1 1 0']:
            need(''.join(r.split()) in ''.join(t.split()),r)
    compact=lambda s:''.join(s.replace('−','-').replace('\u00ad','').split())
    pdf=compact(''.join(p.get_text() for p in doc))
    tex=compact((root/(n+'.tex')).read_text(encoding='utf8')).replace('{,}',',')
    for key in {'Returning':['A reset passes a one-sided test','0.763385','Exact uniform calibration','Joint feasibility','A stronger calibration','A sharp inference from two lower limits','0.9512','0.6992','sharp answer is','0.968','only guessing is guaranteed','hold and undo on step eight'],
                'Downstream':['One observed history with four explanations','123,392 exported cells','Two additional bits suffice','The closest distinguishing site','An observation budget'],
                'Memory':['least quantum dimension reproducing the polarity-averaged table is three.',
                          'least classical alphabet has four symbols.','0.67172','0.67320','0.67235','0.67027','0.66798','0.990 0.668032 0.670587',
                          '0.980 0.656025 0.662612','One classical bit is necessary and sufficient','17,920','0.12375','0.17725',
                          '0.0042185','0.00300','0.00220','0.66508059','0.6702657','0.83513','0.83254',
                          '2.124','3.733','0.03268','699.904','0.66714484','0.66422640','0.66361715','0.6666136571','0.00219','0.00134','0.00073','0.00162','0.69996','0.63600']}[n]:
        need(compact(key) in pdf,'PDF claim '+key)
        need(compact(key) in tex.replace('&','').replace('$',''),'TeX claim '+key)
    if n=='Downstream':
        for row in ['0 0 (2,15,0) 0 0 none','0 1 (-1,78,23) 0 0 (-20,64,64)',
            '1 0 (-5,1395,470) 0 0 (-20,98,47)','1 1 (-5,1555,194) 0 0 (-20,42,107)']:
            need(compact(row) in compact(doc[1].get_text()),'four witnesses '+row)
        sys.path.insert(0,str(e))
        from lattice import masks
        mt=masks()
        values=doc[3].get_text().split('Tick')[-1].split()[3:59]
        need(len(values)==56,'mask count')
        for i in range(7):
            need(list(map(int,values[8*i:8*i+8]))==[i,*mt[i],i+7,*mt[i+7]],'mask table')
        print('42 printed masks match an independent nonlinear update')
    if n=='Memory':
        need('0.673200.672350.670270.66798' in tex.replace('&','').replace('$',''),'TeX claim original calibration row')
        need('0.673200.672350.670270.66798' in compact(doc[9].get_text()),'PDF claim original calibration row')
        need('2,938,880' in pdf and '47,756,800' in pdf,'comparison count')
        for i,anchors in [(14,['2386592531125311','366091164803300+18000']),
         (15,['0.00010.835138000006666404.29205.2543','0.01000.83254900000074879005.29404.7875']),
         (16,['19250007723562.124','0.9920000000166735383.733'])]:
            for q in anchors:
                need(q in compact(doc[i].get_text()),'printed decision table '+q)
                need(q in tex.replace('&','').replace('$','').replace(r'\,',''),'typeset decision table '+q)
    if n=='Returning':
        need('sharpansweris0.8.' in compact(doc[4].get_text()),'joint inverse PDF')
        need('sharpansweris0.8.' in tex.replace('$',''),'joint inverse TeX')
        need(r'\cos^2(\min\{m_jd,\pi/4\})' in tex,'discrimination cap')
    if n=='Downstream':
        need('32,33-1511001001' in compact(doc[6].get_text()),'moving code PDF')
        need('32,33-1511001001' in tex.replace('&','').replace('$',''),'moving code TeX')
    doc.close()
from decimal import Decimal
ground=(root/'Grounding.md').read_text(encoding='utf8')
need(ground.count('The two published papers remain unchanged.')==1,'grounding duplication')
def grid_nodes(stem):
    rows=[s.split() for s in (e/(stem+'.log')).read_text(encoding='utf8').splitlines() if s.startswith('NODE ')]
    need(len(rows)==65 and all(len(x)==6 for x in rows),'node layout')
    return {int(x[1]):list(map(Decimal,x[2:])) for x in rows}
left,right=grid_nodes('area'),grid_nodes('grid')
need(set(left)==set(right)==set(range(-10000,10001,500))|set(range(-1500,1501,100)),'node abscissae')
error=max(abs(x-y) for t in left for x,y in zip(left[t],right[t],strict=True))
need(error<Decimal('2e-15'),'score disagreement')
print('260 score minima, maximum difference of displayed digits',error)
for name,pin in pins.items():
    need(sha(root/name)==pin,'reviewed file '+name)
need(seen==set(pins)|{'README.md','verify.py','pins.json','Grounding.md','Review.md','negative_tests.py'},'unexpected inventory')
print('Reviewed article snapshot matches all',len(pins),'source, evidence, figure and PDF pins')
with tempfile.TemporaryDirectory() as tmp:
    d=Path(tmp)
    shutil.copytree(e,d/'evidence')
    shutil.copy(root/'figures.py',d)
    for prog,args in [('figures.py',[]),('evidence/limits.py',[]),('evidence/box12.py',[]),('evidence/rare.py',[]),('evidence/compare.py',[]),('evidence/trials.py',[]),('evidence/late_sign.py',[]),('evidence/grid.py',[]),('evidence/challenges.py',[]),('evidence/transit.py',[]),('evidence/area.py',[]),('evidence/extra.py',[]),('evidence/polarities.py',[]),('evidence/downstream_check.py',['evidence/downstream_results.txt']),
                      ('evidence/cross_check.py',['evidence/cross_results.txt'])]:
        p=sp.run([sys.executable,'-IBO','-X','utf8',prog,*args],cwd=d,stdout=sp.PIPE,stderr=sp.STDOUT)
        need(p.returncode==0,p.stdout)
        output=p.stdout.decode('utf8',errors='replace').strip()
        if Path(prog).stem in ('trials','grid','polarities','late_sign','box12'):
            archived=(e/(Path(prog).stem+'.log')).read_text(encoding='utf8').strip()
            need(output.splitlines()==archived.splitlines(),'new calculation '+prog)
            output=output.splitlines()[-1]
        if prog=='evidence/area.py':
            need('PASS 47756800' in output,'area nodes')
            archived=(e/'area.log').read_text(encoding='utf8').strip()
            need(output.splitlines()==archived.splitlines(),'calibration log')
            output='\n'.join(t for t in output.splitlines() if t.startswith(('interval 100 ','interval 3000 ','interval 7000 ','interval 10000 ','PASS')))
        print(output)
    if '--box' in sys.argv:
        p=sp.run([sys.executable,'-IBO','-X','utf8','evidence/decoderbox.py'],cwd=d,capture_output=True)
        need(p.returncode==0,(p.stdout[-300:],p.stderr[-600:]))
        lines=p.stdout.decode('utf8').strip().splitlines()
        need(lines==(e/'decoderbox.log').read_text(encoding='utf8').strip().splitlines(),'twelve-area support replay')
        print(lines[-1])
    for x in ['storage','film','cell-errors','histories','intervals']:
        with fitz.open(d/(x+'.pdf')) as g,fitz.open(root/(x+'.pdf')) as orig:
            actual,expected=g[0].get_pixmap(),orig[0].get_pixmap()
            if '--rebuild' in sys.argv: need(actual.samples==expected.samples,'regenerated figure '+x)
            print('Figure raster in this environment',x,'identical' if actual.samples==expected.samples else 'differs (inspect font or backend changes)')
    if '--rebuild' in sys.argv:
        for path in root.iterdir():
            if path.suffix=='.tex' or path.name=='build.py':shutil.copy(path,d)
        sp.run([sys.executable,'-IB','build.py','Returning','Downstream','Memory'],cwd=d,check=True)
        for n in ['Returning','Downstream','Memory']:
            with fitz.open(d/(n+'.pdf')) as a,fitz.open(root/(n+'.pdf')) as b:
                need(len(a)==len(b),n)
                for u,v in zip(a,b,strict=True):
                    need(u.get_text()==v.get_text() and u.get_pixmap().samples==v.get_pixmap().samples,(n,u.number))
        print('Fresh TeX builds match all article PDF text and rasters on this host')
print('PASS. Saved Lean and guest records checked. Recompilation of Lean and rerunning the guest are separate.')
