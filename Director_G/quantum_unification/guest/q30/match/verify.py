"""Compare integer guest output with exact rational matching equations."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

here=Path(__file__).resolve().parent
app='Q30D_Match'
tag='Q30D'


def need(ok,detail):
    if not ok:
        raise RuntimeError(detail)


def samples():
    points=list(product([12780,12810],[23100,23150],[116,120]))
    for k,(a,s,g) in enumerate(points+[(12793,23122,118)]):
        h=F(a,100)
        t=F(s,100000)
        m=50000000*g
        one,two,three=F(3,5)*(1-t)*h,t*h,F(1000,g)
        x,y=one-two,two-three
        for i in (0,1,25,38,39,50,100,150,200,220,225,235,250):
            u=F(i,100)
            p,q=x-F(109,15)*u,y-F(23,6)*u
            v=(5*p+2*q)/36
            z=(10*q-5*p)/12
            need(6*v-F(2,5)*z==p and 3*v+z==q,'inverse')
            L=218*y-115*x
            need(L>1170 and L<1266,'common')
            need((z<=2*v)==(82*u<=25*x-26*y),'feasibility')
            need(i<38 or z-v>F(299,1000),'one pair')
            need(i!=38 or (z+v)/3>F(329,100),'hierarchy')
            need(i!=235 or z>2*v,'cutoff')
            vals=[x,y,36*v,36*z,L,36*(z-v),36*(2*v-z),36*(z+v)]
            need(all((w*m).denominator==1 for w in vals),'scale')
            yield [k,a,s,g,i,m,*[int(w*m) for w in vals],int(z<=2*v),int(z<=v)]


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
    need(len(cs)==117 and changed==1872,'coverage')
    print('PASS Q30.D 117 matching points, 1872 mutations rejected')


if __name__=='__main__':
    main()
