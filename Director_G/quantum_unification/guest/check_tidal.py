"""Rational, center-of-cavity check on the guest's reverse shell integral.
The guest integrates pieces in (r,t) modulo a prime. Here the full result
comes from the eighth derivative of the smooth-step density paired against
F+H. For the dropped-term control only, use an independent convolution.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
from math import comb, factorial as fac
import argparse,json,re
here=Path(__file__).resolve().parent
def need(b,n):
    if not b: raise RuntimeError(n)
def digest(f):return sha256(f.read_bytes()).hexdigest()

# Polynomials in ascending order, coefficients in the rationals.
P=1000003
def mod(x):return x.numerator*pow(x.denominator,-1,P)%P
def conv(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def into(a,h):
    # a(t+h)
    return [sum(a[j]*comb(j,i)*h**(j-i) for j in range(i,len(a))) for i in range(len(a))]
def der(a,k):
    return [a[j]*(fac(j)//fac(j-k)) for j in range(k,len(a))]
def prim(a):
    return [0]+[x*Q(1,j+1) for j,x in enumerate(a)]
def value(p,x):return sum(v*x**j for j,v in enumerate(p))
def integrate(a,l,r):return value(prim(a),r)-value(prim(a),l)

def beta(w):
    f=[0]*12+[comb(12,j)*(-1)**j*w**(12-j) for j in range(13)]
    d=integrate(f,0,w)
    return [v/d for v in f]
g=beta(2)
def pair(d,t0,W,s0,sign,rhs):
    """x in [0,W] with polynomial d, t=x+t0.
    Integrate against sign*(t-12)^8 ramp((t-s0)/2) or its eighth derivative."""
    p=into([0]*8+[sign],t0-12)
    q=conv(p,into(prim(g),t0-s0))
    l=min(W,max(0,s0-t0))
    r=min(W,max(0,s0+2-t0))
    return integrate(conv(d,der(q,rhs)),l,r)+integrate(conv(d,der(p,rhs)),r,W)
def distribution():
    # Convolve U in [0,2] with 2(R-8) in [0,4]. Expand both
    # densities as differences of truncated powers about their endpoints.
    parts=[]
    for i in (0,2):
        for j in (0,4):
            a=into(g,i)
            b=into(beta(4),j)
            p=[0]*50
            for u,x in enumerate(a):
                for v,y in enumerate(b):
                    p[u+v+1]+=x*y*Q(fac(u)*fac(v),fac(u+v+1))
            parts.append((i+j,1 if bool(i)==bool(j) else -1,p))
    need(sum(sign*integrate(d,0,6-k) for k,sign,d in parts)==1,'convolution area')
    return parts
def check():
    need(all(P%i for i in range(2,1001)),'prime')
    need(integrate(g,0,2)==1,'unit bump')
    need(all(value(der(g,i),x)==0 for i in range(12) for x in [0,2]),'endpoint jets')
    parts=distribution()
    out=['Q3 modulus '+str(P),'Q3 moments 126']
    rows=[]
    for lo in [10,11,12,23,24,25,26,27,32]:
        center=pair(der(g,8),lo,2,-3,1,0)+pair(der(g,8),lo,2,25,-1,0)
        direct=pair(g,lo,2,-3,1,8)+pair(g,lo,2,25,-1,8)
        need(center==direct,'parts')
        # Kinetic term alone includes spurious retarded-advanced products.
        # Use R and 18-R identically distributed for the earlier argument.
        spurious=sum(sign*(pair(d,lo-20+k,6-k,-3,1,8)+
                           pair(d,lo+16+k,6-k,25,-1,8))
                     for k,sign,d in parts)
        phase=-Q(256,315)*center
        missing=-Q(256,315)*(center+spurious)
        if lo<=23:need(phase==-32768,'plateau')
        if lo>=27:need(phase==0,'zero')
        if lo==11:need(missing==0,'lost signal')
        out.extend([f'Q3 start {lo}',f'Q3 phase {mod(phase)}',f'Q3 missing {mod(missing)}'])
        rows.append(dict(start=lo,phase=str(phase),missing=str(missing)))
    out.append('Q3 fail 0')
    return out,dict(units='pi^2 G, amplitudes one',modulus=P,rows=rows)
def parse(d,serial,oracle):
    need(d['application']=='TidalPair' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'TidalPair.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q3 ')]
    need(rows==d['payload']==oracle,'wrong payload or order')

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    ap.add_argument('--save',type=Path)
    a=ap.parse_args()
    oracle,rows=check()
    d=json.loads((a.folder/'TidalPair.json').read_bytes())
    s=(a.folder/'TidalPair.serial').read_bytes()
    parse(d,s,oracle)
    for x,y in [(b'DONE: exit 0',b'DONE: exit 1'),(b'Q3 start 24',b'Q3 start 23'),
                (b'Q3 fail 0',b'Q3 fail 1'),(b'Q3 missing 0',b'Q3 missing 1'),
                (b'Q3 phase 967235',b'Q3 phase 0'),(d['elf'].encode(),b'1'*64)]:
        v=s.replace(x,y)
        need(v!=s,'mutation')
        m=dict(d,serial=sha256(v).hexdigest(),payload=[t for t in v.decode(errors='replace').splitlines() if t.startswith('Q3 ')])
        try:parse(m,v,oracle)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    if a.save:a.save.write_text(json.dumps(rows,indent=2)+'\n',encoding='utf8',newline='\n')
    print('PASS 9 integrated phases and 9 altered pulses, all residues, 6 mutations')
if __name__=='__main__':main()
