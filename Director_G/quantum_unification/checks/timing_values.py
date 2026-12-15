"""Outward-rounded finite-clock comparison and continuous-interval certificate."""
from argparse import ArgumentParser
from pathlib import Path
from flint import arb as A, ctx
import json

N=(0,623,638,654,705,918,994,1157,1172,1185,1200,1308)
F=15104
S=6000

def need(ok,text):
    if not ok: raise ArithmeticError(text)

def qfloor(x):
    z=x.floor().unique_fmpz()
    need(z is not None,'ambiguous integer')
    return int(z)

def rnd(x,h=10**6):
    return qfloor(x*h+A(1)/2)

def run():
    ctx.prec=216
    pi=A.pi()
    th=pi/16
    W=pi/4096
    band=W*N[-1]
    req=A(18)/100
    # Summands with odd index separation in the compressed square wave.
    pairs=[]
    v=pi/(S+1)
    for i in range(12):
        for j in range(i+1,12,2):
            k=N[j]-N[i]
            m=j-i
            ref=(A((S-k))*(k*v).cos()+((k+1)*v).sin()/v.sin())/(S+1)
            c=4/(pi*12*m)
            a=c*(m*th).cos()
            b=c*(m*th).sin()
            pairs.append((k,c,a,b,a*(F-k)/F,a*ref))
    need(len(pairs)==36,'count')
    def at(j):
        y=[A(0) for _ in range(6)]
        for k,c,a,b,d,e in pairs:
            sn,cs=(pi*((k*j)%131072)/65536).sin_cos()
            y[0]+=c*sn
            p=a*sn
            g=b*cs
            y[1]+=p+g
            y[2]+=p-g
            y[3]+=p
            y[4]+=d*sn
            y[5]+=e*sn
        return y
    start=at(16)
    ders=[sum(g*(W*k).cos()*(W*k) for k,c,a,b,d,e in pairs
            for g in [d if name=='flat' else e]) for name in ['flat','sine']]
    # For Fourier differences >0 a finite flat reference attenuates each
    # coherence by max(1-k/n,0). At the first time test every n below span.
    a1=[(k,a*(W*k).sin()) for k,c,a,b,d,e in pairs]
    partial=[sum((y*max(n-k,0)/n for k,y in a1),A(0)) for n in range(1,N[-1]+1)]
    need(all(y<req for y in partial),'short reference')
    cost=sum(k*y for k,y in a1)
    need(cost>0 and start[3]>req,'positive slope')
    crossing=cost/(start[3]-req)
    need(crossing>F-1 and crossing<F,'first feasible flat length')
    need(start[4]>req and start[3]-cost/(F-1)<req,'two neighboring sizes')
    # A second derivative is a double commutator. Subtracting the spectral
    # midpoint gives |b''|<=band^2 for each contraction.
    curvature=band**2
    error=curvature/(8*16**2)
    grid=[at(j) for j in range(16,4097)]
    need(all(p>curvature/16 for p in ders),'initial slope')
    inds=[min(range(len(grid)),key=lambda j:grid[j][k].mid()) for k in range(6)]
    mins=[grid[j][k] for k,j in enumerate(inds)]
    for k,j in enumerate(inds):
        need(all(i==j or m[k]>mins[k] for i,m in enumerate(grid)),'grid min')
    need(all(v[4]>req+error and v[5]>req+error for v in grid[1:]),'remaining cells')
    need(mins[0]>A(163)/1000+error and mins[0]<A(165)/1000,'pure')
    need(mins[3]>A(181)/1000+error and mins[3]<A(182)/1000,'mixed')
    need(mins[1]<0 and mins[2]<0,'tilt tests')
    need(error<A(1)/2000,'interpolation')
    # On the open first cell of each reference case the derivative is
    # positive. Include the first endpoint separately.
    need(start[5]>req,'sine reference')
    need((11*pi/256).sin()<A(135)/1000,'consecutive levels')
    overlap=abs((12*th).sin())/(12*th.sin())
    p=(1+overlap)/2
    entropy=-(p*p.log()+(1-p)*(1-p).log())
    guest=[]
    for i in range(1,256):
        values=[[rnd(x) for x in t[:5]] for t in grid[16*(i-1):16*i+(i==255)]]
        code=0
        for row in values:
            for x in row:
                code=(code*257+x+10**6)%1000000007
        guest.append([1,i,*map(min,zip(*values)),code])
    graph=[[16+i,*[rnd(v[k]) for k in (0,3,4)]] for i,v in enumerate(grid) if i%8==0]
    zoom=[[[16+i,*[rnd(v[k]) for k in (0,3,4)]] for i,v in enumerate(grid)
           if first*16<=16+i<=last*16] for first,last in [(139,143),(247,251)]]
    return dict(integers=N, grid=len(grid),zoom=zoom, width=rnd(band),
        min_j=[i+16 for i in inds], grid_min=list(map(rnd,mins)),
        interpolation_up=qfloor(error*10**9)+1,
        slope=list(map(rnd,ders)),theta_cost=rnd(A(12).log()-entropy),
        pure_cost=rnd(A(12).log()), flat_boundary_1e4=rnd(crossing,10**4),
        at_1_1e10=[rnd(y,10**10) for y in (start[3]-cost/(F-1),start[4],start[5])],
        flat_short_sup_up=1+max(qfloor(z*10**6) for z in partial),
        flat_length=F,sine_length=S,uniform_ceiling=rnd((11*pi/256).sin()),
        graph=graph,guest=guest)

if __name__=='__main__':
    ap=ArgumentParser()
    ap.add_argument('--save',type=Path)
    a=ap.parse_args()
    values=run()
    if a.save:a.save.write_bytes((json.dumps(values,indent=1)+'\n').encode())
    print('PASS',json.dumps({k:v for k,v in values.items() if k not in ('graph','guest','zoom')}))
