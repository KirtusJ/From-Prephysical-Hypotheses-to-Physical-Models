"""Compare spin return counts by orthogonal functions and lattice counts by convolution."""
from collections import Counter
from math import comb, isqrt
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import argparse, re, json

here=Path(__file__).resolve().parent
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def digest(f):return sha256(f.read_bytes()).hexdigest()

def parse(d,serial,ref):
    need(d['application']=='Q15D_Spin' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q15D_Spin.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q15D ')]
    need(d['payload']==rows,'serial payload')
    need(rows==ref,'exact host comparison')


def return_count(n,j,a):
    # Symmetric Walsh polynomial decomposition of the collective observable.
    z=F(8-a,8)
    diag=F(0)
    for k in range(n+1):
        q=sum((-1)**l*comb(j,l)*comb(n-j,k-l) for l in range(k+1))
        diag+=z**k*F(q*q,comb(n,k))
    numerator=diag*comb(n,j)*8**n
    need(numerator.denominator==1, 'integer law')
    return int(numerator)


def lattice(r):
    # Sum over shells of horizontal two-vectors. The remaining two-vector
    # is counted in the full disk, then reflected about one axis.
    r2=r*r
    pairs=Counter(i*i+j*j for i in range(-r,r+1) for j in range(-r,r+1))
    total=0
    prefix=[]
    for t in range(r2+1):
        total+=pairs[t]
        prefix.append(total)
    plane=sum(n*(2*isqrt(r2-t)+1) for t,n in pairs.items() if t<=r2)
    full=sum(n*prefix[r2-t] for t,n in pairs.items() if t<=r2)
    need((full-plane)%2==0,'reflection')
    return (2,r,plane,(full-plane)//2,(full+plane)//2,full)


def compare():
    rows=[(1,n,j,a,return_count(n,j,a),16**n)
          for n in range(1,16) for a in (0,1,2,3,4,6,8)
          for j in range(n+1)]
    rows.extend(lattice(r) for r in [*range(1,25),32,48,64])
    return rows


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    d=json.loads((args.folder/'Q15D_Spin.json').read_bytes())
    serial=(args.folder/'Q15D_Spin.serial').read_bytes()
    rows=compare()
    expected=['Q15D '+' '.join(map(str,row)) for row in rows]+['Q15D fail 0']
    parse(d,serial,expected)
    changes=[(b'DONE: exit 0',b'DONE: exit 1'),(d['elf'].encode(),b'0'*64)]
    for line in expected:
        x=line.encode()+b'\n'
        if x not in serial:x=line.encode()+b'\r\n'
        changes.append((x,x.replace(b'Q15D ',b'Q15D 1 ',1)))
    for x,y in changes:
        s=serial.replace(x,y,1)
        need(s!=serial,'missing changed line')
        bad=dict(d,serial=sha256(s).hexdigest(),
                 payload=[t for t in s.decode(errors='replace').splitlines() if t.startswith('Q15D ')])
        try:parse(bad,s,expected)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    for k in range(6):
        # A consistent but wrong prediction cannot pass against the actual serial.
        changed=[tuple(1-v if i==k else v for i,v in enumerate(r)) for r in rows]
        other=['Q15D '+' '.join(map(str,row)) for row in changed]+['Q15D fail 0']
        try:parse(d,serial,other)
        except RuntimeError:continue
        raise RuntimeError('missed reflected column')
    spins=[x for x in rows if x[0]==1]
    balls=[x for x in rows if x[0]==2]
    need(len(spins)==945 and len(balls)==27,'test count')
    for _,n,j,a,numerator,denom in spins:
        need(0<numerator<=denom,'return probability')
        if not a:need(numerator==denom,'identity')
        if a==8:need(numerator==comb(n,j)*8**n,'independent')
    result=dict(rows=len(rows),spin_rows=len(spins),lattice_rows=len(balls),
                rejected_records=len(changes),rejected_columns=6,
                largest_denominator=max(x[-1] for x in spins),
                samples=[s[1:] for s in balls if s[1] in [4,8,16,32,64]],
                prediction_sha256=sha256(('\n'.join(expected)+'\n').encode()).hexdigest())
    if args.save:args.save.write_bytes((json.dumps(result,indent=2)+'\n').encode())
    print('PASS Q15D',json.dumps(result))


if __name__=='__main__':main()
