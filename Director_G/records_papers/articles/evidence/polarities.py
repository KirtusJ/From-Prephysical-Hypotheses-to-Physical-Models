"""Separate-polarity certificate, direct propagation of the two input columns.
Run with python -IBO evidence/polarities.py. No imports from the pooled replay.
"""
from pathlib import Path
from itertools import product, combinations, permutations
from collections import Counter
import csv
import numpy as np
from flint import arb,acb,acb_mat,ctx
ctx.prec=192
def check(ok,msg):
    if not ok: raise ArithmeticError(msg)
H=acb_mat([[0,0,0,0],[0,3,1,0],[0,1,1,0],[0,0,0,2]])
Q=acb_mat([[0,1,0,0],[1,0,0,0],[0,0,0,1],[0,0,1,0]])
with Path(__file__).with_name('cross_schedule.csv').open() as f:
    raw=list(csv.reader(f))[1:]
v=[tuple(map(int,r[2:6])) for r in raw]
centers=[list(map(int,r[6:])) for r in raw]
check(all(sum(row[1::2])-sum(row[::2])==4000 for row in centers),'ideal timing')
pbound=(6*(24+4*arb(32).sqrt())).sqrt()
tbound=(96-arb(64)/3/(3+arb(3).sqrt())**2)/(2*arb(3).sqrt())
check((6*pbound+tbound)/192<arb('0.66560'),'refined qubit ceiling')
cols=v[8:]
check(len(v)==36 and len(set(v))==36 and all(sum(map(abs,x)) in [2,3] for x in cols),'inputs')
pairs=list(combinations(range(8),2))
edges=[(i,j) for i,j in pairs if i//2!=j//2]
cycle=Counter()
bottom=Counter()
for perm in permutations(range(4)):
    for flips in product([0,1],repeat=4):
        # image per input, 2*i for positive and 2*i+1 for negative
        g=[2*perm[i//2]+((i%2)^flips[i//2]) for i in range(8)]
        bottom[tuple(i for i in range(8) if g[i] in (5,7))]+=1
        for a in range(4):
            cycle[tuple(i for i in range(8) if (g[i]//2+g[i]%2)%4==a)]+=1
check(cycle==Counter({e:64 for e in edges}) and bottom==Counter({e:16 for e in edges}),'encoders')
for k,den,t in [(2,48,57),(3,96,45)]:
    top=arb(0); full=arb(0)
    for x,y,p,q in cols:
        if abs(x)+abs(y)+abs(p)+abs(q)!=k:continue
        # trace norm squared = Frobenius squared + 2 |det|
        top+=arb(p*p+q*q+2*(x*x+y*y)+2*abs(p*q-x*x-y*y)).sqrt()
        full+=abs(p+q)
    check(top*100>den*t,'top capacity')
    exact_top=(4+4*arb(2).sqrt()+8*arb(5).sqrt()) if k==2 else (32+8*arb(2).sqrt())
    check(abs(top-exact_top)<arb('1e-46'),'exact upper block sum')
    exact=(14+4*arb(2).sqrt()+8*arb(5).sqrt())/48 if k==2 else arb(1)/2+arb(2).sqrt()/12
    check(abs((top+full)/den-exact)<arb('1e-46'),'full capacity')
    print('k, top, full',k,(top/den).str(13),exact.str(13))
y=np.array([s for s in product((-1,0,1),repeat=8) if any(s)],dtype=np.int64)
h=sum(abs(y[:,i]+y[:,j]) for i,j in edges)
l1=abs(y).sum(axis=1)
D=6000000
check(len(y)==6560 and max(h)==48 and (25*D)**2<2**63,'bounds')
def propagators(scale,width):
    j=acb(0,-1)
    kick={a:(H*(j*width/1000)+Q*(j*a*arb.pi()*scale/2000)).exp() for a in [-1,1]}
    free={}
    def drift(n):
        check(n>=0,'overlap')
        if n not in free:free[n]=(H*(j*n/1000)).exp()
        return free[n]
    def build(ts,b):
        prev=0
        m=drift(0)
        for c,a in zip(ts,[1,1,-1,1,-1,1],strict=True):
            m=kick[a*b]*drift(c-width//2-prev)*m
            prev=c+width//2
        return drift(8000-prev)*m
    return {b:[build(ts,b) for ts in centers] for b in [-1,1]}
def pauli(u,s):
    # two unnormalized inputs. Divide their Gram form by two.
    m=u.transpose().conjugate()*(Q*u)*s/2
    z=m[0,1]
    return [(m[0,0]+m[1,1]).real/2,z.real,-z.imag,(m[0,0]-m[1,1]).real/2]
def roundbox(vec):
    def quant(a):
        w=a*D
        n=round(float(w.mid()))
        check(abs(w-n)<1 and abs(n)<=D+1,'integer cover')
        return n
    return [quant(q) for q in vec]
def radius(x):
    return sum(abs(t)**2 for t in x[1:]).sqrt()
def test(table,pol,s,cert=False):
    init=acb_mat([[1,0],[s,0],[0,1],[0,s]])
    score=[arb(0)]*4; worst=0; tests=0
    for c,w in enumerate(cols):
        k=sum(map(abs,w))
        d=np.array([sum(a*b for a,b in zip(w,r)) for r in v[:8]],dtype=np.int64)
        mat=[]
        for i in range(8):
            a=[arb(0)]*4
            for b1,b2 in pol:
                x=pauli(table[b2][8+c]*(table[b1][i]*init),s)
                a=[u+t/len(pol) for u,t in zip(a,x)]
            worst=max(worst,float(abs(a[0]-int(d[i])/arb(k).sqrt())+radius(a)))
            score=[u+t*int(d[i])*(6 if k==2 else 1)/384 for u,t in zip(score,a)]
            if cert:mat.append(roundbox(a))
        if cert:
            # |y_i|<=1, sum <= 8. Each Pauli sum <= 8*(D+1).
            # The lhs below has magnitude < 21*D. All squares fit signed int64.
            q=y@np.array(mat,dtype=np.int64)
            sq=(q[:,1:]**2).sum(axis=1)
            for den,t in ((6,0),(24,57 if k==2 else 45)):
                room=h*(D//den)+(y@d)*(D//100*t)-q[:,0]-l1*(3+D//250)
                check(np.all(room>0) and np.all(room**2>=sq),('support',pol,s,c,den))
                tests+=len(room)
    return score[0]-radius(score),score[0]+radius(score),worst,tests
def run():
    total=0
    for scale,width,low,high in [(1000,20,673228,673854),(995,20,671494,672816),(990,20,668032,670587),(980,20,656025,662612),(1010,20,671164,672657),(1000,22,672925,673682)]:
        tab=propagators(scale,width)
        common=[(1,1),(-1,-1)]
        options=list(product((-1,1),repeat=2))
        experiments=[common]+([options]+[[z] for z in options] if (scale,width)==(1000,20) else [])
        for pol in experiments:
            for s in (-1,1):
                a,b,w,n=test(tab,pol,s,len(pol)==1); total+=n
                if pol==common:
                    check(abs(a*1000000-low)<arb('.5') and abs(b*1000000-high)<arb('.5'),'sampled calibration')
                if n:check(a>arb('.67172') and a-arb('.004')>arb(2)/3,'lower bound')
                print(scale,width,pol,s,a.str(12),b.str(12),'diagnostic max deviation',round(w,7))
    check(total==2938880,'count')
    print('PASS',total,'exact comparisons for the two encoders at radius .004')
if __name__=='__main__':run()
