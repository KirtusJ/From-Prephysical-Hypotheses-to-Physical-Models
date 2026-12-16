"""Traceless residual polytopes, affine cut solutions, eighth units."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

here=Path(__file__).resolve().parent
app='Q28D_Lift'
tag='Q28D'


def need(ok,detail):
    if not ok:
        raise RuntimeError(detail)


def samples():
    mins=[1000]*5
    count=0
    for n,m,hi,lo in product(range(9),range(16),range(4,7),range(4,7)):
        if m.bit_count()!=2 or hi==lo:
            continue
        v=[2 if m&(1<<j) else -2 for j in range(4)]
        h=[2*((i==hi)-(i==lo)) for i in range(4,7)]
        w=[8+16*n+v[0],208-24*n+v[2]+v[3],8+v[3],256-8*n+h[2],224+8*n-h[1]]
        mins=list(map(min,mins,w))
        count+=1
        yield [n,m,hi,lo,*w,min(w)]
    need((mins,count)==([6,12,6,190,222],324),(mins,count))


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
    need(len(cs)==324 and changed==3240,'coverage')
    print('PASS Q28.D 324 perturbation tests, 3240 mutations rejected')


if __name__=='__main__':
    main()
