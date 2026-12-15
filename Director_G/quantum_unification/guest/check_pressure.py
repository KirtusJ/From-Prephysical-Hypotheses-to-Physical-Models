"""Compare the Cartesian pressure calculation to closed radial coefficients."""
from math import prod
from pathlib import Path
from hashlib import sha256
import argparse, re, json

here=Path(__file__).resolve().parent
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def digest(f):return sha256(f.read_bytes()).hexdigest()

def parse(d,serial,ref):
    need(d['application']=='Q14C_Pressure' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q14C_Pressure.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q14C ')]
    need(d['payload']==rows,'serial payload')
    need(rows==ref,'exact host comparison')

def compare():
    scale=prod(range(1,18,2))
    rows=[]
    for q in range(4):
        for j in (1,2):
            for t in range(8):
                for n in range(8-t):
                    # Restrict to the line (s,s,s) before taking the 2n derivative.
                    factor=-j*(scale//(2*n+1))*3**n
                    right=factor*(2*q)**n*int(t==0)
                    control=factor*(3*q)**n*q**t
                    rows.append((q,j,t,n,right,control))
    return rows

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    d=json.loads((args.folder/'Q14C_Pressure.json').read_bytes())
    serial=(args.folder/'Q14C_Pressure.serial').read_bytes()
    rows=compare()
    expected=['Q14C '+' '.join(map(str,row)) for row in rows]+['Q14C fail 0']
    parse(d,serial,expected)
    changes=[(b'DONE: exit 0',b'DONE: exit 1'),(d['elf'].encode(),b'0'*64)]
    for line in expected:
        x=line.encode()+b'\n'
        if x not in serial:x=line.encode()+b'\r\n'
        changes.append((x,x.replace(b'Q14C ',b'Q14C 1 ',1)))
    for x,y in changes:
        s=serial.replace(x,y,1)
        need(s!=serial,'missing changed line')
        bad=dict(d,serial=sha256(s).hexdigest(),
                 payload=[t for t in s.decode(errors='replace').splitlines() if t.startswith('Q14C ')])
        try:parse(bad,s,expected)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    for k in range(6):
        # A consistent but wrong prediction cannot pass against the actual serial.
        changed=[tuple(-v if i==k else v for i,v in enumerate(r)) for r in rows]
        other=['Q14C '+' '.join(map(str,row)) for row in changed]+['Q14C fail 0']
        try:parse(d,serial,other)
        except RuntimeError:continue
        raise RuntimeError('missed sign change')
    # With r+n <= 7, the omitted channel has normalized coefficients
    # -j(3q)^n q^r. Pressure vanishes after the first time derivative pair.
    # Core coefficients c_n <= 2 n 9^(n-1). Odd-factor ratios are <= 1.
    scale=prod(range(1,18,2))
    bound=max(16*9**7*scale*12,2*scale*27**7,14**14,17**9)
    need(max(abs(x) for row in rows for x in row)<=bound<2**63,'integer width')
    active=sum(t>0 and x!=y for q,j,t,n,x,y in rows)
    need(active==168 and len(rows)==288,'parameter selection')
    result=dict(rows=len(rows),predictions=2*len(rows),terms_bound=bound,
                omitted_mass_detected_in_time_rows=active,
                rejected_records=len(changes),rejected_signs=6,
                prediction_sha256=sha256('\n'.join(expected).encode()).hexdigest())
    if args.save:args.save.write_bytes((json.dumps(result,indent=2)+'\n').encode())
    print('PASS Q14C',json.dumps(result))
if __name__=='__main__':main()
