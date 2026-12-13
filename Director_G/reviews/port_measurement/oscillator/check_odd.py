"""Clean Lean replay. Pass the path to a working pinned mathlib checkout."""
import json,os,subprocess,sys,tempfile,hashlib,re
from pathlib import Path
from shutil import copyfile
def require(ok,label):
    if not ok:raise RuntimeError(label)
def run(ml, binary=False):
    home=Path(__file__).resolve().parent
    ml=Path(ml).resolve()
    rev=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ml,text=True).strip()
    require(rev=='c44e0c8ee63ca166450922a373c7409c5d26b00b','mathlib pin')
    result={'mathlib':rev}
    with tempfile.TemporaryDirectory() as td:
        tmp=Path(td)
        env=dict(os.environ,LEAN_PATH=str(tmp))
        def lean(args):
            r=subprocess.run(['lake','env','lean']+args,cwd=ml,env=env,encoding='utf8',
                             stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            require(r.returncode==0 and 'warning:' not in r.stdout,r.stdout[:1800])
            return r.stdout.strip()
        result['lean']=lean(['--version'])
        require('4.19.0' in result['lean'],'Lean pin')
        for name,n in [('HalfLoss',6),('BinaryPointer',12) if binary else ('OddRead',16)]:
            src=tmp/(name+'.lean')
            copyfile(home/src.name,src)
            args=['--root='+td]
            if name=='HalfLoss':args+=['-o',str(tmp/(name+'.olean'))]
            raw=lean(args+[str(src)])
            rows=re.findall("'([^']+)' depends on axioms: "+r"\[([^\]]*)\]",raw)
            require(len(set(k for k,v in rows))==n,(name,raw))
            require(all(set(v.split(', '))<={'propext','Classical.choice','Quot.sound'} for k,v in rows),'axioms')
            result[name]=dict(sha256=hashlib.sha256(src.read_bytes().replace(b'\r\n',b'\n')).hexdigest(),
                              axioms={k:v.split(', ') for k,v in rows})
            print(name,n,'ok',flush=True)
    Path('check_binary.json' if binary else 'check_odd.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':run(sys.argv[1], '--binary' in sys.argv[2:])
