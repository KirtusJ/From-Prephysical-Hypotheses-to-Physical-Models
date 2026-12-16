"""Q21.D ordered Gram quartic. Independent analytic null reduction.
All arithmetic uses integers, with final field denominator d understood.
"""
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json

here=Path(__file__).resolve().parent
app='Q21D_Causal'
tag='Q21D'
n=6
slots=list(combinations(range(n),2))
count=n+len(slots)


def need(ok,detail):
    if not ok:
        raise RuntimeError(detail)


def det(x,y,z):
    a,b,c=x
    d,e,f=y
    g,h,i=z
    return a*(e*i-h*f)+b*(f*g-d*i)+c*(d*h-e*g)


def omega(x,h,w):
    return sum(det(*[(p[n+k],p[i],p[j]) for p in (x,h,w)])
               for k,(i,j) in enumerate(slots))


def vectors():
    u=[[int(i//2==j) for i in range(n)] for j in range(3)]
    v=[]
    for k in range(3):
        b,c=u[(k+1)%3],u[(k+2)%3]
        v.append([2*t for t in u[k]]+[b[i]*c[j]-c[i]*b[j] for i,j in slots])
    need(omega(*v)==48,'normalization')
    need(all(sum(p*q for p,q in zip(x,y))==12*(i==j)
             for i,x in enumerate(v) for j,y in enumerate(v)), 'orthogonality')
    return v


def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))


def expected(kind,r,mu):
    if kind==2:
        d=32
        def column(j):
            return [((a+1)*(a+3+r)+j*(13+r)+j**2*(5+a)+r*r+2)%11-5
                    for a in range(count)]
        u,b,c,x,y,f,h,w,z=map(column,range(9))
        if r%6==0:x=y=h=[0]*count
        x=[-a for a in x]
        y=[-a for a in y]
    else:
        d=r**3
        e1,e2,e3=vectors()
        x=[r*r*a-16*kind*b for a,b in zip(e1,e2)]
        b=[-kind*r*r*t for t in e2]
        h=[4*r*r*t for t in e2]
        w=[d*t for t in e3]
        c=u=y=f=z=[0]*count
    # Forms in u,v,X,Y coordinates. x,y are the two projections
    # against du ^ dX and du ^ dY. The longitudinal part is h.
    # Keep both parts of the complex contraction as integers.
    def entry(i,j):
        return (x[i]*w[j]+y[i]*z[j]-u[i]*h[j],
                x[i]*z[j]-y[i]*w[j]-f[i]*h[j])
    sq=0
    for i in range(count):
        for j in range(count):
            a1,a2=entry(i,j)
            b1,b2=entry(j,i)
            sq+=(a1+b1)**2+(a2+b2)**2
    gh=-dot(u,h)**2+dot(f,h)**2+2*dot(x,h)*dot(b,h)+2*dot(y,h)*dot(c,h)
    result=3*d*d*dot(h,h)-6*d*(omega(x,h,w)+omega(y,h,z))+2*mu*(sq-2*gh)
    if kind<2:
        need(result==576*((mu-1)*r**10-256*kind*mu*r**6),'endpoint')
    if kind==2 and r%6==0:
        need(result==0,'aligned case')
    return [kind,r,mu,d,result]


def samples():
    for kind in range(3):
        for r in (range(24) if kind==2 else range(3,11)):
            for mu in range(3):
                yield expected(kind,r,mu)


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
        for j in range(1,6):
            fields=line.split()
            fields[j]=str(int(fields[j])+1)
            try:
                compare(' '.join(fields),coord)
            except RuntimeError:
                changed+=1
            else:
                raise RuntimeError(('accepted',coord,j))
    need(len(cs)==120 and changed==600,'coverage')
    print('PASS Q21.D 120 null Hessians, 600 mutations rejected')


if __name__=='__main__':
    main()
