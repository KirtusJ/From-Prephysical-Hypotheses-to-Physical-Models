"""Check the recorded Q45 minima and rolling checksums against the Arb grid."""
from pathlib import Path
from hashlib import sha256
import argparse, re, json

here=Path(__file__).resolve().parent
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def digest(f):return sha256(f.read_bytes()).hexdigest()

def parse(d,serial,ref):
    need(d['application']=='Q16C_Timing' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q16C_Timing.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q16C ')]
    need(d['payload']==rows,'serial payload')
    need(rows==ref,'exact host comparison')



def compare():
    r=json.loads((here.parent/'checks'/'timing_values.json').read_bytes())
    rows=r['guest']
    need(r['grid']==4081 and [v[:2] for v in rows]==[[1,i] for i in range(1,256)],'grid')
    need(all(len(row)==8 and all(type(k)==int for k in row) for row in rows),'types')
    need([min(row[i] for row in rows) for i in range(2,7)]==r['grid_min'][:5],'minima')
    return rows


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    d=json.loads((args.folder/'Q16C_Timing.json').read_bytes())
    serial=(args.folder/'Q16C_Timing.serial').read_bytes()
    rows=compare()
    expected=['Q16C '+' '.join(map(str,row)) for row in rows]+['Q16C fail 0']
    parse(d,serial,expected)
    changes=[(b'DONE: exit 0',b'DONE: exit 1'),(d['elf'].encode(),b'0'*64)]
    for line in expected:
        x=line.encode()+b'\n'
        if x not in serial:x=line.encode()+b'\r\n'
        changes.append((x,x.replace(b'Q16C ',b'Q16C 1 ',1)))
    for x,y in changes:
        s=serial.replace(x,y,1)
        need(s!=serial,'missing changed line')
        bad=dict(d,serial=sha256(s).hexdigest(),
                 payload=[t for t in s.decode(errors='replace').splitlines() if t.startswith('Q16C ')])
        try:parse(bad,s,expected)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    columns=0
    for label,width in ((1,8),):
        for k in range(width):
            changed=[[1-v if i==k and r[0]==label else v
                      for i,v in enumerate(r)] for r in rows]
            other=['Q16C '+' '.join(map(str,row)) for row in changed]+['Q16C fail 0']
            try:
                parse(d,serial,other)
            except RuntimeError:
                columns+=1
                continue
            raise RuntimeError('missed reflected column')
    need(columns==8 and len(rows)==255,'grid count')
    result=dict(rows=len(rows),sample_points=4081,responses_per_point=5,
                rejected_records=len(changes),rejected_columns=columns,
                prediction_sha256=sha256(('\n'.join(expected)+'\n').encode()).hexdigest())
    if args.save:args.save.write_bytes((json.dumps(result,indent=2)+'\n').encode())
    print('PASS Q16C',json.dumps(result))


if __name__=='__main__':main()
