"""Reconstruct the two Q45 tables from the independent host interval record."""
from pathlib import Path
from hashlib import sha256
import argparse, re, json

here=Path(__file__).resolve().parent
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def digest(f):return sha256(f.read_bytes()).hexdigest()

def parse(d,serial,ref):
    need(d['application']=='Q16A_Cylinder' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q16A_Cylinder.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q16A ')]
    need(d['payload']==rows,'serial payload')
    need(rows==ref,'exact host comparison')



def compare():
    r=json.loads((here.parent/'checks'/'cyl_spectrum.json').read_bytes())
    axis=[1,2,4,8,16,32,64]
    need([v[0] for v in r['laplace_5']]==axis and [v[0] for v in r['rows']]==axis,'sizes')
    rows=[]
    for m in (256,512):
        for p,w in zip(r['rows'],r['laplace_5'],strict=True):
            need(len(w)==35 and len(p)==9,'dimensions')
            rows.extend((1,m,p[0],j,w[j]) for j in range(1,35))
            rows.append((2,m,p[0],p[-2],p[-1]))
    return rows


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    d=json.loads((args.folder/'Q16A_Cylinder.json').read_bytes())
    serial=(args.folder/'Q16A_Cylinder.serial').read_bytes()
    rows=compare()
    expected=['Q16A '+' '.join(map(str,row)) for row in rows]+['Q16A fail 0']
    parse(d,serial,expected)
    changes=[(b'DONE: exit 0',b'DONE: exit 1'),(d['elf'].encode(),b'0'*64)]
    for line in expected:
        x=line.encode()+b'\n'
        if x not in serial:x=line.encode()+b'\r\n'
        changes.append((x,x.replace(b'Q16A ',b'Q16A 1 ',1)))
    for x,y in changes:
        s=serial.replace(x,y,1)
        need(s!=serial,'missing changed line')
        bad=dict(d,serial=sha256(s).hexdigest(),
                 payload=[t for t in s.decode(errors='replace').splitlines() if t.startswith('Q16A ')])
        try:parse(bad,s,expected)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    for k in range(5):
        # A consistent but wrong prediction cannot pass against the actual serial.
        changed=[tuple(1-v if i==k else v for i,v in enumerate(r)) for r in rows]
        other=['Q16A '+' '.join(map(str,row)) for row in changed]+['Q16A fail 0']
        try:parse(d,serial,other)
        except RuntimeError:continue
        raise RuntimeError('missed reflected column')
    transforms=sum(t[0]==1 for t in rows)
    filters=sum(t[0]==2 for t in rows)
    need(transforms==476 and filters==14,'grid count')
    result=dict(rows=len(rows),transforms=transforms,filters=filters,
                rejected_records=len(changes),rejected_columns=5,
                prediction_sha256=sha256(('\n'.join(expected)+'\n').encode()).hexdigest())
    if args.save:args.save.write_bytes((json.dumps(result,indent=2)+'\n').encode())
    print('PASS Q16A',json.dumps(result))


if __name__=='__main__':main()
