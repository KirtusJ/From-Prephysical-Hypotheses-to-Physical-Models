"""Recompute the PCP-OS cell and mask experiments with Python integers.
Uses direct clipped entries, scaling old and new rays separately. The
guest instead computes inherited deficits at one scale. No host binary,
floating-point simulation or package other than Python 3.11+ is needed.
"""
from pathlib import Path
from hashlib import sha256
from itertools import product
from math import comb
import json, re, sys
here=Path(__file__).resolve().parent
def need(b,n):
    if not b: raise RuntimeError(n)
def digest(f):return sha256(f.read_bytes()).hexdigest()
S=1024
def vector(z,scale):
    return (scale*S,0,*z)
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def ip(x,y):
    return dot(x,y),sum(x[i]*y[i+1]-x[i+1]*y[i] for i in range(0,8,2))
def check():
    fixtures=[
        ((0,)*6,(1,0,0,0,0,0,0,0)),
        ((0,)*6,(0,0,1,0,-1,0,1,-1)),
        ((4,0,0,0,0,0),(0,0,1,0,0,0,0,0)),
        ((8,4,0,0,0,0),(0,0,1,0,0,0,0,0)),
        ((9,3,0,0,0,0),(0,0,1,0,0,0,0,0)),
        ((-5,7,-4,5,6,9),(0,0,1,1,1,0,0,-1)),
        ((-6,4,3,-7,9,0),(0,0,0,-1,1,0,1,1)),
        ((-2,-7,7,4,-1,-3),(0,0,-1,1,0,-1,0,1))]
    old=list(product(range(2),repeat=6))
    new=list(product(range(3),repeat=6))
    numbers={u:i for i,u in enumerate(new)}
    pre=[[j for j,w in enumerate(old)
          if all(abs(a-2*b)<=1 for a,b in zip(u,w))] for u in new]
    adjacent=[[numbers[v] for v in product(*[range(max(0,b-1),min(3,b+2)) for b in u])] for u in new]
    out=[]
    for j,(offset,e) in enumerate(fixtures):
        a=[vector([x+y for x,y in zip(offset,v)],1) for v in old]
        b=[vector([2*x+y for x,y in zip(offset,v)],2) for v in new]
        t=dot(e,e)
        prev=[ip(e,v) for v in a]
        curr=[ip(e,v) for v in b]
        neg=sum(dot(x,y)<0 for x in prev for y in prev)
        cap0=[[max(0,S*S*dot(x,y)-96*t*dot(a[i],a[k])) for k,y in enumerate(prev)]
              for i,x in enumerate(prev)]
        counts=[0,0,0]
        for i,row in enumerate(adjacent):
            sub=[cap0[v] for v in pre[i]]
            values=[sum(u) for u in zip(*sub)]
            for k in row:
                g=t*dot(b[i],b[k])
                need(g>0,'denominator')
                current=max(0,S*S*dot(curr[i],curr[k])-24*g)
                weight=len(sub)*len(pre[k])
                dy=current*weight-4*sum(values[v] for v in pre[k])
                limit=72*g*weight
                need(0<=dy<=limit,'increment outside interval')
                counts[0 if dy==0 else 2 if dy==limit else 1]+=1
        need(sum(counts)==7**6,'six-dimensional grid')
        row=[j,neg,*counts]
        out+=['Q2 '+key+' '+str(n) for key,n in zip(['cell','negative','zero','partial','constant'],row)]
        print('cell',*row,flush=True)
    # Guest exhausts assignments. Here count separately by the size
    # of the threshold set disjoint from the true index.
    bad=sum(4*comb(3,j) for n in range(1,4) for j in range(4)
            if 2*(2*n-1)**j < (2*n)**j)
    assignments=sum(4*16*(2**3)*n**4 for n in range(1,4))
    out += [f'Q2 events {3*4*16}',f'Q2 assignments {assignments}',f'Q2 badbudget {bad}','Q2 fail 0']
    return out
def parse(d,serial,oracle):
    need(d['application']=='ThinCells' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'ThinCells.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q2 ')]
    need(rows==d['payload']==oracle,'wrong payload or order')

def main():
    oracle=check()
    folder=Path(sys.argv[1]) if len(sys.argv)>1 else here/'logs'
    d=json.loads((folder/'ThinCells.json').read_bytes())
    s=(folder/'ThinCells.serial').read_bytes()
    parse(d,s,oracle)
    for a,b in [(b'DONE: exit 0',b'DONE: exit 1'),(b'Q2 cell 6',b'Q2 cell 5'),
                (b'Q2 fail 0',b'Q2 fail 1'),(b'Q2 badbudget 20',b'Q2 badbudget 0'),
                (b'Q2 partial 93408',b'Q2 partial 93409'),(d['elf'].encode(),b'1'*64)]:
        v=s.replace(a,b)
        need(v!=s,'mutation')
        m=dict(d,serial=sha256(v).hexdigest(),payload=[t for t in v.decode(errors='replace').splitlines() if t.startswith('Q2 ')])
        try:parse(m,v,oracle)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    print('PASS 8 cells, 941192 ordered grid comparisons, mask budgets and 6 mutations')
if __name__=='__main__':main()
