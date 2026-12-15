"""Check a recorded curvature calculation and two time-axis integration grids."""
from pathlib import Path
from hashlib import sha256
import argparse, re, json

here=Path(__file__).resolve().parent
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def digest(f):return sha256(f.read_bytes()).hexdigest()

def parse(d,serial,ref):
    need(d['application']=='Q15E_Flux' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q15E_Flux.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q15E ')]
    need(d['payload']==rows,'serial payload')
    need(rows==ref,'exact host comparison')


def contraction(i,j,t,k,l):
    # Predictions use only scalar products and the stress, without the wedge.
    times=k[0]*l[0]
    q=2*(2*times-sum(x*y for x,y in zip(k,l)))
    trace=-q*q//2
    code=-q*sum((1+5*a+7*b+a*b)*(k[a]*l[b]+k[b]*l[a])
               for a in range(4) for b in range(4))//2
    spatial=q*times-q*q//4
    total=4*times**2-(2*times-q//2)**2
    need(0<=spatial<=total<=2*abs(times*q) and (q==0)==(i==j),'norm or diagonal')
    return 1,i,j,t,q,trace,code,spatial,total


def compare():
    rays=[(1,*(s*int(j==i) for i in range(3))) for s in (1,-1) for j in range(3)]
    rays.extend((3,*[(1 if j==0 else 2)*(-1 if m>>j&1 else 1)
                    for j in range(3)]) for m in range(8))
    rows=[contraction(i,j,t,k,tuple(t*z for z in v))
          for i,k in enumerate(rays) for j,v in enumerate(rays) for t in [-1,1]]
    ref=json.loads((here.parent/'checks'/'response.json').read_bytes())['rows']
    need([r[0] for r in ref]==[12,16,20,24,32,48,64,96,128,192,256,384,512],'grid')
    rows.extend((2,J,r[0],*r[-3:]) for J in [512,1024] for r in ref)
    return rows


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    d=json.loads((args.folder/'Q15E_Flux.json').read_bytes())
    serial=(args.folder/'Q15E_Flux.serial').read_bytes()
    rows=compare()
    expected=['Q15E '+' '.join(map(str,row)) for row in rows]+['Q15E fail 0']
    parse(d,serial,expected)
    changes=[(b'DONE: exit 0',b'DONE: exit 1'),(d['elf'].encode(),b'0'*64)]
    for line in expected:
        x=line.encode()+b'\n'
        if x not in serial:x=line.encode()+b'\r\n'
        changes.append((x,x.replace(b'Q15E ',b'Q15E 1 ',1)))
    for x,y in changes:
        s=serial.replace(x,y,1)
        need(s!=serial,'missing changed line')
        bad=dict(d,serial=sha256(s).hexdigest(),
                 payload=[t for t in s.decode(errors='replace').splitlines() if t.startswith('Q15E ')])
        try:parse(bad,s,expected)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    for k in range(9):
        # A consistent but wrong prediction cannot pass against the actual serial.
        changed=[tuple(1-v if i==k else v for i,v in enumerate(r)) for r in rows]
        other=['Q15E '+' '.join(map(str,row)) for row in changed]+['Q15E fail 0']
        try:parse(d,serial,other)
        except RuntimeError:continue
        raise RuntimeError('missed reflected column')
    pairs=[x for x in rows if x[0]==1]
    grids=[x for x in rows if x[0]==2]
    need(len(pairs)==392 and len(grids)==26,'test count')
    result=dict(rows=len(rows),tensor=len(pairs),quadrature=len(grids),
                parallel=sum(r[4]==0 for r in pairs),
                future_or_past=sum(r[4]>0 for r in pairs),spacelike=sum(r[4]<0 for r in pairs),
                rejected_records=len(changes),rejected_columns=9,
                prediction_sha256=sha256(('\n'.join(expected)+'\n').encode()).hexdigest())
    if args.save:args.save.write_bytes((json.dumps(result,indent=2)+'\n').encode())
    print('PASS Q15E',json.dumps(result))


if __name__=='__main__':main()
