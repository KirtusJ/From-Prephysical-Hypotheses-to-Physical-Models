"""Compare fixed-point impulse roots with null components of reflected vectors."""
from decimal import Decimal as D, localcontext
from pathlib import Path
from hashlib import sha256
import argparse, re, json

here=Path(__file__).resolve().parent
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def digest(f):return sha256(f.read_bytes()).hexdigest()

def parse(d,serial):
    need(d['application']=='Q16E_Motion' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q16E_Motion.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q16E ')]
    need(d['payload']==rows,'serial payload')
    need(len(rows)==226 and rows[-1]=='Q16E fail 0','count and exit')
    return [[int(v) for v in s.split()[1:]] for s in rows[:-1]]



def solve(a,b):
    """Work in the cap frame. Return the physical jump and its reflection."""
    with localcontext() as ctx:
        ctx.prec=64
        la,lb=D('0.2'),D('0.3')
        u=(1+a*a).sqrt()
        # Null coordinates, plus first.
        x,y=la*(u-a),la*(u+a)
        c=((1-x)*(1-y)).sqrt()
        t=(c*c+b*b).sqrt()
        v,w=lb*(1-x)/(t+b),lb*(1-y)/(t-b)
        assert_pair=lambda i,j,m: need(abs(i*j-m*m)<D('1e-58'),'proper mass')
        assert_pair(x,y,la)
        assert_pair(v,w,lb)
        p,q=x+v,y+w
        need(0<p<1 and 0<q<1 and p*q>(la+lb)**2,'transverse')
        d=((1-p)*(1-q)).sqrt()
        xx,yy=p*y/q,q*x/p
        vv,ww=p*w/q,q*v/p
        assert_pair(xx,yy,la)
        assert_pair(vv,ww,lb)
        need(abs(xx+vv-p)+abs(yy+ww-q)<D('1e-58'),'conservation')
        C=((1-xx)*(1-yy)).sqrt()
        wa=(yy-xx)/(2*la)
        wb=((1-xx)*ww-(1-yy)*vv)/(2*lb)
        z=(1-x)*C/((1-xx)*c)
        need(wa<wb and z>1,'wrong orientation')
        return (d,z,C,C,wa,wb)

def expected():
    return [(i,j,*[int((x*(1<<27)).to_integral_value()) for x in solve(D(i)/100,-D(j)/100)])
            for i in range(12,41,2) for j in range(9,38,2)]

def check(rows,cert):
    need(len(rows)==len(cert),'size')
    worst=[0]*6
    for z,v in zip(rows,cert):
        need(len(z)==8 and z[:2]==list(v[:2]),'case')
        worst=[max(x,abs(a-b)) for x,a,b in zip(worst,z[2:],v[2:])]
        need(max(worst)<=500,'mismatch')
    return worst

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    d=json.loads((args.folder/'Q16E_Motion.json').read_bytes())
    serial=(args.folder/'Q16E_Motion.serial').read_bytes()
    cert=expected()
    rows=parse(d,serial)
    worst=check(rows,cert)
    # Preserve the serial grammar and update its local hash when perturbing data.
    rejected=0
    tests=[]
    for row in d['payload'][:-1]:
        a,b=row.rsplit(' ',1)
        tests.append((row,a+' '+str(int(b)+10**6)))
    tests.extend([('Q16E fail 0','Q16E fail 1'),('DONE: exit 0','DONE: exit 1'),
                  (d['elf'],'0'*64)])
    for a,b in tests:
        x=a.encode()
        if a.startswith('Q16E '):
            # Include the row terminator to preclude a numeric prefix match.
            suffix=b'\r\n' if x+b'\r\n' in serial else b'\n'
        else:suffix=b''
        new=serial.replace(x+suffix,b.encode()+suffix,1)
        need(new!=serial,'no mutation')
        changed=dict(d,serial=sha256(new).hexdigest(),
                     payload=[t for t in new.decode(errors='replace').splitlines()
                              if t.startswith('Q16E ')])
        try:check(parse(changed,new),cert)
        except RuntimeError:rejected+=1
        else:raise RuntimeError('undetected mutation')
    result=dict(rows=len(rows),rejected=rejected,scale='2^-27',
                max_abs_units=worst)
    path=here.parent/'checks'/'motion_guest.json'
    if args.save:args.save.write_bytes((json.dumps(result,indent=2)+'\n').encode())
    else:need(result==json.loads(path.read_bytes()),'comparison record')
    print('PASS Q16.E guest',result)

if __name__=='__main__':main()
