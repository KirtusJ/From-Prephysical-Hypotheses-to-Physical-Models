"""Independent combinatorial comparison with the saved PCP-OS experiment.
Works over a pair-transition table of possible pair masses plus self-loops.
The normalizer and checks do not execute the guest program. Python 3.11+.
"""
from collections import Counter
from itertools import product
from math import prod
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from fractions import Fraction as Q
import json, re, sys
here=Path(__file__).resolve().parent
def need(p,msg):
    if not p: raise RuntimeError(msg)
def digest(p):return sha256(p.read_bytes()).hexdigest()
copies={0:1,1:4,2:4,4:4,5:8,8:4}
# For active i,j, count unordered output *types* per four relative phases.
# Each comes from |u+v|^2/2 = s/2 + Re(u.v*). For example u.v* for
# masses 1 and 5 has absolute real part either 1 or 2, with equal counts.
split={(0,0):{(0,0):4},(0,2):{(1,1):4},(1,1):{(0,2):2,(1,1):2},
       (0,4):{(2,2):4},(2,2):{(0,4):2,(2,2):2},
       (1,5):{(1,5):2,(2,4):2},(2,4):{(1,5):4},
       (0,8):{(4,4):4},(4,4):{(0,8):2,(4,4):2}}
def law(x):
    if 5 in x:
        if 0 in x: return tuple({0:0,1:9,2:6,5:9}[m] for m in x)
        return tuple(9 if m==5 else 5 for m in x)
    return tuple(3*m for m in x)
def r(k):
    return (1-Q(-1,2)**k)/3
def ref():
    ans=Counter()
    hist=Counter()
    patterns=set()
    for x in product(copies,repeat=4):
        if sum(x)!=8: continue
        patterns.add(tuple(sorted(x)))
        w=prod(copies[v] for v in x)
        ans['rows']+=w
        if 5 in x: ans['five']+=w
        p=law(x)
        need(sum(p)==24 and min(p)>=0,'law')
        if 0 in x:
            ans['padded']+=w
            for i,m in enumerate(x):
                d=Q(m,8).denominator.bit_length()-1
                a=Q(m,8) if d==0 else r(d)
                need(a*24==p[i],'padding')
        # The sum over all ordered states is exchangeable. Fix (0,1)
        # and (2,3) in the double test and multiply by their orbit sizes.
        A=split.get(tuple(sorted(x[:2])),{})
        B=split.get(tuple(sorted(x[2:])),{})
        need(bool(A)==bool(B)==(sum(x[:2])%2==0),'eligibility')
        if not A:
            ans['outside']+=72*w
            continue
        for y,n in A.items():
            q=law(y+x[2:])
            block=abs(sum(p[:2])-sum(q[:2]))
            # For a partition with three parts TV is the maximum absolute
            # discrepancy on one part (the guest uses half the 1-norm).
            t=max(block,abs(p[2]-q[2]),abs(p[3]-q[3]))
            hist[t]+=6*w*n
            ans['single']+=6*w*n
            for z,l in B.items():
                t=abs(sum(p[:2])-sum(law(y+z)[:2]))
                hist[t]+=3*w*n*l
                ans['parallel']+=3*w*n*l
    need(len(patterns)==7 and max(hist)==4 and ans['rows']==9328,'finite universe')
    ans['worst_24']=max(hist)
    ans['tight']=hist[4]
    for i in range(5):ans['count'+str(i)]=hist[i]
    ans['fail']=0
    return dict(ans)
def parse(d,serial,oracle):
    need(d['application']=='BlankPort' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'BlankPort.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q1 ')]
    need(rows==d['payload'] and len(rows)==len(oracle),'payload')
    got={}
    for line in rows:
        m=re.fullmatch('Q1 ([A-Za-z0-9_]+) ([0-9]+)',line)
        need(m and m[1] not in got,'schema')
        got[m[1]]=int(m[2])
    need(got==oracle,'incorrect answer')
def main():
    folder=Path(sys.argv[1]) if len(sys.argv)>1 else here/'logs'
    rec=json.loads((folder/'BlankPort.json').read_bytes())
    raw=(folder/'BlankPort.serial').read_bytes()
    expected=ref()
    parse(rec,raw,expected)
    print('reference',json.dumps(expected,sort_keys=True))
    # Rehash each altered serial and align its payload before checking it.
    for before,after in [(b'DONE: exit 0',b'DONE: exit 2'),(b'Q1 rows 9328',b'Q1 rows 9329'),
                         (b'Q1 fail 0',b'Q1 fail 1'),(b'Q1 count1 0',b'Q1 count0 0'),
                         (b'Q1 worst_24 4',b'Q1 worst_24 3'),(rec['elf'].encode(),b'0'*64)]:
        r=raw.replace(before,after)
        need(r!=raw,'mutation')
        d=deepcopy(rec)
        d['serial']=sha256(r).hexdigest()
        d['payload']=[t for t in r.decode(errors='replace').splitlines() if t.startswith('Q1 ')]
        try: parse(d,r,expected)
        except RuntimeError:continue
        raise RuntimeError('missed corruption')
    print('PASS all reference fields and 6 altered copies')
if __name__=='__main__':main()
