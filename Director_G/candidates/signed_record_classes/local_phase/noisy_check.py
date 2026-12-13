"""Real, sector-preserving instruments. NumPy, SciPy, optional PCP-OS log."""
from fractions import Fraction as F
from math import pi, sqrt
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import expm


def need(ok, why):
    if not ok:
        raise ValueError(why)


I=np.eye(2)
J=np.array([[0.,-1.],[1.,0.]])
X=np.array([[0.,1.],[1.,0.]])
Q=-np.kron(J,J)
z=np.eye(4)[0]
signs=(1,-1)


def frames(s):
    return np.array([[1,0,0,-s],[0,1,s,0]],float).T/sqrt(2)


def projector(s):
    return (np.eye(4)+s*Q)*.5


def reader(e,mode):
    ops={y:[np.zeros((4,4)) for _ in range(2)] for y in signs}
    for y in signs:
        for s in signs:
            a,b=(sqrt(1-e),sqrt(e)) if y==s else (sqrt(e),sqrt(1-e))
            E=frames(s)
            if mode==3:
                t=min(a,b/2)
                ops[y][0]+=E@np.diag([-t,a])@E.T
                ops[y][1]+=sqrt(max(0,a*a-t*t))*np.outer(E[:,1],E[:,0])
            elif mode==1:
                ops[y][int(y!=s)]+=a*projector(s)
            else:
                ops[y][0]+=(-a if mode==0 and y!=s else a)*projector(s)
    return ops


def local(ops,fixed=None):
    total=np.zeros((4,4))
    err=score=0.
    for y in signs:
        effect=sum(K.T@K for K in ops[y])
        total+=effect
        if fixed is not None:
            target=(1-fixed)*projector(y)+fixed*projector(-y)
            need(np.linalg.norm(effect-target)<1e-12,'scalar effects')
        err+=np.trace(effect@projector(-y))/4
        for K in ops[y]:
            need(np.linalg.norm(K@Q-Q@K)<1e-12,'sector')
            for s in signs:
                for a in signs:
                    V=np.kron(I-1j*a*X,I-1j*a*s*X)/2
                    score+=np.vdot(V@K@z,K@V@z).real/4
    need(np.linalg.norm(total-np.eye(4))<1e-12,'complete')
    e=min(1.,max(0.,err))
    need(score<=.5+sqrt(e*(1-e))+1e-12,'upper')
    if fixed is not None:
        def term(x):
            t=min(sqrt(x),sqrt(1-x)/2)
            return t*t-t*sqrt(1-x)
        need(score>=(term(fixed)+term(1-fixed))/2-1e-12,'lower')
    return score


def trials():
    rng=np.random.default_rng(714)
    for _ in range(120):
        e=rng.random()
        for fixed in (None,e):
            ops={y:[np.zeros((4,4)) for _ in range(3)] for y in signs}
            for s in signs:
                E=frames(s)
                if fixed is None:
                    blocks=np.linalg.qr(rng.normal(size=(12,2)))[0].reshape(2,3,2,2)
                else:
                    blocks=[sqrt(e if y!=s else 1-e)*
                            np.linalg.qr(rng.normal(size=(6,2)))[0].reshape(3,2,2) for y in signs]
                for y,t in zip(signs,blocks):
                    for i,K in enumerate(t):
                        ops[y][i]+=E@K@E.T
            local(ops,fixed)
    wrong=reader(.02,2)
    wrong[1][0]=np.diag([1,1,-1,-1])@wrong[1][0]
    try:
        local(wrong,.02)
    except ValueError as exc:
        need(str(exc)=='sector','wrong failure')
    else:
        raise ValueError('flip accepted')


def generator():
    # Source, first site, second site. A then B within each pair.
    def at(op,i):
        return np.kron(np.eye(1<<i),np.kron(op,np.eye(1<<(5-i))))
    G=np.zeros((256,256))
    for j,g in enumerate((sqrt(3),2.,sqrt(3)),start=1):
        V=np.eye(64)
        if j<=2:
            for i in (2*j-2,2*j-1):
                V=(V-at(J,i)@at(X,i+2)@V)/sqrt(2)
        L=np.zeros((4,4))
        L[j,j-1]=g
        block=np.kron(L,V)
        G+=block-block.T
    return G


def target(e,dot,mode):
    # Exact arithmetic. dot = sqrt(e*(1-e)).
    need(dot>=0 and dot*dot==e*(1-e),'overlap')
    def term(x):
        return x-dot if 4*x<=1-x else -(1-x)/4
    return [F(1,2)-dot,F(1,2),F(1,2)+dot,(term(e)+term(1-e))/2][mode]


def full():
    G=generator()
    need(np.linalg.norm(expm(pi*G)+np.eye(256))<1e-11,'full cycle')
    starts=np.zeros((256,4))
    starts[:64]=np.kron(np.column_stack([frames(s) for s in signs]),
                         np.kron(z,z).reshape(-1,1))
    table={}
    for tick,D in [(8,F(5,32)),(12,F(1,2)),(16,F(27,32))]:
        mid=expm((tick*pi/48)*G)@starts
        rest=expm(((48-tick)*pi/48)*G)
        for num,dot in zip([0,1,5,25],[F(0),F(7,50),F(3,10),F(1,2)]):
            e=F(num,50)
            for mode in range(4):
                ops=reader(float(e),mode)
                C=target(e,dot,mode)
                need(abs(local(ops,float(e))-float(C))<1e-12,'local overlap')
                values=np.zeros((5,4))
                for y in signs:
                    for K in ops[y]:
                        branch=np.kron(np.eye(64),K)@mid
                        back=rest@branch
                        values[0]+=(back**2).sum(axis=0)
                        values[1]+=np.array([y==s for s in [1,1,-1,-1]])*(branch**2).sum(axis=0)
                        sharp=np.kron(np.eye(64),projector(y))@branch
                        values[2]+=(sharp**2).sum(axis=0)
                        for K2 in ops[y]:
                            repeated=np.kron(np.eye(64),K2)@branch
                            values[3]+=(repeated**2).sum(axis=0)
                        values[4]+=(back[:64]**2).sum(axis=0)
                want=(F(1),(1-D)/2+D*(1-e),1-e,1-2*e*(1-e),1-2*D*(1-D)*(1-C))
                need(np.max(abs(values-np.array(want,float)[:,None]))<2e-12,'full echo')
                for seed in range(4):
                    table[seed,tick,num,mode]=want
    return table


def compare(table,lines):
    rows=[[int(x) for x in v.split()[1:]] for v in lines if v.startswith('NOISY ')]
    need(len(rows)==len(table)==192,'row count')
    maximum=F(0)
    for row,key in zip(rows,sorted(table)):
        need(tuple(row[:4])==key and len(row)==9,'key or field count')
        maximum=max(maximum,max(abs(x-y*1000000) for x,y in zip(row[4:],table[key])))
    need(maximum < 3,'3 ppm threshold')
    return maximum


if __name__=='__main__':
    need(len(sys.argv)<=2,'optional serial.log only')
    trials()
    table=full()
    fixture=['NOISY '+' '.join(map(str,(*key,*(round(1000000*x) for x in table[key]))))
             for key in sorted(table)]
    compare(table,fixture)
    for bad in [fixture[1:],fixture[::-1],fixture+fixture[:1],
                [fixture[0].rsplit(' ',1)[0]+' 0']+fixture[1:]]:
        try:
            compare(table,bad)
        except ValueError:
            continue
        raise ValueError('bad fixture accepted')
    if len(sys.argv)==2:
        print('maximum absolute ppm',float(compare(table,Path(sys.argv[1]).read_text(
              errors='replace').splitlines())))
    print('PASS full 256D echo, 192 rows, 240 random instruments and adverse checks')
