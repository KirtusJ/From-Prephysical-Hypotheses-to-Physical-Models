"""Finite discarded-memory bounds in the shear clock problem.
b=2. All certificates evaluated by real or complex ball arithmetic.
No optimizer is needed to check the chosen finite designs.
"""
from flint import arb,acb,acb_mat,ctx
from pathlib import Path
from argparse import ArgumentParser
import json

def need(b,r):
    if not b:raise RuntimeError(r)

# Trial translations times 10^5, probabilities times 10^8.
# These were chosen by an approximate fit. All claims below are
# one-sided. Optimality of the designs is not assumed.
probes=[
    ([-60105],[100000000]),
    ([-102877,90271],[58265085,41734915]),
    ([-126079,10800,220881],[38414267,46188257,15397476]),
    ([-141578,-32218,120543,334591],[26596880,44620302,22698307,6084511]),
    ([-162094,-80574,24058,153683,313702,528753],
     [13735432,36724705,29104653,14240236,5039506,1155468]),
    ([-175776,-108594,-26548,71859,186090,318968,479608,694297],
     [7543729,28293650,30064080,19187777,9534507,3870271,1239176,266810]),
    ([-193941,-141795,-81995,-12529,65901,152360,246957,350978,467094,600230,760377,974146],
     [2567604,15754715,25717008,22905703,15530740,9091372,4764745,2249897,947868,346304,103053,20991])]
# Spacing x 100, candidate strict eigenvalue floor x 10^7.
grids=[(145,6506501),(117,3925320),(103,2489906),(94,1659156),
       (83,843609),(75,453928),(65,161511)]

def obstruction(d,j,k):
    h=arb(j)/100
    r=arb(k)/10**7
    m=d+1
    # Remove a common linear phase by diagonal conjugation.
    T=[((acb(1,-h*i)/2).gamma()/((acb(1,-h*i/2)/2).gamma()))**2 for i in range(m)]
    T[0]-=r
    nmin=0
    for n in range(1,m+1):
        det=acb_mat(n,n,[T[j-i] if j>=i else T[i-j].conjugate()
                         for i in range(n) for j in range(n)]).det()
        need(det.imag.contains(0) and det.real>0,'Hermitian leading minor')
        nmin+=1
    w=[(j*h*arb.pi()/4).cosh()**2 for j in range(m)]
    C=sum(w)
    need(all(w[j]<w[j+1] for j in range(m-1)),'convex row bound')
    return r*r/(4*m*C),nmin

def kernel(z):
    # A lower sum is sufficient. Omit every argument above 34.
    if not z<34:return arb(0)
    a=z*z.bessel_k(0)
    need(a>0,'kernel precision')
    return a

def designs(res):
    h=arb(1)/res
    alpha=2*(arb(1).digamma()-2*arb(2).log()).exp()
    weights=[]
    for S,P in probes:
        need(len(S)==len(P) and sum(P)==10**8 and min(P)>0,'tag probability')
        weights.append([(arb(p)/10**8,(2*arb(s)/10**5).exp()/alpha)
                        for s,p in zip(S,P,strict=True)])
    total=[arb(0)]*len(probes)
    for j in range(-6*res,24*res):
        z=alpha*(-(2*j+1)*h/2).exp()
        v=kernel(z)
        if v==0:continue
        z2=z*z
        for l,r in enumerate(weights):
            q=sum(p*kernel(z2*c) for p,c in r)
            total[l]+=(2*v*q).sqrt()
    # For the affinity integrand ||F''||_1 <= 2*(1+b^2)+b/2 = 11.
    # The midpoint rule error on a subinterval is <= h^2/8
    # times its integrated absolute second derivative.
    return [s*(2*h/arb.pi())-11*h*h/8 for s in total]

def down(a,p):
    v=(a*10**p).floor().unique_fmpz()
    need(v is not None and v>0,'rounded floor')
    return int(v)

def run():
    ctx.dps=67
    rows=[]
    for (S,_),x,(j,k) in zip(probes,designs(256),grids,strict=True):
        d=len(S)
        y,n=obstruction(d,j,k)
        need(0<x and x**2<1-y,'upper and lower')
        rows.append([d,n,down(x*x,6),down(y,14)])
        print('tag',rows[-1],flush=True)
    need(rows[0][2]<=824897 and rows[-1][2]>999900,'endpoint controls')
    return dict(columns=['d','positive_leading_minors','achievable_fidelity_floor_1e_minus_6',
                         'unavoidable_mean_error_floor_1e_minus_14'],rows=rows)

def main():
    ap=ArgumentParser()
    ap.add_argument('--save',type=Path)
    a=ap.parse_args()
    out=run()
    if a.save:a.save.write_bytes((json.dumps(out,indent=2)+'\n').encode())
    print('PASS channel',sum(x[1] for x in out['rows']),'minors and',len(probes),'finite constructions')
if __name__=='__main__':main()
