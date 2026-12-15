"""Exact rational projection and sparse ordered-product checks."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from hashlib import sha256
import argparse, re, json

here=Path(__file__).resolve().parent
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def digest(f):return sha256(f.read_bytes()).hexdigest()

def parse(d,serial,ref):
    need(d['application']=='Q15C_Transfer' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q15C_Transfer.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q15C ')]
    need(d['payload']==rows,'serial payload')
    need(rows==ref,'exact host comparison')


def counts(n,r,pattern):
    # Gram-Schmidt on cos(k theta), cos(theta_i)=2i/(n-1)-1.
    x=[F(2*i,n-1)-1 for i in range(n)]
    w=([1]*n,[1+i%2 for i in range(n)],[257]+[1]*(n-1),[1]*(n-1)+[257])[pattern]
    modes=[[F(1)]*n,x]
    for k in range(2,r):
        modes.append([2*u*v-z for u,v,z in zip(x,modes[-1],modes[-2])])
    def dot(a,b):return sum(c*i*j for c,i,j in zip(w,a,b))
    basis=[]
    diag=[F(0)]*n
    determinant=F(1)
    for d,v in enumerate(modes[:r]):
        a=v.copy()
        for b,z in basis:
            coeff=dot(a,b)/z
            a=[c-coeff*h for c,h in zip(a,b)]
        z=dot(a,a)
        need(z>0 and all(dot(a,b)==0 for b,_ in basis),'orthogonality')
        basis.append((a,z))
        leading=F(2,n-1)**d*2**max(0,d-1)
        determinant*=z/leading**2
        for i in range(n):diag[i]+=w[i]*a[i]**2/z
    need(sum(diag)==r and all(0<=u<=1 for u in diag),'projection diagonal')
    vals=[determinant,determinant*sum(y for y,t in zip(diag,x) if t>=0),determinant*r]
    need(all(val.denominator==1 and 0<val<2**63 for val in vals),'C integer range')
    return (1,n,r,pattern,*map(int,vals))


def add(a,b,sign):
    return tuple(x+sign*y for x,y in zip(a,b))


def compare():
    rows=[counts(n,r,p) for n in range(2,8) for r in range(1,n+1) for p in range(4)]
    shell={(t,x,y,z):12//t for x,y,z in product(range(-4,5),repeat=3)
           for t in range(1,5) if t*t==x*x+y*y+z*z}
    need(len(shell)==48,'shell count')
    need(8*len(shell)**2*144*24**2*16**2*36**2<2**63,'product bound')
    for a in range(1,5):
        for t in range(1-a,a):
            h=(t,a,0,0)
            for b in range(2,7):
                for c in range(b):
                    total=(b,0,0,c)
                    A=defaultdict(int)
                    for r,factor in shell.items():
                        k=add(total,r,-1)
                        if k not in shell:continue
                        for sign in [-1,1]:
                            p=add(r,h,sign)
                            if p not in shell:continue
                            A[p,k]+=factor
                            A[k,p]+=factor
                    s=8*sum(shell[p]*shell[k]*v**2 for (p,k),v in A.items())
                    sq=lambda v:v[0]**2-sum(a*a for a in v[1:])
                    need(sq(h)<0<sq(total),'packet type')
                    rows.append((2,t,a,b,c,s,s*sq(h)**2*sq(total)**2))
    return rows


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    d=json.loads((args.folder/'Q15C_Transfer.json').read_bytes())
    serial=(args.folder/'Q15C_Transfer.serial').read_bytes()
    rows=compare()
    expected=['Q15C '+' '.join(map(str,row)) for row in rows]+['Q15C fail 0']
    parse(d,serial,expected)
    changes=[(b'DONE: exit 0',b'DONE: exit 1'),(d['elf'].encode(),b'0'*64)]
    for line in expected:
        x=line.encode()+b'\n'
        if x not in serial:x=line.encode()+b'\r\n'
        changes.append((x,x.replace(b'Q15C ',b'Q15C 1 ',1)))
    for x,y in changes:
        s=serial.replace(x,y,1)
        need(s!=serial,'missing changed line')
        bad=dict(d,serial=sha256(s).hexdigest(),
                 payload=[t for t in s.decode(errors='replace').splitlines() if t.startswith('Q15C ')])
        try:parse(bad,s,expected)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    for k in range(7):
        # A consistent but wrong prediction cannot pass against the actual serial.
        changed=[tuple(1-v if i==k else v for i,v in enumerate(r)) for r in rows]
        other=['Q15C '+' '.join(map(str,row)) for row in changed]+['Q15C fail 0']
        try:parse(d,serial,other)
        except RuntimeError:continue
        raise RuntimeError('missed reflected column')
    spectral=[s for s in rows if s[0]==1]
    packets=[s for s in rows if s[0]==2]
    active=[s for s in packets if s[5]>0]
    need(len(spectral)==108 and len(packets)==320,'number of tests')
    need(0<len(active)<len(packets) and all(r[6]>0 for r in active),'packet controls')
    need(any(z[1:5]==(0,2,2,0) for z in active),'back-to-back pair')
    result=dict(rows=len(rows),projections=len(spectral),packet_pairs=len(packets),
                nonzero_ordered=len(active),shell_points=48,
                largest_projection_integer=max(z[-1] for z in spectral),
                largest_packet_integer=max(z[-1] for z in active),
                rejected_records=len(changes),rejected_columns=7,
                prediction_sha256=sha256(('\n'.join(expected)+'\n').encode()).hexdigest())
    if args.save:args.save.write_bytes((json.dumps(result,indent=2)+'\n').encode())
    print('PASS Q15C',json.dumps(result))
if __name__=='__main__':main()
