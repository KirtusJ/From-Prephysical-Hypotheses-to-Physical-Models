"""Q5. Check the guest's directed-rounding witnesses in exact rationals.
The joint signatures of all rows, the elementary tail estimate and positivity
suffice. The power method used to construct the vectors is not trusted.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from math import factorial
import argparse,json,re,sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'checks'))
from diamonds import claims
def need(b,n):
    if not b: raise RuntimeError(n)
def digest(f):return sha256(f.read_bytes()).hexdigest()

N=18
scale=10**16
unit=10**12

def rounded(p,a,w,up):
    def step(x,y):
        return -((-x)//y) if up else x//y
    def start():
        s=scale
        for j in range(p):
            s=step(s*a*2,unit*max(j,1))
        yield s
        for j in range(1,N+1):
            s=step(step(s*a*2,unit*j)*a*2,unit*(p+j-1))
            yield s
    c=list(start())
    return ([sum(step(c[j]*w[j],scale*(p+i+j)) for j in range(N)) for i in range(N)],
            step(2*c[N],p+N))

def verify(h,x,w):
    need(len(w)==N and all(0<u<=scale for u in w),'row weights')
    p=2*h
    need(0<x-2<x+2<2*unit and 2*16<(N+1)*(p+N),'ratio in the tail')
    def c(a,j):
        return F(2*a,unit)**(p+2*j)/(factorial(j)*factorial(p+j-1))
    def exact(a,i):
        return sum(c(a,j)*w[j]/(p+i+j) for j in range(N))
    below,tail=rounded(p,x-2,w,True)
    above,_=rounded(p,x+2,w,False)
    need(tail>=2*scale*c(x-2,N)/(p+N),'tail upper envelope')
    for i in range(N):
        need(exact(x-2,i)<=below[i] and below[i]+tail<w[i] and
             w[i]<above[i]<=exact(x+2,i),('sandwich',h,i))
    return [tail]+[u-v-tail for u,v in zip(w,below)]+[v-u for u,v in zip(w,above)]

def decode(payload):
    j=0
    def value(key):
        nonlocal j
        need(j<len(payload),'short row')
        v=payload[j].split(' ')
        need(v[:2]==['Q5',key] and len(v)==3 and re.fullmatch(r'0|[1-9][0-9]{0,17}',v[2]),key)
        j+=1
        return int(v[2])
    witnesses=[]
    for h,x in enumerate(claims[0],1):
        need(value('weight')==h and value('center')==x,'proposal')
        w=[value('w') for _ in range(N)]
        data=[value('tail')]+[value('below') for _ in w]+[value('above') for _ in w]
        need(data==verify(h,x,w),'slack')
        witnesses.append((h,x,w))
    need(j+1==len(payload) and value('fail')==0 and len(witnesses)==4,'end')
    return witnesses

def parse(d,serial):
    need(d['application']=='ConePair' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'ConePair.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q5 ')]
    need(d['payload']==rows,'serial payload')
    return decode(rows)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    a=ap.parse_args()
    d=json.loads((a.folder/'ConePair.json').read_bytes())
    s=(a.folder/'ConePair.serial').read_bytes()
    checks=parse(d,s)
    lemmas=(here.parent/'lean/ConeRows.lean').read_text(encoding='utf8')
    for h,x,w in checks:
        weights=re.search(r'def w'+str(h)+r' : List Nat :=\s*\[([0-9,\s]+)\]',lemmas)
        need(weights and list(map(int,weights[1].split(',')))==w,'Lean weights')
        need(f'theorem h{h} : passes {h} {x} w{h} = true' in lemmas,'Lean root')
    for x,y in [(b'DONE: exit 0',b'DONE: exit 1'),(b'Q5 w 10000000000000000',b'Q5 w 1000'),
                (b'Q5 fail 0',b'Q5 fail 1'),(b'Q5 weight 4',b'Q5 weight 1'),
                (b'Q5 tail 1',b'Q5 tail 0'),(b'Q5 center 60',b'Q5 center 61'),
                (b'Q5 above ',b'Q5 above 9'),(d['elf'].encode(),b'1'*64)]:
        v=s.replace(x,y,1)
        need(v!=s,'mutation fixture')
        m=dict(d,serial=sha256(v).hexdigest(),payload=[t for t in v.decode(errors='replace').splitlines() if t.startswith('Q5 ')])
        try:parse(m,v)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    print('PASS Q5 guest:',len(checks),'sign brackets,',2*N*len(checks),'exact row bounds, 8 mutations')
if __name__=='__main__':main()
