"""Check the guest's 24-slot permutation sum by multiplying the
already antisymmetrized pairs as Laurent polynomials on the two-torus.
"""
from collections import Counter,defaultdict
from itertools import combinations_with_replacement,product
from math import comb,factorial,prod
from pathlib import Path
from hashlib import sha256
import argparse,json,re
here=Path(__file__).resolve().parent
def need(b,n):
    if not b:raise RuntimeError(n)
def digest(f):return sha256(f.read_bytes()).hexdigest()

def trials():
    K=8
    modes=[(d,s*j,u) for d in (1,-1) for j in range(1,2*K,2)
           for s in (1,-1) for u in (0,1)]
    M=len(modes)
    pairs=defaultdict(list)
    for i,(di,ni,ci) in enumerate(modes):
        if ci:continue
        for j,(dj,nj,cj) in enumerate(modes):
            if cj:pairs[(ni+nj,di*ni+dj*nj)].append((i,j,nj-ni,dj*nj-di*ni))
    full=Counter()
    bad=Counter()
    for (et,ex),us in list(pairs.items()):
        for a,b,dt,dx in us:
            for c,d,gt,gx in pairs[-et,-ex]:
                key=tuple(sorted((a,b,c,d)))
                full[key]+=dt*gt-dx*gx
                bad[key]+=dt*gt
    direct=Counter()
    for a,b,c,d in product(range(0,M//2,2),range(0,M//2,2),range(M//2,M,2),range(M//2,M,2)):
        ia,ib,ic,id_=a,b+1,c,d+1
        na,nb,nc,nd=[modes[i][1] for i in (ia,ib,ic,id_)]
        if na==-nb and nc==-nd:
            direct[tuple(sorted((ia,ib,ic,id_)))]+=6*(nb-na)*(nd-nc)
    need(full==direct,'direct chiral charge')
    monomials=comb(M+3,4)
    nres=same=cancellations=0
    for key in combinations_with_replacement(range(M),4):
        row=[modes[j] for j in key]
        if sum(r[1] for r in row) or sum(r[1]*r[0] for r in row):continue
        nres+=1
        if row[0][0]==row[-1][0]:
            same+=1
            need(not full[key],'pure chirality')
        elif sum(r[2] for r in row)==2 and not full[key]:cancellations+=1
    checksum=weight=mx=count=0
    for key,v in sorted(full.items()):
        if not v:continue
        count+=1
        packed=0
        for j in key:packed=packed*M+j
        value=v*prod(factorial(c) for c in Counter(key).values())
        weight+=abs(value)
        mx=max(mx,abs(value))
        checksum=(checksum*65537+packed*32768+value+16384)%1000000007
    mistakes=sum(bad[key]!=v for key,v in full.items())
    need(count==(2*K)**2 and mistakes and cancellations,'adverse control')
    return [('max_n',2*K-1),('monomials',monomials),('resonant',nres),('one_side',same),
            ('cancelled',cancellations),('nonzero',count),('absolute',weight),('largest',mx),
            ('ordered_digest',checksum),('time_only_mismatches',mistakes),('fail',0)]

def decode(payload,ref):
    need(payload==ref,"coefficient ledger mismatch")
    return len(ref)
def parse(d,serial,ref):
    need(d['application']=='Q10_Resonance' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q10_Resonance.c'),'source')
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
    d=json.loads((a.folder/'Q10_Resonance.json').read_bytes())
    s=(a.folder/'Q10_Resonance.serial').read_bytes()
    ref=[f'Q10 {k} {v}' for k,v in trials()]
    need(len(ref)==11 and parse(d,s,ref)==11,'total')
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
    print('PASS Q10 guest: antisymmetric polynomial products and 13 mutations')
if __name__=='__main__':main()
