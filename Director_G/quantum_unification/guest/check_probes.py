"""Compare every nonzero coefficient of two independent expansions of W.
The guest propagates ket histories. The host pulls back local operators.
Use the host's exact Taylor intervals to check the guest's fixed-point values.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from math import factorial
import argparse,json,re,sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'checks'))
import probes as op
def need(b,n):
    if not b: raise RuntimeError(n)
def digest(f):return sha256(f.read_bytes()).hexdigest()

digits='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'
def read(d):
    r=0
    for c in d:
        need(c in digits,'alphabet')
        r=64*r+digits.index(c)
    return r

def decode(payload):
    cases=[]
    j=0
    def value(key):
        nonlocal j
        need(j<len(payload),'short row')
        v=payload[j].split(' ')
        need(v[:2]==['Q4',key] and len(v)==3 and re.fullmatch(r'0|[1-9][0-9]{0,11}',v[2]),key)
        j+=1
        return int(v[2])
    for i in range(11):
        need(value('case')==i,'case')
        need(value('paths')==(120 if i<2 else 560),'paths')
        p={}
        while j<len(payload) and payload[j].startswith('Q4 bins '):
            row=payload[j][8:]
            j+=1
            need(0<len(row)<=63 and len(row)%9==0,'word format')
            for h in range(0,len(row),9):
                k=read(row[h:h+2]),read(row[h+2])-32
                a,b=read(row[h+3:h+6])-131072,read(row[h+6:h+9])-131072
                need(k not in p and (a or b),'unique nonzero')
                p[k]=(a,b)
        need(value('terms')==len(p),'terms')
        mass=value('mass')
        need(mass==sum(abs(a)+abs(b) for a,b in p.values()),'mass')
        cases.append((p,mass,value('shifted')-10**9))
    need(value('fail')==0 and len(payload)==j,'end')
    return cases

def trunc(n,d):return n//d if n>=0 else -((-n)//d)
def integer(p,den,mass):
    scale=10**12
    z=F(5,2)
    need(z**33*scale<factorial(33),'Taylor remainder')
    # exp(5/2) < exp(3) < 27. Recurrence errors are measured
    # in the component maximum norm, with matrix norm <= 5/2.
    need(mass<=min(24*den,3*10**6) and 2*scale*mass<2**63,'capacity')
    need(28*24*10**9 < scale,'fixed margin')
    t=0
    for (d,k),(a,b) in p.items():
        need(0<=d and d+40*abs(k)<=2500,'domain')
        u,v=scale,0
        for j in range(32,0,-1):
            u,v=scale+trunc(-d*u-40*k*v,1000*j),trunc(40*k*u-d*v,1000*j)
            need(max(abs(u),abs(v))<=2*scale,'scale')
        t+=a*u-b*v
    return trunc(t,den*1000)

def oracle():
    out=[]
    for kind,n,skip in [('channel',30,-1),('channel',40,-1)]+[('state',23,i) for i in range(-1,8)]:
        p,den,_=op.packet(kind,n,skip)
        mass=sum(abs(a)+abs(b) for a,b in p.values())
        r=integer(p,den,mass)
        l,h=op.bracket(p,den)
        need(F(r-2,10**9)<l<=h<F(r+2,10**9),'independent enclosure')
        out.append((p,mass,r))
    return out

def parse(d,serial,oracle):
    need(d['application']=='QutritPair' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'QutritPair.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q4 ')]
    need(d['payload']==rows,'serial payload')
    need(decode(rows)==oracle,'polynomial or enclosure')

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    a=ap.parse_args()
    ref=oracle()
    d=json.loads((a.folder/'QutritPair.json').read_bytes())
    s=(a.folder/'QutritPair.serial').read_bytes()
    parse(d,s,ref)
    for x,y in [(b'DONE: exit 0',b'DONE: exit 1'),(b'Q4 case 2',b'Q4 case 1'),
                (b'Q4 fail 0',b'Q4 fail 1'),(b'Q4 paths 120',b'Q4 paths 121'),
                (b'Q4 bins AAggw',b'Q4 bins BAggw'),(b'Q4 terms 376',b'Q4 terms 377'),
                (b'956781399',b'956781398'),(d['elf'].encode(),b'1'*64)]:
        v=s.replace(x,y,1)
        need(v!=s,'mutation fixture')
        m=dict(d,serial=sha256(v).hexdigest(),payload=[t for t in v.decode(errors='replace').splitlines() if t.startswith('Q4 ')])
        try:parse(m,v,ref)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    print('PASS 11 guest witnesses,',sum(len(p) for p,_,_ in ref),'coefficients, 8 mutations')
if __name__=='__main__':main()
