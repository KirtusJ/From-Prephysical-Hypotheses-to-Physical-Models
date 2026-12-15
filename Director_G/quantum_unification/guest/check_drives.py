"""Reconstruct the four Q45 tables using host interval arithmetic."""
from pathlib import Path
from hashlib import sha256
import argparse, re, json

here=Path(__file__).resolve().parent
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def digest(f):return sha256(f.read_bytes()).hexdigest()

def parse(d,serial,ref):
    need(d['application']=='Q16B_Drives' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q16B_Drives.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q16B ')]
    need(d['payload']==rows,'serial payload')
    need(rows==ref,'exact host comparison')



def compare():
    from flint import arb, ctx
    r=json.loads((here.parent/'checks'/'drive_values.json').read_bytes())
    a=r['clock']
    u=r['transfer']
    need([(c['cost32'],c['theta']) for c in a]==
         [(j,t) for j in (1,4,16,64) for t in (1,3,5,9)],'costs')
    need([(c['k'],c['z4']) for c in u]==
         [(k,i) for k in (-2,2) for i in (-8,-4,0,2,4,5,8,12)],'frequencies')
    rows=[c['guest'] for c in a+u]
    ctx.prec=192
    def rnd(x):
        v=(x*10**7+arb(1)/2).floor().unique_fmpz()
        need(v is not None,'roundoff')
        return int(v)
    for i in range(33):
        d=(arb.pi()*(16+i)/64).sin()
        rows.append([3,i,rnd(d),rnd((3*d-d**3)/2)])
    for i in range(33):
        t=arb.pi()*(16+i)*267/(64*256)
        h=arb(1)/16
        b=(1-h)*(1-2*h).sqrt()*t.sin()+2*h*(2*(1-h)).sqrt()*(t/2).sin()
        rows.append([4,i,rnd(b)])
    return rows


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    d=json.loads((args.folder/'Q16B_Drives.json').read_bytes())
    serial=(args.folder/'Q16B_Drives.serial').read_bytes()
    rows=compare()
    expected=['Q16B '+' '.join(map(str,row)) for row in rows]+['Q16B fail 0']
    parse(d,serial,expected)
    changes=[(b'DONE: exit 0',b'DONE: exit 1'),(d['elf'].encode(),b'0'*64)]
    for line in expected:
        x=line.encode()+b'\n'
        if x not in serial:x=line.encode()+b'\r\n'
        changes.append((x,x.replace(b'Q16B ',b'Q16B 1 ',1)))
    for x,y in changes:
        s=serial.replace(x,y,1)
        need(s!=serial,'missing changed line')
        bad=dict(d,serial=sha256(s).hexdigest(),
                 payload=[t for t in s.decode(errors='replace').splitlines() if t.startswith('Q16B ')])
        try:parse(bad,s,expected)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    columns=0
    for label,width in ((1,7),(2,5),(3,4),(4,3)):
        for k in range(width):
            changed=[[1-v if i==k and r[0]==label else v
                      for i,v in enumerate(r)] for r in rows]
            other=['Q16B '+' '.join(map(str,row)) for row in changed]+['Q16B fail 0']
            try:
                parse(d,serial,other)
            except RuntimeError:
                columns+=1
                continue
            raise RuntimeError('missed reflected column')
    need(columns==19 and len(rows)==98,'grid count')
    result=dict(rows=len(rows),laws=16,trajectories=16,votes=33,three_level=33,
                rejected_records=len(changes),rejected_columns=columns,
                prediction_sha256=sha256(('\n'.join(expected)+'\n').encode()).hexdigest())
    if args.save:args.save.write_bytes((json.dumps(result,indent=2)+'\n').encode())
    print('PASS Q16B',json.dumps(result))


if __name__=='__main__':main()
