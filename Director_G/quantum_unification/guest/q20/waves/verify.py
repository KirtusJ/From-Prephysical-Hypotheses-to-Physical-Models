"""Q20.D. Independent polarization blocks compared to component jets.
Standard library. No integration in time and no assumption of a causal sign.
"""
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

here=Path(__file__).resolve().parent
app='Q20D_Waves'
tag='Q20D'
m=37


def need(ok,detail):
    if not ok:
        raise RuntimeError(detail)


def initial(seed):
    values=[0]*30
    for j,b in enumerate([(0,1,5,7),(6,8),(2,4),(3,9)]):
        if seed>=4 or seed==j:
            for n0 in b:
                for n in (n0,n0+10,n0+20):
                    values[n]=(11*seed+5*n+3*n*n+(seed+1)*n**3)%19-9
    return values


def prediction(q,y,v,seed):
    z=initial(seed)
    grad=[0]*30
    f=0
    def pair(k,l,r):
        nonlocal f
        a=sum(z[i]*c for i,c in l.items())
        b=sum(z[i]*c for i,c in r.items())
        f+=12*k*a*b
        for i,c in l.items():
            grad[i]+=12*k*b*c
        for i,c in r.items():
            grad[i]+=12*k*a*c
    def square(k,l):pair(k,l,l)
    # Longitudinal gauge field and tensor slots ty, xy.
    square(m,{11:1,20:-1,5:-y})
    square(m*(m+(q-1)*y*y),{5:1})
    square(m,{17:1,25:-1,0:-y})
    pair(2*m*v,{0:1},{7:1})
    pair(-2*m*v,{1:1},{5:1})
    square(-m*m,{7:1})
    # Tensor slots tz, xz.
    square(m,{18:1,26:-1})
    square(m*m,{6:1})
    square(-m*(m+q*y*y),{8:1})
    # Transverse gauge y, coupled to tensor tx.
    square(m,{12:1,4:y})
    square(m*(m+(q-1)*y*y),{4:1})
    square(-(m-y*y),{22:1})
    pair(2*m*v,{2:1},{4:1})
    # Transverse gauge z and tensor yz.
    square(m,{13:1})
    square(-m,{23:1,9:-y})
    square(m,{19:1})
    square(-m,{29:1,3:-y})
    square(-m*(m+(q-1)*y*y),{9:1})
    return [q,y,v,seed,f,*grad]


def samples():
    for q,y,seed in product(range(-1,3),range(-2,3),range(7)):
        v=y if seed==4 else (7*seed+y+5)%5-2
        yield prediction(q,y,v,seed)


def compare(line,fields):
    need(line.split()==[tag,*map(str,fields)],fields[:4])


def main():
    path = here / 'logs' / app
    row = json.loads(path.with_suffix('.json').read_bytes())
    serial = path.with_suffix('.serial').read_bytes()
    need(row['serial'] == sha256(serial).hexdigest(), 'serial digest')
    need(row['source'] == sha256((here/(app+'.c')).read_bytes()).hexdigest(), 'source')
    need(row['application'] == app and row['qemu_reaped'] is True, 'receipt')
    body = serial.decode('utf-8',errors='replace')
    need('Research ended DONE: exit 0 ' in body and 'ended FAULT' not in body, 'exit')
    need('SHA-256 '+row['elf']+')' in body and row['kernel']+' (measured; equal' in body, 'measurements')
    out = [s for s in body.splitlines() if s.startswith(tag+' ')]
    cs = list(samples())
    need(out == row['payload'] and out[-1] == tag+' fail 0', 'rows')
    changed=0
    for line,coord in zip(out[:-1],cs,strict=True):
        compare(line,coord)
        for j in range(1,36):
            fields=line.split()
            fields[j]=str(int(fields[j])+1)
            try:
                compare(' '.join(fields),coord)
            except RuntimeError:
                changed+=1
            else:
                raise RuntimeError(('accepted',coord,j))
    need(len(cs)==140 and changed==4900,'coverage')
    print('PASS Q20.D 140 quadratic jets, 4900 mutations rejected')


if __name__=='__main__':
    main()
