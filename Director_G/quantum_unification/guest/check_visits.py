"""Closed-form comparison with the guest's piecewise integration.
Residues test identities. They do not bound real errors.
"""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import argparse,json,re
here=Path(__file__).resolve().parent
def need(b,n):
    if not b:raise RuntimeError(n)
def digest(f):return sha256(f.read_bytes()).hexdigest()

def trials():
    p=2013265921
    def mod(x):
        return x.numerator*pow(x.denominator,-1,p)%p
    def I(n):
        # tan²(pi/(2n)) from a primitive 2n-th root
        w=pow(31,(p-1)//(2*n),p)
        cos2=w+pow(w,-1,p)
        t=(2-cos2)*pow(2+cos2,-1,p)%p
        return t*pow(6*(3-t),-1,p)%p
    for l in (2,3,5):
        need(pow(31,(p-1)//l,p)!=1,'generator')
    rows=[n for n in range(2,961) if (p-1)%(4*n)==0]
    sig=0
    for n in rows:
        first=mod(n*F(-1,4)**(n-1)/2)
        area=mod(F(I(n)-I(2*n),4))
        for v in (n,first,first,area):
            sig=(sig*65537+v)%p
    for k in range(2,258):
        t=F(1,k)
        for v in (-2*t**6,0,t**8/(2+2*t)):
            sig=(sig*65537+mod(v))%p
    return [('grids',len(rows)),('zeros',sum(2*n-2 for n in rows)),
            ('first',2*len(rows)),('five',256),('perturbed',256),
            ('integral_digest',sig),('fail',0)]

def decode(payload,ref):
    need(payload==ref,"schedule ledger mismatch")
    return len(ref)
def parse(d,serial,ref):
    need(d['application']=='Q11_Visits' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q11_Visits.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q11 ')]
    need(d['payload']==rows,'serial payload')
    return decode(rows,ref)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    a=ap.parse_args()
    d=json.loads((a.folder/'Q11_Visits.json').read_bytes())
    s=(a.folder/'Q11_Visits.serial').read_bytes()
    ref=[f'Q11 {k} {v}' for k,v in trials()]
    need(len(ref)==7 and parse(d,s,ref)==7,'total')
    changes=[(b'DONE: exit 0',b'DONE: exit 1'),(d['elf'].encode(),b'1'*64)]
    for key in [r.split()[1] for r in ref]:
        old=next(v for v in ref if v.startswith('Q11 '+key+' '))
        changes.append((old.encode(),(old+'1').encode()))
    for x,y in changes:
        v=s.replace(x,y,1)
        need(v!=s,'mutation fixture')
        m=dict(d,serial=sha256(v).hexdigest(),payload=[t for t in v.decode(errors='replace').splitlines() if t.startswith('Q11 ')])
        try:parse(m,v,ref)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    print('PASS Q11 guest: visit moments, primitive overlap and 9 mutations')
if __name__=='__main__':main()
