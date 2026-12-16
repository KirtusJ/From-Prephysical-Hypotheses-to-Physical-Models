"""Centralizer dimensions from multiplicities and projective branching."""
from math import factorial,prod
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

here=Path(__file__).resolve().parent
app='Q29D_Wilson'
tag='Q29D'


def need(ok,detail):
    if not ok:
        raise RuntimeError(detail)


def samples():
    shapes=set()
    for ns in product(range(0,11,2),repeat=4):
        if sum(ns)!=10 or len({(k//2)%2 for k in ns[1:]})!=1:
            continue
        shapes.add(tuple(sorted(ns)))
        yield [0,*ns,factorial(10)//prod(factorial(k) for k in ns),
               (sum(k*k for k in ns)-10)//2,5]
    need(len(shapes)==6,shapes)
    # Each nontrivial determinant picks a kernel generator. For the earliest
    # generator outside it the second dual element is fixed by the small table.
    table={1:(1,2,2),2:(2,1,1),3:(1,3,2)}
    for a,b,c,d in product(range(4),repeat=4):
        omega=a^b
        phi=c^d
        delta=omega^phi
        if not (omega and phi and delta):
            continue
        g,h,k=table[delta]
        labels=[0,delta,k,k^delta]
        ranks=[0 if e==phi else 2 if {omega,e^phi}=={2,3} else 3 for e in labels]
        need(set(labels[:2])=={0,delta} and set(labels[2:])=={omega,phi},labels)
        need(ranks[1]==3 and sum(x==0 for x in ranks)==1,ranks)
        yield [1,a,b,c,d,delta,g,h,*labels,3,3,2,2,*ranks,6,2,4,4,16*5,6*3+4*2]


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
    need(len(cs)==110 and changed==2608,'coverage')
    print('PASS Q29.D 14 vector multiplicities and 96 mixed descents, 2608 mutations rejected')


if __name__=='__main__':
    main()
