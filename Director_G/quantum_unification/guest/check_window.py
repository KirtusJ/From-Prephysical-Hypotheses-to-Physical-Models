"""Host comparison for the midpoint construction. Count unoriented edges.
Compare sums of distances with an integer square root. No floating point.
The status and output checks concern one recorded guest experiment.
"""
from math import isqrt
from itertools import product, combinations
from pathlib import Path
from hashlib import sha256
import argparse, re, json

here=Path(__file__).resolve().parent
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def digest(f):return sha256(f.read_bytes()).hexdigest()

def parse(d,serial,ref):
    need(d['application']=='Q13C_Window' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q13C_Window.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q13C ')]
    need(d['payload']==rows,'serial payload')
    need(rows==ref,'exact host comparison')

def safe(d, a, b, num, den):
    # den sqrt(d) + num sqrt(min(a,b)) > num sqrt(max(a,b))
    x, y, z = den**2*d, num**2*min(a,b), num**2*max(a,b)
    cross = 4*x*y
    # Smallest integer >= sqrt(cross) preserves strict > integer.
    up = isqrt(cross-1)+1 if cross else 0
    return x+y+up > z

def compare(n, K):
    coords=list(product(range(n),repeat=2))
    def delta(x,y):
        return tuple((b-a+n//2)%n-n//2 for a,b in zip(x,y))
    def distance(x,y):
        return sum(k*k for k in delta(x,y))
    def center(x,step):
        return tuple((2*u+v)%(2*n) for u,v in zip(x,step))
    def d2(x,y):
        return sum(min(abs(u-v),2*n-abs(u-v))**2 for u,v in zip(x,y))
    square=[[distance(x,y) for y in coords] for x in coords]
    doubled=[center(x,(0,0)) for x in coords]
    edges=[(i,j,square[i][j],center(coords[i],delta(coords[i],coords[j])))
           for i,j in combinations(range(len(coords)),2) if square[i][j]<K]
    A=B=C=D=E=F=V=U=0
    # Both directions through 0 have equal counts by inversion.
    for origin,i,a,c in edges:
        if origin!=0 or delta(coords[0],coords[i])<(0,0):continue
        far={j for j in range(n*n) if square[0][j]>=K or square[i][j]>=K}
        for j in range(1,n*n):
            if j==i:continue
            d=d2(c,doubled[j])
            if j in far:
                A+=2
                V+=2*(not safe(d,a,0,1,1))
            else:
                B+=2
                C+=2*(not safe(d,a,0,31,32))
        for j,k,b,e in edges:
            if j==0 and k==i: continue
            d=d2(c,e)
            if j in far or k in far:
                D+=4
                U+=4*(not safe(d,a,b,1,1))
            else:
                E+=4
                F+=4*(not safe(d,a,b,31,32))
    count=2*len(edges)//n**2
    need(A+B==count*(n**2-2) and D+E==count*(2*len(edges)-2),'total cases')
    need(V==0 and U==0 and C>0 and F>0,'controls')
    return [n,K,A,B,C,D,E,F,V,U]

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    d=json.loads((args.folder/'Q13C_Window.json').read_bytes())
    serial=(args.folder/'Q13C_Window.serial').read_bytes()
    rows=[compare(n,K) for n in (9,11,13) for K in (5,10,17)]
    expected=['Q13C '+' '.join(map(str,row)) for row in rows]+['Q13C fail 0']
    parse(d,serial,expected)
    changes=[(b'DONE: exit 0',b'DONE: exit 1'),(d['elf'].encode(),b'0'*64)]
    for line in expected:
        x=line.encode()+b'\n'
        if x not in serial:x=line.encode()+b'\r\n'
        changes.append((x,x.replace(b'Q13C ',b'Q13C 1 ',1)))
    for x,y in changes:
        s=serial.replace(x,y,1)
        need(s!=serial,'missing changed line')
        bad=dict(d,serial=sha256(s).hexdigest(),
                 payload=[t for t in s.decode(errors='replace').splitlines() if t.startswith('Q13C ')])
        try:parse(bad,s,expected)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    good=sum(a+d for _,_,a,_,_,d,*_r in rows)
    invalid=sum(c+f for _,_,_,_,c,_,_,f,*_r in rows)
    other=sum(b+e for _,_,_,b,_,_,e,*_r in rows)
    result=dict(accepted=good,unguarded=other,nonspacelike=invalid,
                rejected_records=len(changes),rows=rows)
    if args.save:args.save.write_bytes((json.dumps(result,indent=2)+'\n').encode())
    print('PASS Q13C',good,'guarded,',invalid,'nonspacelike of',other,
          'unguarded,',len(changes),'changed records rejected')
if __name__=='__main__':main()
