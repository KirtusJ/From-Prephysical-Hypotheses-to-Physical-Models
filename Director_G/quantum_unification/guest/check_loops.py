"""Compare a guest recursion to a host join by endpoints.
The axes are 1, exp(i*pi/3) and areas are integral in units sin(pi/3).
"""
from itertools import product
from collections import defaultdict
from pathlib import Path
from hashlib import sha256
import argparse,json,re
here=Path(__file__).resolve().parent
def need(b,n):
    if not b:raise RuntimeError(n)
def digest(f):return sha256(f.read_bytes()).hexdigest()

def area(w,j,k):
    return sum((x[0]*y[1]-x[1]*y[0])*x[j]*y[k]
               for i,x in enumerate(w) for y in w[i+1:])
def trials():
    axes=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
    words=[(x,y,1,a,b) for x,y in axes for a,b in [(1,0),(-1,0),(0,1),(0,-1)]]
    def end(w):return tuple(sum(z[i]*z[j] for z in w) for j in [2,3,4] for i in [0,1])
    tails=defaultdict(list)
    for q in product(words,repeat=3):tails[end(q)].append(q)
    out=[]
    for n in range(4,7):
        close=clean=live=false=power=0
        for extra in product(words,repeat=n-4):
            h=(words[0],)+extra
            for t in tails[tuple(-u for u in end(h))]:
                w=h+t
                close+=1
                c=area(w,2,2)
                o=area(w,3,3)+area(w,4,4)
                g=area(w,3,4)+area(w,4,3)
                if c==o==0:
                    clean+=1
                    live+=g!=0
                    power+=g*g
                else:false+=g!=0
        out.extend([(f'closed{n}',close),(f'clean{n}',clean),(f'gate{n}',live),(f'false{n}',false)])
        need(live==0 if n<6 else live>0,'first loop')
    return out+[('area_squares',power),('oriented',sum(x*v!=y*u for x,y in axes for u,v in axes)),('fail',0)]

def decode(payload,ref):
    need(payload==ref,"schedule ledger mismatch")
    return len(ref)
def parse(d,serial,ref):
    need(d['application']=='Q11B_Loops' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q11B_Loops.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q11B ')]
    need(d['payload']==rows,'serial payload')
    return decode(rows,ref)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    a=ap.parse_args()
    d=json.loads((a.folder/'Q11B_Loops.json').read_bytes())
    s=(a.folder/'Q11B_Loops.serial').read_bytes()
    ref=[f'Q11B {k} {v}' for k,v in trials()]
    need(len(ref)==15 and parse(d,s,ref)==15,'total')
    changes=[(b'DONE: exit 0',b'DONE: exit 1'),(d['elf'].encode(),b'1'*64)]
    for key in [r.split()[1] for r in ref]:
        old=next(v for v in ref if v.startswith('Q11B '+key+' '))
        changes.append((old.encode(),(old+'1').encode()))
    for x,y in changes:
        v=s.replace(x,y,1)
        need(v!=s,'mutation fixture')
        m=dict(d,serial=sha256(v).hexdigest(),payload=[t for t in v.decode(errors='replace').splitlines() if t.startswith('Q11B ')])
        try:parse(m,v,ref)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    print('PASS Q11B guest: hexagonal loops and 17 mutations')
if __name__=='__main__':main()
