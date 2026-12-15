"""Compare PCP-OS leg enumeration with analytic polynomials.
The check uses only integers. It tests no continuum limit or state hypothesis.
"""
from itertools import product
from pathlib import Path
from hashlib import sha256
import argparse, re, json

here=Path(__file__).resolve().parent
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def digest(f):return sha256(f.read_bytes()).hexdigest()

def parse(d,serial,ref):
    need(d['application']=='Q14_Density' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q14_Density.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q14 ')]
    need(d['payload']==rows,'serial payload')
    need(rows==ref,'exact host comparison')

def compare():
    rows=[]
    for t,x,y,z in product(range(-2,3),repeat=4):
        q=x*x+y*y+z*z-t*t
        if q<=0:continue
        r=q+2*t*t
        a=16*r**2-4*q**2
        b=64*r**3-36*r*q**2-2*q**3
        f=256*r**4-192*r**2*q**2+20*q**4
        need(a>0 and b>0 and f>0,"sign")
        rows.append((t,x,y,z,2*20736*a,-10368*b,5408*f))
    return rows

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    d=json.loads((args.folder/'Q14_Density.json').read_bytes())
    serial=(args.folder/'Q14_Density.serial').read_bytes()
    rows=compare()
    expected=['Q14 '+' '.join(map(str,row)) for row in rows]+['Q14 fail 0']
    parse(d,serial,expected)
    changes=[(b'DONE: exit 0',b'DONE: exit 1'),(d['elf'].encode(),b'0'*64)]
    for line in expected:
        x=line.encode()+b'\n'
        if x not in serial:x=line.encode()+b'\r\n'
        changes.append((x,x.replace(b'Q14 ',b'Q14 1 ',1)))
    for x,y in changes:
        s=serial.replace(x,y,1)
        need(s!=serial,'missing changed line')
        bad=dict(d,serial=sha256(s).hexdigest(),
                 payload=[t for t in s.decode(errors='replace').splitlines() if t.startswith('Q14 ')])
        try:parse(bad,s,expected)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    for k in range(4,7):
        # A consistent but wrong prediction cannot pass against the actual serial.
        changed=[tuple(-v if i==k else v for i,v in enumerate(r)) for r in rows]
        other=['Q14 '+' '.join(map(str,row)) for row in changed]+['Q14 fail 0']
        try:parse(d,serial,other)
        except RuntimeError:continue
        raise RuntimeError('missed sign change')
    bound=48*4**4*20736*28**4
    need(max(abs(t) for r in rows for t in r[4:])<=bound<2**63,'integer width')
    result=dict(directions=len(rows),coefficients=3*len(rows),terms_bound=bound,
                rejected_records=len(changes),rejected_signs=3,
                prediction_sha256=sha256('\n'.join(expected).encode()).hexdigest())
    if args.save:args.save.write_bytes((json.dumps(result,indent=2)+'\n').encode())
    print('PASS Q14',json.dumps(result))
if __name__=='__main__':main()
