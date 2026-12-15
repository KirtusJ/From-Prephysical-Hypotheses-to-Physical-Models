"""Compare PCP-OS labelled path sums against principal determinants.
Decode the serial data back into the two multiaffine polynomials.
Everything below is integer arithmetic. No Gaussian samples.
"""
import argparse, json, re
from collections import defaultdict
from hashlib import sha256
from math import factorial
from pathlib import Path

here=Path(__file__).resolve().parent
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def digest(f):return sha256(f.read_bytes()).hexdigest()
def div(x,y):
    q,r=divmod(x,y)
    need(r==0,('inexact',x,y))
    return q
def sites(mask):return [j for j in range(6) if (mask>>j)&1]
masks=[s for s in range(64) if s.bit_count()>=2]
def setup(mode):
    C=[[0]*6 for _ in range(6)]
    sign=(-1)**mode
    if mode in (4,5):
        v=([1]*6 if mode==4 else [1,-1,1,1,-1,-1])
        d=[[t*(j%3-1),t*(j-3),t] for j,t in enumerate(v)]
        for i in range(6):
            for j in range(i):
                C[i][j]=C[j][i]=v[i]*v[j]*((i*j+2*(i+j)+1)%7-3)
    elif mode in (8,9):
        d=[[1,0],[2*sign,0]]+[[0,0]]*4
        C[1][0]=C[0][1]=[1,3][mode-8]
    else:
        d=[[1],[0],[0],[0],[0],[2*sign]]
        for j,z in enumerate([2,-1,3,1,-2]):
            if j!=2 or mode<6:
                C[j][j+1]=C[j+1][j]=z
        if mode in (2,3):
            C[0][5]=C[5][0]=sign
            d=[[0,0]]*6
    A=[[sum(u*v for u,v in zip(a,b)) for a in d] for b in d]
    return C,A,len(d[0])

def det(M):
    if not M:return 1
    return sum((-1)**j * a * det([r[:j]+r[j+1:] for r in M[1:]])
               for j,a in enumerate(M[0]) if a)
def minors(C,A):
    # p = det(I-ZC)-1, q = d/dt det(I-Z(C+tA)) at 0.
    p,q={},{}
    for S in range(1,64):
        J=sites(S)
        p[S]=det([[-C[i][j] for j in J] for i in J])
        q[S]=sum(det([[-(A if j==k else C)[i][j] for j in J] for i in J])
                 for k in J)
    return p,q

def times(poly,f):
    # Mask of support, then mask of the sole index allowed twice.
    y=defaultdict(int)
    for (s,d),v in poly.items():
        if not v:continue
        for a,b in f.items():
            if not b:continue
            clash=s&a
            if d and clash or clash.bit_count()>1:continue
            y[s|a,d|clash]+=v*b
    return y

def coefficients(n,p,q):
    # H=N log(1+p)+q/(1+p), scaled by 6 to carry /2 and /3.
    # No higher power p^4 because p starts in degree two.
    h=defaultdict(int,{(s,0):6*z for s,z in q.items()})
    t={(0,0):1}
    for k in (1,2,3):
        t=times(t,p)
        for a,b in t.items():h[a]+=(-1)**(k+1)*(6//k)*n*b
        for a,b in times(t,q).items():h[a]+=(-1)**k*6*b
    return {s:tuple([div(-h[s,0],6)]+[div(-h[s,1<<i],3) for i in sites(s)])
            for s in masks}

def decode(rows,n,diag):
    # Use raw observed 2*kappa, species n and known diagonal only.
    p={1<<i:0 for i in range(6)}
    q={1<<i:-d for i,d in enumerate(diag)}
    for s in masks:  # every proper submask is smaller
        have=coefficients(n,{k:z for k,z in p.items() if k&s==k},
                            {k:z for k,z in q.items() if k&s==k})[s]
        diff=[a-b for a,b in zip(have,rows[s])]
        k=max(range(len(sites(s))),key=lambda j:diag[sites(s)[j]])
        d=diag[sites(s)[k]]
        p[s]=div(diff[1+k],2*d) if d else div(diff[0],n)
        q[s]=diff[0]-n*p[s]
        need(d or q[s]==0,'Gram vanishes on zero diagonal block')
        need(all(x==2*p[s]*diag[i] for i,x in zip(sites(s),diff[1:])),'neighbor identity')
    return p,q

def parse(d,serial,ref):
    need(d['application']=='Q13_Chains' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q13_Chains.c'),'source')
    need(d['loader']==digest(here/'run.py'),'runner')
    need(d['serial']==sha256(serial).hexdigest(),'serial hash')
    s=serial.decode(errors='replace')
    need('UEFI v' in s and 'display: Bochs, 1920x1080' in s,'configuration')
    need(d['kernel']=='52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550' and
         d['kernel']+' (measured; equal' in s,'kernel')
    need(re.fullmatch('[a-f0-9]{64}',d['elf']) and
         re.search(r"starting Research \(\d+ bytes, SHA-256 "+d['elf']+r"\)",s),'program')
    need(s.count('Research ended')==1 and re.search(r'Research ended DONE: exit 0 ',s) and
         'ended FAULT' not in s and 'KERNEL STOPPED:' not in s,'status')
    rows=[t for t in s.splitlines() if t.startswith('Q13 ')]
    need(d['payload']==rows,'serial payload')
    need(rows==ref,'exact host comparison')

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    d=json.loads((args.folder/'Q13_Chains.json').read_bytes())
    serial=(args.folder/'Q13_Chains.serial').read_bytes()
    ref=[]
    tables=[]
    leaves=values=0
    for j in range(10):
        C,A,n=setup(j)
        p,q=minors(C,A)
        g=coefficients(n,p,q)
        tables.append(g)
        for s in masks:
            ref.append('Q13 '+' '.join(map(str,[j,s,*g[s]])))
            b=s.bit_count()
            leaves+=factorial(b)+b*factorial(b+1)
            values+=b+1
    need((len(ref),values,leaves)==(570,2430,626100),'coverage')
    ref+=['Q13 570 2430 626100','Q13 fail 0']
    parse(d,serial,ref)
    for j in range(10):
        C,A,n=setup(j)
        data={int(t[2]):tuple(map(int,t[3:])) for t in
              (row.split() for row in d['payload'][:-2]) if int(t[1])==j}
        need(decode(data,n,[A[i][i] for i in range(6)])==minors(C,A),'inversion')
    diff=[]
    for i in range(0,10,2):
        a,b=tables[i:i+2]
        diff.append([s for s in masks if a[s]!=b[s]])
    need(diff==[[63],[63],[],[],[3]],diff)
    need(tables[8][3][0]==tables[9][3][0]==6,'square-free tie')
    for i in range(4):
        need(tables[i][63][0]==48*(-1)**i,'top sign')
    changes=[(b'DONE: exit 0',b'DONE: exit 1'),(d['elf'].encode(),b'1'*64)]
    for line in ref:
        x=line.encode()+b'\n'
        if x not in serial:x=line.encode()+b'\r\n'
        changes.append((x,x.replace(b'Q13 ',b'Q13 1 ',1)))
    for x,y in changes:
        v=serial.replace(x,y,1)
        need(v!=serial,('missing mutation fixture',x))
        sub=dict(d,serial=sha256(v).hexdigest(),
                 payload=[t for t in v.decode(errors='replace').splitlines() if t.startswith('Q13 ')])
        try:parse(sub,v,ref)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    result=dict(cases=10,permutations=leaves,integers=values,determinants=630,
                rejected=len(changes),differences=diff,top=[t[63] for t in tables],
                tie=[tables[j][3] for j in (8,9)])
    if args.save:
        args.save.write_bytes((json.dumps(result,indent=2)+'\n').encode())
    print('PASS Q13 chains and inverse determinants',values,'values,',len(changes),'mutations')
if __name__=='__main__':main()
