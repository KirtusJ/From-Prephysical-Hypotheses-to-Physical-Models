"""Q8.B. Compare with centered rational moments and group by exact equality."""
from pathlib import Path
from hashlib import sha256
import argparse,json,re
here=Path(__file__).resolve().parent
from fractions import Fraction as F
from itertools import combinations
from math import comb,factorial
from collections import Counter
def need(b,n):
    if not b:raise RuntimeError(n)
def digest(f):return sha256(f.read_bytes()).hexdigest()

def mix(code,values):
    for x in values:
        need(x==int(x) and x>=0,'nonnegative integral entry')
        code=(code*257+int(x))%1000000007
    return code

def pairs(bag):
    return sum(comb(n,2) for n in Counter(bag).values())

def trials():
    a=F(1,64)+F(1,16)**2
    b=F(1,16)**3
    g=F(1,16)**4
    D=25600
    hist=Counter()
    code=0
    jets=[]
    for j in range(21,31):
        x=F(j,16)
        for r in range(52,77):
            h=F(r,100)
            c=1/h-F(1,16)
            v=x-a*h
            need(F(5,4)<c<F(11,4) and abs(v-c)<F(2,3),'inside')
            q=2*b*h-(a*h)**2
            u=2*(a*h)**3-6*a*b*h*h+6*g*h
            hist[(b>a*a*h)-(b<a*a*h)]+=1
            vec=(x,x*x+q,x**3+3*x*q+u)
            jets.append(vec)
            code=mix(code,(X*D**d for d,X in enumerate(vec,1)))
    same=pairs(w[:2] for w in jets)
    need(hist==Counter({-1:120,1:120,0:10}) and same==120 and not pairs(jets),'fold')
    for entry in [('rows',len(jets)),('singular',hist[0]),('left',hist[1]),
                  ('pairs',same),('separated',same-pairs(jets)),('jet',code)]:
        yield entry
    for k in range(1,5):
        yield 'k',k
        cases=[]
        code=0
        for times in combinations(range(11,21),k):
            for mask in range(2**k):
                mult=[1+int(x) for x in format(mask,'0'+str(k)+'b')[::-1]]
                row=tuple(sum(n**d*w for n,w in zip(times,mult)) for d in range(2*k))
                code=mix(code,row)
                cases.append(row)
        need(len(cases)==comb(10,k)*2**k and not pairs(cases),'time recovery')
        yield 'trains',len(cases)
        yield 'duplicates',pairs(cases)
        yield 'short',pairs(w[:-1] for w in cases)
        z=2*k-1
        diff=[sum((-1)**(z-i)*comb(z,i)*(11+i)**d for i in range(2*k)) for d in range(2*k)]
        need(diff==[0]*z+[factorial(z)],'missing moment')
        yield 'last',diff[-1]
        yield 'moments',code
    yield 'fail',0

def decode(payload,ref):
    need(payload==ref,"reading ledger mismatch")
    return len(ref)
def parse(d,serial,ref):
    need(d['application']=='Q8B_Readings' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q8B_Readings.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q8B ')]
    need(d['payload']==rows,'serial payload')
    return decode(rows,ref)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    a=ap.parse_args()
    d=json.loads((a.folder/'Q8B_Readings.json').read_bytes())
    s=(a.folder/'Q8B_Readings.serial').read_bytes()
    ref=[f'Q8B {k} {v}' for k,v in trials()]
    need(len(ref)==31 and parse(d,s,ref)==31,'total')
    for x,y in [(b'DONE: exit 0',b'DONE: exit 1'),(b'Q8B rows 250',b'Q8B rows 251'),
                (b'Q8B fail 0',b'Q8B fail 1'),(b'Q8B pairs 120',b'Q8B pairs 121'),
                (b'Q8B separated 120',b'Q8B separated 0'),(b'Q8B jet 277410472',b'Q8B jet 277410473'),
                (b'Q8B duplicates 0',b'Q8B duplicates 1'),(b'Q8B short 8',b'Q8B short 9'),
                (b'Q8B moments 567259868',b'Q8B moments 567259869'),(b'Q8B last 5040',b'Q8B last 5039'),
                (d['elf'].encode(),b'1'*64)]:
        v=s.replace(x,y,1)
        need(v!=s,'mutation fixture')
        m=dict(d,serial=sha256(v).hexdigest(),payload=[t for t in v.decode(errors='replace').splitlines() if t.startswith('Q8B ')])
        try:parse(m,v,ref)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    print('PASS Q8B guest: 120 aliases, 4520 time trains, 11 mutations')
if __name__=='__main__':main()
