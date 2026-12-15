"""Check the local radiation wave, stress and three deformations against direct formulas."""
from math import comb
from pathlib import Path
from hashlib import sha256
import argparse, re, json

here=Path(__file__).resolve().parent
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def digest(f):return sha256(f.read_bytes()).hexdigest()

def parse(d,serial,ref):
    need(d['application']=='Q15_Radiation' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q15_Radiation.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q15 ')]
    need(d['payload']==rows,'serial payload')
    need(rows==ref,'exact host comparison')

def compare():
    # Differentiate the mean equation directly, without wave propagation.
    rows=[]
    for u in [-2,3]:
        for D in [-4,3]:
            for a in [0,1]:
                for l in [-1,0,1]:
                    def S(n):
                        return 2*D*(n==0)+30*l*comb(4,n)-6*a*(-1)**n*comb(n+3,3)
                    def q(n):
                        if n==0:return u+D-a+l
                        if n==1:return u+2*D+2*a+6*l
                        den=(n-1)*n
                        need(S(n-2)%den==0,'non-integral second primitive')
                        return S(n-2)//den
                    for n in range(15):
                        # Removing mixed data removes just the odd part of q.
                        miss=(n-1)*q(n) if n%2 else (n+1)*q(n+1)
                        double=-n*q(n)-(n+1)*q(n+1)
                        vacuum=-6*a*(-1)**n*(n+1)
                        rows.append((u,D,a,l,n,S(n),q(n+2),0,0,miss,double,vacuum))
    return rows

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    d=json.loads((args.folder/'Q15_Radiation.json').read_bytes())
    serial=(args.folder/'Q15_Radiation.serial').read_bytes()
    rows=compare()
    expected=['Q15 '+' '.join(map(str,row)) for row in rows]+['Q15 fail 0']
    parse(d,serial,expected)
    changes=[(b'DONE: exit 0',b'DONE: exit 1'),(d['elf'].encode(),b'0'*64)]
    for line in expected:
        x=line.encode()+b'\n'
        if x not in serial:x=line.encode()+b'\r\n'
        changes.append((x,x.replace(b'Q15 ',b'Q15 1 ',1)))
    for x,y in changes:
        s=serial.replace(x,y,1)
        need(s!=serial,'missing changed line')
        bad=dict(d,serial=sha256(s).hexdigest(),
                 payload=[t for t in s.decode(errors='replace').splitlines() if t.startswith('Q15 ')])
        try:parse(bad,s,expected)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    for k in range(12):
        # A consistent but wrong prediction cannot pass against the actual serial.
        changed=[tuple(1-v if i==k else v for i,v in enumerate(r)) for r in rows]
        other=['Q15 '+' '.join(map(str,row)) for row in changed]+['Q15 fail 0']
        try:parse(d,serial,other)
        except RuntimeError:continue
        raise RuntimeError('missed reflected column')
    # In the guest, propagated coefficient (n,j) before the next step is
    # (2j+n+2)*binom(2j+n+1,n)*q_(2j+n+2). For n+2j<=16, |q|<=64.
    # The next multiplication is by at most 18^2, before division.
    bound=18*2**17*64*18**2
    need(max(abs(x) for row in rows for x in row)<=bound<2**63,'integer width')
    active=[sum(r[k]!=0 for r in rows) for k in (9,10,11)]
    need(min(active)>0 and len(rows)==360 and all(not r[7] and not r[8] for r in rows),
         'test selection')
    result=dict(rows=len(rows),predictions=7*len(rows),terms_bound=bound,
                missing_mixed=active[0],double_cross=active[1],reverse_anomaly=active[2],
                rejected_records=len(changes),rejected_columns=12,
                prediction_sha256=sha256('\n'.join(expected).encode()).hexdigest())
    if args.save:args.save.write_bytes((json.dumps(result,indent=2)+'\n').encode())
    print('PASS Q15',json.dumps(result))
if __name__=='__main__':main()
