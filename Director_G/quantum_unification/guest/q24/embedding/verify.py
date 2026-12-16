"""Check current levels by fractions and the vacuum Gram by closed coefficients."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

here=Path(__file__).resolve().parent
app='Q24D_Embedding'
tag='Q24D'


def need(ok,detail):
    if not ok:
        raise RuntimeError(detail)


from fractions import Fraction as F


def samples():
    good=[]
    for k,l in product(range(1,10), repeat=2):
        a=k+9
        b=l+8
        c=F(55*k,a)+F(45*l,b)
        rem=22-c
        diag=c-F(45*(k+l),k+l+8)
        h=[F(11,a),F(5,a)+F(9,2*b),F(45,8*b)]
        ok=rem>=0 and k>=2 and max(h)<=1
        if ok:
            good.append((k,l))
        yield [k,l,rem*a*b,(1-h[0])*a,(1-h[1])*2*a*b,(1-h[2])*8*b,diag*a*b*(k+l+8),int(ok)]
    need(good==[(2,1),(2,2),(3,1),(4,1)],good)
    # Gram polynomials in t = c/2, entries entered using symmetry.
    uu=[
        [(35,0,0),(10,0,0),(36,0,0),(48,0,0)],
        [(16,10,0),(28,0,0),(48,18,0)],
        [(72,32,0),(60,0,0)],
        [(192,72,6)]]
    for i,j in product(range(4),repeat=2):
        yield [i,j,0,*uu[min(i,j)][abs(i-j)]]
    c=F(1,13)
    norm=12*c*(2*c-1)*(128*c+6943)
    need(norm<0,'coset vacuum')
    yield [4,1,26**3,norm*(26**3)]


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
    need(len(cs)==98 and changed==748,'coverage')
    print('PASS Q24.D 81 level pairs and 17 Virasoro tests, 748 mutations rejected')


if __name__=='__main__':
    main()
