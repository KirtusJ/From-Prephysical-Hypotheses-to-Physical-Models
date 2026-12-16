"""Q19.D. Exact host comparison with guest jet evaluations."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from itertools import product
import json

here = Path(__file__).resolve().parent
app = 'Q19D_Transport'
tag = app.split('_')[0]


def need(cond, reason):
    if not cond:
        raise RuntimeError(reason)



def samples():
    yield from product((65537,2147483647),range(1,21),(1,3,5))


def expected(prime,j,lam):
    r=F(j,4)
    a=(1+r*r)/2
    z=a**4-1
    # Closed proper-time derivatives and the Einstein equations.
    values=[-r/a**2,(a-1)/(r*a**2),(1-a)/a**4,(2*a-3)/a**4,
            1/a**4,1/a**4,-1/a**4,z/a**4,-4*r/a**6]
    # z/s=(a+1)(a^2+1)(r+1)/2 is nonzero even where z=0.
    w=(a+1)*(a*a+1)*(r+1)/2
    prod=a*a+lam-2/a**2
    bs=r*w/a**6
    ratio=(a*z+r*r*(6-2*a**4))/(r*a*w)
    values.extend((prod/bs,bs,ratio,prod))
    return tuple((x.numerator*pow(x.denominator,-1,prime))%prime for x in values)


def compare(line,coord,vals):
    need(line.split()==[tag,*map(str,coord),*map(str,vals)],coord)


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
        vals=expected(*coord)
        compare(line,coord,vals)
        for j in range(1,17):
            fields=line.split()
            fields[j]=str(int(fields[j])+1)
            try:
                compare(' '.join(fields),coord,vals)
            except RuntimeError:
                changed+=1
            else:
                raise RuntimeError(('accepted',coord,j))
    need(len(cs)==120 and changed==1920,'coverage')
    print('PASS Q19.D 120 modular rows, including six limits, 1920 mutations rejected')


if __name__=='__main__':
    main()
