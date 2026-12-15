"""Optional direct moving-wall integrations. Supply a trusted local C compiler.
Output is kept separate from the deterministic arithmetic and receipt replay.
"""
import json, argparse, math, os
from pathlib import Path
import subprocess as sp
import tempfile
root=Path(__file__).resolve().parent

def need(test,reason):
    if not test:raise RuntimeError(reason)

def choices():
    for n in (64,128,256,512):
        for k in ((20,) if n<=128 else (10,14,17,20)):
            for m in (0,1):
                yield n,k,m

def scan(text):
    rows={}
    for line in text.splitlines():
        a=line.split()
        need(a and a[0]=='W' and len(a)==18,'column count')
        key=tuple(map(int,a[1:4]))
        need(key not in rows,'duplicate')
        values=tuple(map(float,a[4:]))
        need(all(map(math.isfinite,values)),'nonfinite')
        rows[key]=values
    need(list(rows)==list(choices()),'missing run')
    return rows


def profile(exe,m):
    import bisect
    data=sp.check_output([str(exe),'512','20',str(m),'4'],text=True,timeout=100)
    rows=[list(map(float,t.split()[1:])) for t in data.splitlines() if t.startswith('Z ')]
    need(len(rows)>1200 and all(len(t)==11 for t in rows),'traces')
    scale=2**20
    # Common reference is the extrapolated contact of the empty trajectory at zero.
    times=[p[0]*scale for p in rows]
    need(all(t<u for t,u in zip(times,times[1:])),'order')
    out=[]
    for i in range(221):
        x=16+i/5
        k=bisect.bisect_right(times,x)
        need(0<k<len(rows) and times[k]-times[k-1]<0.08,'temporal grid')
        w=(x-times[k-1])/(times[k]-times[k-1])
        def interp(j):return (1-w)*rows[k-1][j]+w*rows[k][j]
        out.append([round(v,8) for v in (x,scale*interp(1),interp(6),interp(7),
                                            interp(8)/scale,interp(9)/scale)])
    return out

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--cc',default='cc')
    p.add_argument('--lean-clang',action='store_true')
    p.add_argument('--save',type=Path)
    a=p.parse_args()
    with tempfile.TemporaryDirectory() as t:
        tool=a.cc
        extra=[]
        if a.lean_clang:
            lean=Path.home()/'.elan/toolchains/leanprover--lean4---v4.19.0'
            tool=str(lean/'bin/clang.exe')
            extra=['-fuse-ld=lld','-L',str(lean/'lib')]
        exe=Path(t)/('test.exe' if os.name=='nt' else 'test')
        sp.run([tool,'-O3','-std=c11','-ffp-contract=off','-Wall','-Wextra',
                str(root/'motion_wave.c'),'-o',str(exe),*extra,'-lm'],check=True,timeout=60)
        data=''.join(sp.check_output([str(exe),*map(str,x)],text=True,timeout=90)
                     for x in choices())
        traces=[profile(exe,m) for m in (0,1)]
    current=scan(data)
    if a.save:
        a.save.write_bytes(data.encode())
        a.save.with_suffix('.json').write_bytes((json.dumps(traces,separators=(',',':'))+'\n').encode())
    else:
        saved=json.loads((root/'motion_runs.json').read_bytes())
        need(len(saved)==2,'profiles')
        for xs,ys in zip(traces,saved):
            need(len(xs)==len(ys),'times')
            for x,y in zip(xs,ys):
                need(len(x)==len(y) and max(abs(i-j) for i,j in zip(x,y))<5e-7,'sample')
        target=scan((root/'motion_runs.txt').read_text(encoding='ascii'))
        for key in current:
            for j,(x,y) in enumerate(zip(current[key],target[key])):
                need(abs(x-y)<2e-8+3e-7*abs(y),(key,j,x,y))
    print('PASS',len(current),'direct evolutions')
if __name__=='__main__': main()
