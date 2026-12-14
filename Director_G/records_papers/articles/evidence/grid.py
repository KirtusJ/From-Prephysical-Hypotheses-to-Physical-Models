"""Independent finite test for the rounded hypotheses of PulseCertificate.
The scalar buffer is specific to this schedule, these encoders and this rounding.
"""
from pathlib import Path
from flint import arb, acb, acb_mat, ctx
from functools import lru_cache
from itertools import product,combinations
from math import isqrt
import csv,sys
import numpy as np
d=Path(__file__).resolve().parent
e=Path(sys.argv[1]) if len(sys.argv)>1 else d
ctx.prec=224
def need(ok,msg):
    if not ok:raise ArithmeticError(msg)
J=acb(0,-1); rt=arb(2).sqrt()
H=acb_mat([[0,0,0,0],[0,3,1,0],[0,1,1,0],[0,0,0,2]])
Q=acb_mat([[0,1,0,0],[1,0,0,0],[0,0,0,1],[0,0,1,0]])
@lru_cache(None)
def free(k):
    need(k>=0,'negative free time')
    t=arb(k)/1000
    phase=(2*J*t).exp()
    u=phase*(rt*t).cos()
    v=phase*J*(rt*t).sin()/rt
    return acb_mat([[1,0,0,0],[0,u+v,v,0],[0,v,u-v,0],[0,0,0,phase]])
for k in [0,100,887,7580]:
    need(all(x.contains(0) for x in (free(k)-(H*(J*k/1000)).exp()).entries()),'free')
def schedule(records):
    need(records[0]==['part','id','v1','v2','v3','v4',*[f'center{j}' for j in range(1,7)]],'header')
    rows=records[1:]
    need(len(rows)==36 and all(len(r)==12 for r in rows),'shape')
    expected=[[sgn*int(i==j) for j in range(4)] for i in range(4) for sgn in (1,-1)]
    for k in (2,3):
        for axes in combinations(range(4),k):
            for rest in product([1,-1],repeat=k-1):
                v=[0]*4
                for i,t in zip(axes,(1,*rest),strict=True):v[i]=t
                expected.append(v)
    for j,row in enumerate(rows):
        need(row[:2]==(['P',str(j+1)] if j<8 else ['S',str(j-7)]),'word labels')
        need(list(map(int,row[2:6]))==expected[j],'canonical row and column order')
        times=list(map(int,row[6:]))
        need(10<=times[0] and times[-1]<=7990 and all(b-a>=20 for a,b in zip(times,times[1:])),'pulse interval')
        need(sum(times[1::2])-sum(times[::2])==4000,'dwell')
    return [list(map(int,q[2:])) for q in rows]
with (e/'cross_schedule.csv').open() as src:
    raw_csv=list(csv.reader(src))
data=schedule(raw_csv)
for i,j in [(1,2),(2,3),(9,10),(10,24)]:
    trial=[r.copy() for r in raw_csv]
    trial[i][2:6],trial[j][2:6]=trial[j][2:6],trial[i][2:6]
    try:schedule(trial)
    except ArithmeticError as err:
        need(str(err)=='canonical row and column order','wrong swap rejection')
    else:raise RuntimeError('swapped directions accepted')
print('PASS canonical axes, suffixes, labels and four swap controls')
def words(ppm):
    kicks={b:(H*(J/50)+Q*(b*J*arb.pi()*(1000000+ppm)/2000000)).exp() for b in [-1,1]}
    for b in [-1,1]:
        pack=[]
        for row in data:
            # Accumulate a word from the final edge back to its beginning.
            end=8000;U=free(0)
            for center,s in zip(reversed(row[4:]),(1,-1,1,-1,1,1),strict=True):
                U=U*free(end-center-10)*kicks[b*s]
                end=center-10
            pack.append(U*free(end))
        yield b,pack
# Integer directions from base-three digits in column-major order.
idx=np.arange(3**8,dtype=np.int64)
Y=(((idx[:,None]//(3**np.arange(8)))%3)-1)
Y=Y[np.any(Y,axis=1)]
n=abs(Y).sum(1)
E=[(i,j) for i in range(8) for j in range(i+1,8) if i//2!=j//2]
h=np.abs(Y@np.array([[int(i in edge) for edge in E] for i in range(8)],dtype=np.int64)).sum(1)
D=6000000
need(len(Y)==6560 and len(E)==24 and max(h)==48 and (24*D)**2<2**63,'bounds')
def quant(x):
    k=int(round(float((D*x).mid())))
    need(abs(D*x-k)<1 and abs(k)<=D+1,'row enclosure')
    return k
def paulis(U):
    # Columns are normalized vectors after the two words. The off-diagonal
    # sign is in the conventional X,Y,Z order.
    z=U.transpose().conjugate()*(Q*U)
    return [(z[0,0].real+z[1,1].real)/2,z[0,1].real,-z[0,1].imag,(z[0,0].real-z[1,1].real)/2]
record={}
scores={}
def check(ppm,options):
    W=dict(words(ppm))
    total=0
    for pol in options:
        mode='fixed' if len(pol)==1 else 'pooled'
        for s in (-1,1):
            A=acb_mat([[1,0],[s,0],[0,1],[0,s]])*(1/rt)
            sums=[[arb(0) for _ in range(4)] for _ in range(2)]
            prepared={(g,i):W[g][i]*A for i in range(8) for g in [-1,1]}
            for j,row in enumerate(data[8:]):
                dots=np.array([sum(v*w for v,w in zip(row[:4],r[:4])) for r in data[:8]],dtype=np.int64)
                b=[]
                for i in range(8):
                    terms=[paulis(W[right][j+8]*prepared[left,i]) for left,right in pol]
                    entry=[s*sum(c)/len(pol) for c in zip(*terms)]
                    b.append([quant(x) for x in entry])
                    for k,x in enumerate(entry):sums[int(j>=12)][k]+=int(dots[i])*x
                B=Y@np.array(b,dtype=np.int64)
                squares=np.sum(B[:,1:]**2,axis=1)
                # Floating square roots propose candidates. Both inequalities are integer checks.
                ceil=np.ceil(np.sqrt(squares)).astype(np.int64)
                need(np.all((ceil*ceil>=squares)&((ceil==0)|((ceil-1)**2<squares))),'ceil')
                for den,t in [(6,0),(24,57 if sum(map(abs,row[:4]))==2 else 45)]:
                    raw=h*(D//den)+(Y@dots)*(D//100*t)-B[:,0]-3*n
                    # Charge the full claimed radius directly. The pooled payment
                    # includes the interpolation allowance and extra cell error.
                    payment=25311 if mode=='fixed' else 300+18000
                    L=raw-payment*n
                    need(np.all((L>0)&(L*L>=squares)),'support')
                    total+=len(Y)
                    budget=(raw-np.maximum(1,ceil))//n
                    key=(mode,den)
                    i=int(np.argmin(budget));best=int(budget[i])
                    if key not in record or best<record[key][0]:
                        c=int(raw[i])-(best+1)*int(n[i])
                        need(c<=0 or c*c<int(squares[i]),'next integer budget')
                        record[key]=(best,ppm,pol,s,j+1,tuple(map(int,Y[i])),int(raw[i]),int(squares[i]),int(n[i]))
            for tag,wp,wt in [('original',6,1),('reweighted',16,3),('pairs',1,0),('balanced',2,1)]:
                den=48*wp+96*wt
                mu,x,y,z=[(wp*i+wt*j)/den for i,j in zip(*sums,strict=True)]
                radius=(x*x+y*y+z*z).sqrt()
                scores.setdefault((mode,tag,ppm),[]).append((mu-radius,mu+radius))
    return total
m=check(0,[[b] for b in product((-1,1),repeat=2)])
need(m==2938880,'fixed tests')
print('Fixed comparisons',m,flush=True)
nchecks=0
for ppm in sorted(set(range(-10000,10001,500)).union(range(-1500,1501,100))):
    nchecks+=check(ppm,[[(-1,-1),(1,1)]])
need(nchecks==47756800,'pooled tests')
print('Pooled comparisons',nchecks)
for k,v in sorted(record.items()):
    print(k,v)
    best,_,_,_,_,_,raw,sq,mass=v
    need(best==(raw-max(1,isqrt(sq-1)+1 if sq else 0))//mass,'integer witness')
need(record['fixed',6][0]==238659 and record['pooled',6][0]==366091,'classical allowances')
for mode,entry in [('fixed',(25311,1487060,1650108891731,8)),('pooled',(164803,1533502,46255203002,8))]:
    w=record[mode,24]
    need((w[0],*w[-3:])==entry,'budget linked to the numeric Lean witnesses')
need(164803>=D//20000+30*(D//10000),'pooled continuity')
print('PASS integer budgets, 224-bit row enclosures, analytic free evolution')
def low(mode,tag,i):
    return minball([u for u,v in scores[mode,tag,i]])
def minball(xs):
    m=xs[0]
    for x in xs[1:]:m=m.min(x)
    return m
def interp(tag,k):
    pts=sorted(i for m,t,i in scores if m=='pooled' and t==tag and -k<=i<=k)
    need(pts[0]==-k and pts[-1]==k and all(0<j-i<=500 for i,j in zip(pts,pts[1:])),'grid')
    return minball([low('pooled',tag,x)-18*arb.pi()**2*(arb(j-i)/1000000)**2
                    for i,j in zip(pts,pts[1:]) for x in (i,j)])
for ppm in sorted({i for m,t,i in scores if m=='pooled'}):
    print('NODE',ppm,*(low('pooled',key,ppm).str(16,radius=False) for key in ['original','reweighted','pairs','balanced']))
for tag in ('original','reweighted','pairs','balanced'):
    print('SCORE',tag,'fixed',low('fixed',tag,0).str(15),'nominal',low('pooled',tag,0).str(15))
    for k in (100,3000,7000,10000):
        print('RANGE',tag,k,interp(tag,k).str(15))
    print('LEFT',tag,low('pooled',tag,-10000).str(15))
need(low('fixed','original',0)>arb('.67172'),'fixed')
need(low('pooled','original',0)<arb('.67323') and low('pooled','original',-10000)<arb('.66804'),'adverse means')
need(interp('original',10000)>arb('.66798'),'original lower')
need(interp('reweighted',10000)>arb('.66508059') and interp('reweighted',100)>arb('.6702657'),'new lower')

need(interp('pairs',10000)>arb('.69996') and interp('balanced',10000)>arb('.63600'),'separate scores')
need(arb('.69996')-arb('.003')>arb(16727)/24000 and arb('.63600')-arb('.003')>arb(5)/8,'separate margins')
need(arb('.66508')-arb('.0022')>arb(175)/264,'hybrid margin')
need(interp('original',10000)>arb(2)/3+arb('.0013'),'original margin')
need(len(scores)==66*4,'table count')
print('PASS fixed and interpolated lower bounds, adverse controls and added errors')
