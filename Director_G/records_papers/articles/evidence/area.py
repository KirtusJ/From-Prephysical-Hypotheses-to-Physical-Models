"""Uniform interpolation checks for a common area factor. The proof is in Sections 10 and 11."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import cross_check as c
from flint import arb,acb_mat,ctx
ctx.prec=192
import numpy as np
from itertools import product,combinations
V=c.settings()
Y=np.array([u for u in product((-1,0,1),repeat=8) if any(u)],dtype=np.int64)
L=np.abs(Y).sum(axis=1)
h=sum(abs(Y[:,i]+Y[:,j]) for i,j in combinations(range(8),2) if i//2!=j//2)
D=6000000
def cert(mat,v):
    direction=np.array([int((-1)**i*v[i//2]) for i in range(8)])
    q=Y @ np.array(mat,dtype=np.int64)
    sq=(q[:,1:]**2).sum(axis=1)
    count=0
    for den,t in [(6,0),(24,57 if sum(map(abs,v))==2 else 45)]:
        allowance=(D//den)*h+t*(D//100)*(Y@direction)-q[:,0]-(3+D//20000)*L
        count+=int(np.count_nonzero((allowance<=0)|(allowance**2<sq)))
    return count
def enc(x):
    v=int(round(float((D*x).mid())))
    c.need(abs(D*x-v)<1 and abs(v)<=D+1,'cover')
    return v
C=c.schedule(V)
def spectrum(factor,pol):
    table={b:[c.word(c.H,c.Q*factor,t,20,[b*j for j in c.polarity]) for t in C] for b in (-1,1)}
    score=c.Q*0
    pair=c.Q*0
    triple=c.Q*0
    cells=[]
    mats={(s,j):[] for s in (-1,1) for j in range(28)}
    for i in range(8):
        for j,v in enumerate(V):
            k=sum(map(abs,v))
            r=(-1)**i*v[i//2]
            o=c.Q*0
            for b1,b2 in pol:
                u=table[b2][j+8]*table[b1][i]
                o+=u.transpose().conjugate()*c.Q*u
            o=o/len(pol)
            score+=o*((6 if k==2 else 1)*r)
            if k==2:pair+=o*r
            else:triple+=o*r
            for s in (-1,1):
                m,rad,pa=c.compression(o,s)
                x,y,re,im=pa
                mats[s,j].append([enc(t) for t in (m,(x-y)/2,re,im)])
                cells.append((abs(m-r/arb(k).sqrt())+rad,(i+1,j+1,s)))
    if len(pol)==2:
        fail=sum(cert(b,V[j]) for (s,j),b in mats.items())
        c.need(fail==0,'support failure at node')
    lows=[]
    for s in (-1,1):
        m,rad,_=c.compression(score/384,s)
        lows.append(m-rad)
    if len(pol)==2:
        summary=[]
        for M in (score/384,(pair*16+triple*3)/1056,pair/48,(pair*2+triple)/192):
            a=arb(1)
            for s in (-1,1):
                m,rad,_=c.compression(M,s)
                a=a.min(m-rad)
            summary.append(a.str(16,radius=False))
        print('NODE',int(round(float((factor-1)*1000000))),*summary)
    d,loc=max(cells,key=lambda z:float(z[0]))
    c.need(all(z<d+arb('1e-28') for z,_ in cells),'maximum')
    return min(lows,key=float),d,loc,lows
for b in (-1,1):
    lo,dev,loc,vals=spectrum(arb(1),[(b,b)])
    c.need(arb('.08120918')<dev<arb('.08120919') and loc[:2]==(5,6),'adverse cell')
    print('fixed',b,dev.str(11),loc)
knots=sorted(set(range(-10000,10001,500))|set(range(-1500,1501,100)))
data={}
c.need(len(knots)==65 and max(j-i for i,j in zip(knots,knots[1:]))==500,'nodes')
c.need(18*arb.pi()**2/2000**2<arb(1)/20000,'interpolation')
for i in knots:
    a,d,loc,lows=spectrum(1+arb(i)/1000000,[(-1,-1),(1,1)])
    data[i]=(lows,d)
    print(i,a.str(11),d.str(11),flush=True)
def bounds(k):
    use=[x for x in knots if abs(x)<=k]
    c.need(use[0]==-k and use[-1]==k,'endpoints')
    low=arb(1); high=arb(0)
    for i,j in zip(use,use[1:]):
        delta=18*arb.pi()**2*((arb(j-i))/1000000)**2
        for p in (i,j):
            for score in data[p][0]:
                low=low.min(score-delta)
            high=high.max(data[p][1]+delta)
    return low,high
for k in [100,200,300,400,500,600,700,800,900,1000,1200,1500,2000,2500,3000,4000,5000,6000,7000,8000,9000,10000]:
    l,u=bounds(k)
    print('interval',k,l.str(12),u.str(12))
for k,s in [(100,'.67320'),(3000,'.67235'),(7000,'.67027'),(10000,'.66798')]:
    l,u=bounds(k)
    c.need(l>arb(s),'score bound')
    if k==3000:c.need(u<arb('.01190'),'pooled repair')
    if k==10000:c.need(u<arb('.03268'),'late-sign repair')
print('PASS',len(knots)*2*28*2*6560,'node tests with radius 1/20000')
