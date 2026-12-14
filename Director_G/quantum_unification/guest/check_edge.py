"""Verify the kinetic difference calculation. Use exact integer
fractions and prefix sums instead of the guest's prime field pair loop.
"""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import argparse,json,re
here=Path(__file__).resolve().parent
def need(b,n):
    if not b:raise RuntimeError(n)
def digest(f):return sha256(f.read_bytes()).hexdigest()


def column(k,r):
    odd=list(range(1,2*k,2))
    order=odd[::-1]+odd
    first=[0]
    inv=[F(0)]
    for u in order:
        first.append(first[-1]+u)
        inv.append(inv[-1]+F(1,u))
    counts=layer=0
    x=y=F(0)
    for q in range(1-2*k,2*k,2):
        # Under a displacement by q+r the outer |q+r|/2 entries
        # overflow on exactly one side. Their absolute values are
        # independent of the chosen end.
        n=abs(q+r)//2
        layer+=int(n>0)
        counts+=n
        x+=F(first[n],abs(q))
        y+=inv[n]/abs(q)
    if r==1:
        need(counts==k*k,'lowest edge count')
        need(2*x+inv[k]==3*k*k,'lowest differentiated contraction')
    return counts,x,y,6*x-3*counts-3*r*r*y,layer

def trials():
    prime=10**9+7
    def reduce(v):
        return v.numerator*pow(v.denominator,-1,prime)%prime
    rows=outside=edges=zeros=changes=digest=0
    for k in [*range(1,25),32,64,128,256]:
        for r in (range(1,2*k,2) if k<=24 else [1,3,k-1,2*k-1]):
            c,a,t,v,e=column(k,r)
            if k==1:need(v==0,'one frequency')
            elif r==1:need(v>0,'lowest pair sign')
            rows+=1
            outside+=c
            edges+=e
            zeros+=int(reduce(v)==0)
            changes+=int(reduce(v)!=reduce(v+3*c))
            for z in [k,r,c,a,t,v,e]:
                digest=(digest*65537+reduce(z))%prime
    return [('rows',rows),('outside',outside),('first_layer',edges),
            ('zero_mod_prime',zeros),('omitted_ordering',changes),
            ('ordered_digest',digest),('fail',0)]

def decode(payload,ref):
    need(payload==ref,"coefficient ledger mismatch")
    return len(ref)
def parse(d,serial,ref):
    need(d['application']=='Q10_Edge' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q10_Edge.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q10 ')]
    need(d['payload']==rows,'serial payload')
    return decode(rows,ref)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    a=ap.parse_args()
    d=json.loads((a.folder/'Q10_Edge.json').read_bytes())
    s=(a.folder/'Q10_Edge.serial').read_bytes()
    ref=[f'Q10 {k} {v}' for k,v in trials()]
    need(len(ref)==7 and parse(d,s,ref)==7,'total')
    changes=[(b'DONE: exit 0',b'DONE: exit 1'),(d['elf'].encode(),b'1'*64)]
    for key in [r.split()[1] for r in ref]:
        old=next(v for v in ref if v.startswith('Q10 '+key+' '))
        changes.append((old.encode(),(old+'1').encode()))
    for x,y in changes:
        v=s.replace(x,y,1)
        need(v!=s,'mutation fixture')
        m=dict(d,serial=sha256(v).hexdigest(),payload=[t for t in v.decode(errors='replace').splitlines() if t.startswith('Q10 ')])
        try:parse(m,v,ref)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    print('PASS Q10 guest: kinetic pair sums and 9 mutations')
if __name__=='__main__':main()
