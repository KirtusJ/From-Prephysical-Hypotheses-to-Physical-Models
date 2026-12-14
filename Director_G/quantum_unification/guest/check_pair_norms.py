"""Host verifier of the vacuum interaction. No quartet enumeration.
Use sums at a fixed frequency difference, then permutation invariants.
All norms in the calculation carry a factor of ell squared.
"""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import argparse,json,re
here=Path(__file__).resolve().parent
def need(b,n):
    if not b:raise RuntimeError(n)
def digest(f):return sha256(f.read_bytes()).hexdigest()

def norms(k):
    H=[F(0)]
    for j in range(1,k+1):H.append(H[-1]+F(1,2*j-1))
    S=k*(4*k*k-1)//3
    P2=8*S*H[k]**2
    A=4*S*sum(F(1,i*i) for i in range(1,2*k,2))
    B=2*k*k*H[k]
    C=4*k*k
    for d in range(1,k):
        n=k-d
        prod=n*(4*n*n-1)//3+2*d*n*n
        A+=4*prod*(2*H[d]+H[n]-H[k])/d
        B+=2*((k*k-d*d)*(H[n]+H[d])+n*n*(H[k]-H[d]))
        C+=8*n*n
    P4=3*(A-2*B+C)
    need(P4>0 and P2>0,'positive norms')
    return P2,P4

def trials():
    p=10**9+7
    def mod(v):
        return v.numerator*pow(v.denominator,-1,p)%p
    total=active=changed=nonzero=rows=sig=0
    for k in [*range(1,25),32,48,64]:
        a,b=norms(k)
        # The squared unsymmetrized coefficient has a 4-edge
        # support with zero sum at each vertex, giving 4/3.
        wrong=b*F(4,3)
        count=(2*(2*k)**3+2*k)//3
        holes=8*sum(range(1,(2*k-1)//3+1,2))
        total+=count
        nonzero+=count-holes
        changed+=mod(wrong)!=mod(b)
        active+=mod(b)!=0
        for z in (k,mod(a),mod(b),mod(wrong)):
            sig=(65537*sig+z)%p
        rows+=1
    return [('bands',rows),('tuples',total),('nonzero',nonzero),
            ('changed_by_exchange',changed),('active',active),('norm_digest',sig),('fail',0)]

def decode(payload,ref):
    need(payload==ref,"coefficient ledger mismatch")
    return len(ref)
def parse(d,serial,ref):
    need(d['application']=='Q10_Pairs' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q10_Pairs.c'),'source')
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
    d=json.loads((a.folder/'Q10_Pairs.json').read_bytes())
    s=(a.folder/'Q10_Pairs.serial').read_bytes()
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
    print('PASS Q10 guest: interaction creation norms and 9 mutations')
if __name__=='__main__':main()
