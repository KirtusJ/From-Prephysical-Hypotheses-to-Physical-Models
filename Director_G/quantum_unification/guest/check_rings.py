"""Cross-check PCP-OS radial integration against the interval certificate."""
from pathlib import Path
from hashlib import sha256
import argparse, re, json

here=Path(__file__).resolve().parent
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def digest(f):return sha256(f.read_bytes()).hexdigest()

def parse(d,serial):
    need(d['application']=='Q16D_Rings' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q16D_Rings.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q16D ')]
    need(d['payload']==rows,'serial payload')
    need(len(rows)==263 and rows[-1]=='Q16D fail 0','count and exit')
    return [[int(v) for v in s.split()[1:]] for s in rows[:-1]]



def check(rows,cert):
    need(len(rows)==262 and [r[:2] for r in rows[:5]]==[[1,512<<i] for i in range(5)],
         'step counts')
    need([r[:2] for r in rows[5:]]==[[2,i] for i in range(257)],'phase indices')
    need([len(r) for r in rows]==[9]*5+[4]*257,'width')
    need(cert['signs']==[-1,1] and len(cert['phase_7'])==257,'interval record')
    target=cert['guest_9']
    expect=[target['wave'],7*target['wave'],0,0,target['first'],
            target['seventh'],target['energy']]
    errors=[[abs(x-y) for x,y in zip(r[2:],expect)] for r in rows[:5]]
    # Units in this block are 1e-9. The coarse residual of the higher
    # mode is larger than that of the lower. Test improvement on each mesh.
    for i,e in enumerate(errors):
        need(max(e[:2])<=100 and max(e[4:])<=400,'coarse coefficients')
        need(e[2]<=100 and e[3]<=300000,'coarse residual')
        if i:need(8*e[3]<errors[i-1][3],'refinement')
    need(max(errors[-1])<=10,'fine coefficients')
    worst=[0,0]
    for i,(_,j,x,y) in enumerate(rows[5:]):
        m,p,q=cert['phase_7'][i]
        need(j==i==m,'matching phase')
        worst=[max(worst[0],abs(x-100*p)),max(worst[1],abs(y-100*q))]
    need(max(worst)<=60,'wall profiles')
    return errors,worst

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    d=json.loads((args.folder/'Q16D_Rings.json').read_bytes())
    serial=(args.folder/'Q16D_Rings.serial').read_bytes()
    cert=json.loads((here.parent/'checks'/'rings_values.json').read_bytes())
    rows=parse(d,serial)
    errors,worst=check(rows,cert)
    # Preserve the serial grammar and update its local hash when perturbing data.
    rejected=0
    tests=[]
    for row in d['payload'][:-1]:
        a,b=row.rsplit(' ',1)
        tests.append((row,a+' '+str(int(b)+10**6)))
    tests.extend([('Q16D fail 0','Q16D fail 1'),('DONE: exit 0','DONE: exit 1'),
                  (d['elf'],'0'*64)])
    for a,b in tests:
        x=a.encode()
        if a.startswith('Q16D '):
            # Include the row terminator to preclude a numeric prefix match.
            suffix=b'\r\n' if x+b'\r\n' in serial else b'\n'
        else:suffix=b''
        new=serial.replace(x+suffix,b.encode()+suffix,1)
        need(new!=serial,'no mutation')
        changed=dict(d,serial=sha256(new).hexdigest(),
                     payload=[t for t in new.decode(errors='replace').splitlines()
                              if t.startswith('Q16D ')])
        try:check(parse(changed,new),cert)
        except RuntimeError:rejected+=1
        else:raise RuntimeError('undetected mutation')
    result=dict(rows=len(rows),rejected=rejected,scale='1e-9',
                ode_errors=errors,profile_discrepancy=worst)
    path=here.parent/'checks'/'rings_guest.json'
    if args.save:args.save.write_bytes((json.dumps(result,indent=2)+'\n').encode())
    else:need(result==json.loads(path.read_bytes()),'comparison record')
    print('PASS Q16.D guest',result)

if __name__=='__main__':main()
