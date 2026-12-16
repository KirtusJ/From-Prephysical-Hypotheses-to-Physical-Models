"""Independent diagonal tests for the family over a discrete valuation ring."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

here=Path(__file__).resolve().parent
app='Q26D_Coupling'
tag='Q26D'


def need(ok,detail):
    if not ok:
        raise RuntimeError(detail)


def samples():
    classes=set()
    for p,q in product(range(1,5),repeat=2):
        if q<p:
            continue
        for a,b in product(range(5),repeat=2):
            # In the diagonal basis the sources are t^a and t^b.
            pole=max(p-a,q-b,0)
            rank=int(a==0)+int(b==0)
            classes.add((rank,bool(pole)))
            yield [p,q,a,b,p+q,pole,int(a==0),int(b==0)]
    need(classes=={(0,False),(0,True),(1,True),(2,True)},classes)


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
    need(len(cs)==250 and changed==2000,'coverage')
    print('PASS Q26.D 250 kernel and source specializations, 2000 mutations rejected')


if __name__=='__main__':
    main()
