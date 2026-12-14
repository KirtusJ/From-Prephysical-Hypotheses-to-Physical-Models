"""Compare Q8.D's modular Taylor solver with integer derivatives.
Scale time t = D*u, D the common denominator of each binomial mixture.
Differentiate a^2 independently to test the inverse-metric coefficient.
"""
from math import comb,factorial
from pathlib import Path
from hashlib import sha256
import argparse,json,re
here=Path(__file__).resolve().parent
def need(b,n):
    if not b:raise RuntimeError(n)
def digest(f):return sha256(f.read_bytes()).hexdigest()


P=1000000007
def trials():
    ledger=steps=checks=0
    for m in range(1,24):
        D=2**(2*m-1)
        t=2*m
        pairs=[]
        for s in range(2):
            # Lagrange weights at the squares rather than Pascal's row.
            weights={}
            for j in range(m+1):
                if (m-j)%2!=s:continue
                den=1
                for l in range(m+1):
                    if j!=l:den*=abs(j*j-l*l)
                b,r=divmod(factorial(t),den)
                need(r==0 and b>0,'weight')
                weights[j*j]=b
            need(sum(weights.values())==D,'normalization')
            need(2*len(weights)-(0 in weights)<=m+1,'dimension')
            checks+=2
            Z,A,B,G,H,S,Q=[1],[1],[1],[1],[],[],[]
            modes={l:([0],[1]) for l in weights}
            for n in range(t+3):
                C=[comb(n,j) for j in range(n+1)]
                def prod(f,g):
                    return sum(co*f[j]*g[n-j] for j,co in enumerate(C))
                H.append(A[n]+2*B[n])
                S.append(sum(weights[l]*l*prod(f,f) for l,(f,v) in modes.items()))
                Q.append(sum(weights[l]*prod(v,v) for l,(f,v) in modes.items()))
                need(prod(G,Z)==(n==0),'inverse')
                pressure=prod(Z,S)
                need(D*(2*prod(A,B)+prod(B,B))==3*(Q[n]+pressure),'constraint')
                checks+=1
                for l,(f,v) in modes.items():
                    f.append(D*v[n])
                    v.append(-D*(l*prod(Z,f)+prod(H,v)))
                    steps+=1
                A.append(6*pressure-D*prod(A,H))
                B.append(-D*prod(H,B))
                Z.append(-2*D*prod(Z,A))
                G.append(2*D*prod(A,G))
                k=pow(factorial(n)*D**n,-1,P)
                for i,x in enumerate((Z[n],A[n],B[n],S[n],Q[n])):
                    ledger=(ledger*1009+x*k*(pow(D,-1,P) if i>=3 else 1))%P
            pairs.append((S,A,Z,B,G))
        for i,top in enumerate((t,t+1,t+2,t+1,t+2)):
            a,b=pairs[0][i],pairs[1][i]
            need(a[:top]==b[:top],('lower',m,i))
            if i<4:checks+=top
            if i==3:continue
            deriv=(-1)**(m-1)*factorial(t)*(D,6,-12,None,12)[i]
            need(a[top]-b[top]==D**top*deriv,('gap',m,i))
        z=(pairs[0][2][t+2]-pairs[1][2][t+2])*pow(factorial(t+2)*D**(t+2),-1,P)%P
        need(z!=0,'prime');checks+=4
        if m in (1,2,3,23):
            yield 'fields',m+1
            yield 'inverse_metric_gap',z
    yield 'pairs',23
    yield 'tests',checks
    yield 'mode_steps',steps
    yield 'coefficients',ledger
    yield 'fail',0

def decode(payload,ref):
    need(payload==ref,"coefficient ledger mismatch")
    return len(ref)
def parse(d,serial,ref):
    need(d['application']=='Q8D_Jets' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q8D_Jets.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q8D ')]
    need(d['payload']==rows,'serial payload')
    return decode(rows,ref)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    a=ap.parse_args()
    d=json.loads((a.folder/'Q8D_Jets.json').read_bytes())
    s=(a.folder/'Q8D_Jets.serial').read_bytes()
    ref=[f'Q8D {k} {v}' for k,v in trials()]
    need(len(ref)==13 and parse(d,s,ref)==13,'total')
    changes=[(b'DONE: exit 0',b'DONE: exit 1'),(d['elf'].encode(),b'1'*64)]
    for key in ['fields','inverse_metric_gap','pairs','tests','mode_steps','coefficients','fail']:
        old=next(v for v in ref if v.startswith('Q8D '+key+' '))
        changes.append((old.encode(),(old+'1').encode()))
    for x,y in changes:
        v=s.replace(x,y,1)
        need(v!=s,'mutation fixture')
        m=dict(d,serial=sha256(v).hexdigest(),payload=[t for t in v.decode(errors='replace').splitlines() if t.startswith('Q8D ')])
        try:parse(m,v,ref)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    print('PASS Q8D guest: 23 pairs, scaled integer derivatives and 9 mutations')
if __name__=='__main__':main()
