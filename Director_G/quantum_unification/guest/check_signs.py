"""Q8.C. Recompute all sign choices and nonlinear response pairs with fractions.
The guest uses one integer scale. Here the choices are rounded in physical units.
"""
from itertools import product
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import argparse,json,re
here=Path(__file__).resolve().parent
def need(b,n):
    if not b:raise RuntimeError(n)
def digest(f):return sha256(f.read_bytes()).hexdigest()


def trials():
    audit=count=stages=ties=lost=0
    for h in range(9):
        worst=end=0
        s=F(h,8)
        for x,y in product([F(i,16) for i in range(-8,9)],repeat=2):
            count+=1
            if s==1 and y<0:lost+=1
            u=v=w=0
            a,b=x,y
            for j in range(14):
                scale=F(1,2**j)
                raw=[a-s*b,(1+s)*b,s*b]
                step=[]
                for r in raw:
                    z=r*16/scale
                    need(abs(z)<=16,'amplitude')
                    ties+=z.denominator==2
                    k=int(z+F(1,2)) if z>=0 else int(z-F(1,2))
                    m=k+16
                    need(0<=m<=32,'choice')
                    audit=(audit*37+m)%1000000007
                    step.append(F(m-(32-m),32)*scale)
                u+=step[0];v+=step[1];w+=step[2]
                a=x-(u+w+v*w/64)
                b=y-((1-s)*v+s*w+(u**2-w**2)/64)
                e=max(abs(a),abs(b))
                need(e<=scale/4,'remainder')
                worst=max(worst,2*e/scale)
                if j==13:end=max(end,e)
                stages+=1
        yield 'setting',h
        for name,z in [('worst',worst),('end',end)]:
            integer=z*2**40
            need(integer.denominator==1,'normalization')
            yield name,int(integer)
    need(count==2601 and stages==36414 and lost==136,'trial count')
    yield 'cases',count
    yield 'stages',stages
    yield 'round_ties',ties
    yield 'plus_counts',audit
    yield 'negative_lost',lost
    yield 'fail',0

def decode(payload,ref):
    need(payload==ref,"digit ledger mismatch")
    return len(ref)
def parse(d,serial,ref):
    need(d['application']=='Q8C_Signs' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q8C_Signs.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q8C ')]
    need(d['payload']==rows,'serial payload')
    return decode(rows,ref)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    a=ap.parse_args()
    d=json.loads((a.folder/'Q8C_Signs.json').read_bytes())
    s=(a.folder/'Q8C_Signs.serial').read_bytes()
    ref=[f'Q8C {k} {v}' for k,v in trials()]
    need(len(ref)==33 and parse(d,s,ref)==33,'total')
    changes=[(b'DONE: exit 0',b'DONE: exit 1'),(d['elf'].encode(),b'1'*64)]
    for key in ['setting','end','worst','round_ties','stages','negative_lost','plus_counts','fail']:
        old=next(v for v in ref if v.startswith('Q8C '+key+' '))
        changes.append((old.encode(),(old+'1').encode()))
    for x,y in changes:
        v=s.replace(x,y,1)
        need(v!=s,'mutation fixture')
        m=dict(d,serial=sha256(v).hexdigest(),payload=[t for t in v.decode(errors='replace').splitlines() if t.startswith('Q8C ')])
        try:parse(m,v,ref)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    print('PASS Q8C guest: 2601 targets, 36414 sign updates, 10 mutations')
if __name__=='__main__':main()
