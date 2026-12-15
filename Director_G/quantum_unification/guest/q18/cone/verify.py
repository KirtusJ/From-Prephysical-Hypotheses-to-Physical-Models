"""Q18.1, explicitly stipulated candidate with givens. Exact symbol comparisons."""
from pathlib import Path
from hashlib import sha256
from itertools import product
import json

here = Path(__file__).resolve().parent
app = 'Q18D_Cone'
tag = app.split('_')[0]


def need(cond, reason):
    if not cond:
        raise RuntimeError(reason)


def samples():
    for r in range(2,8):
        for s,u,v in product(range(1-r,r),range(3),range(3)):
            if u or v:
                yield r,s,u,v


def expected(r,s,u,v,t):
    d = r*r-s*s
    return r**3*d*d*t*(t-u*u-v*v)*(d*(t-v*v)-r*r*u*u)


def compare(line, coord):
    r,s,u,v = coord
    d = r*r-s*s
    values = [-r*d*v*v, 0, r**3*u*v,
              s*d*u*u, -r*d*(u*u+v*v), s*r*r*u*v,
              r*d*u*v, 0, -r**3*u*u]
    values.extend(expected(*coord,t) for t in (0,1,5,12))
    need(line.split() == [tag,*map(str,coord),*map(str,values)], coord)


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
    fast = 0
    rejected = 0
    for line, coord in zip(out[:-1],cs,strict=True):
        compare(line,coord)
        r,s,u,v = coord
        fast += int(s*u != 0)
        for j in range(1,18):
            fields = line.split()
            fields[j] = str(int(fields[j])+1)
            try:
                compare(' '.join(fields),coord)
            except RuntimeError:
                rejected += 1
            else:
                raise RuntimeError(('mutation accepted',coord,j))
    need(len(cs)==384 and fast==252 and rejected==6528,'coverage')
    print('PASS Q18.D',len(cs),'cubics,',fast,'split,',len(cs)-fast,'coincident,',rejected,'changes rejected')


if __name__=='__main__':
    main()
