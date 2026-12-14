"""Recompile the fifteen article modules from source, one fresh directory, no submitted oleans."""
from pathlib import Path
import subprocess as sp, sys, tempfile, re, json, os, shutil, hashlib
e=Path(__file__).resolve().parent
ml=Path(sys.argv[1]).resolve()
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def load(path):return json.loads(path.read_text(encoding='utf8'))
def run(cmd,cwd,env):
    p=sp.run(cmd,cwd=cwd,env=env,encoding='utf8',stdout=sp.PIPE,stderr=sp.STDOUT)
    need(p.returncode==0 and not re.search(r'(warning|error):',p.stdout),p.stdout[:3600])
    return p.stdout.strip()
pin='c44e0c8ee63ca166450922a373c7409c5d26b00b'
counts=dict(BlankReturn=6,ReturnRing=17,InverseBlank=3,Counterfactual=8,LineRule=7,Witness=4,Identification=6,Boundary=5,Moving=3,
            Crossed=9,EdgeProof=4,DecoderCheck=6,PulseCertificate=11,Allocation=11,LateSign=6)
with tempfile.TemporaryDirectory() as td:
    d=Path(td)
    env=dict(os.environ,LEAN_PATH=td)
    cmd=['lake','env','lean']
    need(run(['git','rev-parse','HEAD'],ml,env)==pin,'Mathlib revision')
    ver=run(cmd+['--version'],ml,env)
    need('4.19.0' in ver and '6caaee842e94' in ver,ver)
    for name,count in counts.items():
        src=e/(name+'.lean')
        text=src.read_text(encoding='utf8')
        need(not re.search(r'\b(sorry|admit|axiom|native_decide)\b',text),name)
        target=d/src.name
        shutil.copyfile(src,target)
        out=run(cmd+['--root='+str(d),'-o',str(target.with_suffix('.olean')),str(target)],ml,env)
        facts={}
        for row in out.splitlines():
            m=re.fullmatch(r"'([^']+)' (?:depends on axioms: \[([^\]]+)\]|does not depend on any axioms)",row)
            need(m and m[1] not in facts,row)
            a=m[2].split(', ') if m[2] else []
            need(set(a)<={'propext','Quot.sound','Classical.choice'},row)
            facts[m[1]]=a
        need(len(facts)==count,(name,facts))
        if name in ('BlankReturn','ReturnRing'):
            rec=load(e/('check_'+('blank' if name=='BlankReturn' else 'return')+'.json'))
            need(rec['mathlib']==pin and rec['sha256']==hashlib.sha256(src.read_bytes().replace(b'\r\n',b'\n')).hexdigest(),'binding')
            need({k.split('.')[-1]:v for k,v in facts.items()}==rec['axioms'],name)
        else:
            need(out==(e/(name+'.log')).read_text(encoding='utf8').strip(),name+' transcript')
        print(name,len(facts),'PASS',flush=True)
    print('PASS',ver,'Mathlib',pin,sum(counts.values()),'selected declarations')
