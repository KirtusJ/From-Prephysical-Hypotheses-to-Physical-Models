"""Compare PCP-OS 3D bond sums with 1D column formulas.
The check uses only integers. It tests no continuum limit or state hypothesis.
"""
from math import isqrt, comb
from pathlib import Path
from hashlib import sha256
import argparse, re, json

here=Path(__file__).resolve().parent
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def digest(f):return sha256(f.read_bytes()).hexdigest()

def parse(d,serial,ref):
    need(d['application']=='Q14B_Range' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q14B_Range.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q14B ')]
    need(d['payload']==rows,'serial payload')
    need(rows==ref,'exact host comparison')

def compare():
    rows=[]
    for n in [*range(1,33),*range(48,129,16)]:
        disk=mass=energy=0
        for x in range(1-n,n):
            r=isqrt(n*n-x*x-1)
            disk+=2*r+1
            for y in range(-r,r+1):
                a=n*n-x*x-y*y
                k=isqrt(a-1)
                mass+=(2*k+1)*a-k*(k+1)*(2*k+1)//3
                # Three equivalent directions, two ends of each column.
                energy+=6*(a-k*k)**2+2*k*(4*k*k-1)
        h=4*comb(n+4,5)
        rows.append((n,disk,mass,energy,h,24*h))
    return rows

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    d=json.loads((args.folder/'Q14B_Range.json').read_bytes())
    serial=(args.folder/'Q14B_Range.serial').read_bytes()
    rows=compare()
    expected=['Q14B '+' '.join(map(str,row)) for row in rows]+['Q14B fail 0']
    parse(d,serial,expected)
    changes=[(b'DONE: exit 0',b'DONE: exit 1'),(d['elf'].encode(),b'0'*64)]
    for line in expected:
        x=line.encode()+b'\n'
        if x not in serial:x=line.encode()+b'\r\n'
        changes.append((x,x.replace(b'Q14B ',b'Q14B 1 ',1)))
    for x,y in changes:
        s=serial.replace(x,y,1)
        need(s!=serial,'missing changed line')
        bad=dict(d,serial=sha256(s).hexdigest(),
                 payload=[t for t in s.decode(errors='replace').splitlines() if t.startswith('Q14B ')])
        try:parse(bad,s,expected)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    for k in range(1,6):
        # A consistent but wrong prediction cannot pass against the actual serial.
        changed=[tuple(-v if i==k else v for i,v in enumerate(r)) for r in rows]
        other=['Q14B '+' '.join(map(str,row)) for row in changed]+['Q14B fail 0']
        try:parse(d,serial,other)
        except RuntimeError:continue
        raise RuntimeError('missed sign change')
    n=128
    # The beam's second difference is quadratic on 0..n+1.
    # Expanding it on this interval gives |d| <= 32*(n+2)^2.
    bound=max(3*(2*n+1)**3*n**4,(n+2)*(32*(n+2)**2)**2,
              (n+2)**5,16*(n+2)**4)
    need(max(max(r) for r in rows)<=bound<2**63,'integer width')
    result=dict(sizes=len(rows),coefficients=5*len(rows),terms_bound=bound,
                rejected_records=len(changes),rejected_signs=5,
                prediction_sha256=sha256('\n'.join(expected).encode()).hexdigest())
    if args.save:args.save.write_bytes((json.dumps(result,indent=2)+'\n').encode())
    print('PASS Q14B',json.dumps(result))
if __name__=='__main__':main()
