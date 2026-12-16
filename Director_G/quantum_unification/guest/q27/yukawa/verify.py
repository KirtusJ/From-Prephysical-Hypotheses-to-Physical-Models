"""Character multiplicity and leading coefficients for the split quotient."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

here=Path(__file__).resolve().parent
app='Q27D_Yukawa'
tag='Q27D'


def need(ok,detail):
    if not ok:
        raise RuntimeError(detail)


def samples():
    count=[0,0,0]
    for a,b,c,d in product(range(4),repeat=4):
        twist=c^d
        det=a^b^twist
        # Character of quadratic numerator tensored with determinant.
        z,s=1-2*(twist&1),1-2*(twist>>1)
        h=(3-z-s-z*s)//4
        # With trivial determinant, the first half of the product determines
        # the other half. Pairing the dual orbit therefore doubles each term.
        u=v=0
        if not det:
            count[0]+=1
            if h:
                count[1]+=1
                if z==1:
                    v=2
                else:
                    u=2
                    v=2 if b>=2 else -2
            else:
                count[2]+=1
        yield [a,b,c,d,det,h,u,v,2 if u or v else 0]
    need(count==[64,48,16],count)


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
        for j in range(1,len(coord)+1):
            fields=line.split()
            fields[j]=str(int(fields[j])+1)
            try:
                compare(' '.join(fields),coord)
            except RuntimeError:
                changed+=1
            else:
                raise RuntimeError(('accepted',coord,j))
    need(len(cs)==256 and changed==2304,'coverage')
    print('PASS Q27.D 256 character quadruples, 2304 mutations rejected')


if __name__=='__main__':
    main()
