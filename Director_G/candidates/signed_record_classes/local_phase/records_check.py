"""Three receivers, four steps, clock retained or discarded. NumPy only."""
from math import sqrt
from pathlib import Path
import sys
import numpy as np


def require(ok, why):
    if not ok:
        raise ValueError(why)


def histories(source):
    # Independent real amplitudes in tensor order A0, B0, A1, B1, ...
    v=np.zeros([2]*8)
    v[(source,source)+(0,)*6]=1.
    data=[v]
    for j in range(3):
        for b in (0,1):
            i=2*j+b
            # J on old plane and X on new, with sign on old output.
            sign=np.array([-1.,1.]).reshape([2 if a==i else 1 for a in range(8)])
            v=(v-sign*np.flip(v,axis=(i,i+2)))/sqrt(2)
        data.append(v)
    return np.stack(data+[v])


def dist(M,N):
    # Trace distance between MM^T and (MM^T + NN^T)/2.
    # Suppress the common null space when the branches have low rank.
    if M.shape[0]>2*M.shape[1]:
        R=np.linalg.qr(np.hstack([M,N]),mode='r')
        M,N=np.hsplit(R,2)
    return abs(np.linalg.eigvalsh(M@M.T-N@N.T)).sum()/4


def amplitudes(V,loss,c):
    # Columns enumerate discarded rail configurations.
    drop=[i+3 for i in range(6) if loss>>i&1]
    keep=[i for i in range(1,9) if i not in drop]
    t=V.transpose([0]+keep+drop).reshape(5,1<<len(keep),-1)
    return t*c[:,None,None]


def retaining(t):
    return t.reshape(-1,t.shape[-1])


def forgetting(t):
    return t.transpose(1,0,2).reshape(t.shape[1],-1)


def counts(loss):
    return [[sum(loss>>(2*i+b)&1 for i in range(min(j,3))) for j in range(5)]
            for b in (0,1)]


def theory(loss,c):
    a,b=counts(loss)
    plain=sum(x*x for x,i,j in zip(c,a,b) if min(i,j)==0)/2
    def cross(seq):
        return np.array([[c[i]*c[j]*2**(-.5*(abs(a[i]-a[j])+abs(b[i]-b[j])))
                          if min(seq[i],seq[j])==0 else 0.
                          for j in range(5)] for i in range(5)])
    A,B=cross(a),cross(b)
    coherent=sum(abs(np.linalg.eigvalsh(X)).sum() for X in (B+A,B-A))/4
    if a==b:
        p=sum(x*x for x,r in zip(c,a) if not r)
        h=sum(x*x*4.**(-r) for x,r in zip(c,a) if r)
        require(abs(coherent-sqrt(p*p+4*p*h)/2)<1e-12,'compressed clock')
    return plain,coherent


def all_patterns():
    V,W=histories(0),histories(1)
    # Engineered half-turn probabilities, endpoints, signed test superposition.
    trials=[np.sqrt([1,4,6,4,1])/4,np.eye(5)[0],np.eye(5)[4],
            np.array([2,-3,1,5,-4])/sqrt(55)]
    worst=0.
    for c in trials:
        for loss in range(64):
            M,N=[amplitudes(v,loss,c) for v in (V,W)]
            direct=[dist(f(M),f(N)) for f in (forgetting,retaining)]
            pred=theory(loss,c)
            worst=max(worst,float(np.max(np.abs(np.subtract(direct,pred)))))
            require(-1e-11<=direct[0]<=direct[1]+1e-11<=.5+2e-11,'bounds')
            # Both source planes traced. This removes every difference.
            def rest(T):
                return T.reshape(5,4,-1,T.shape[-1]).transpose(0,2,1,3).reshape(
                    5*T.shape[1]//4,4*T.shape[-1])
            U,Z=rest(M),rest(N)
            require(np.linalg.norm(U@U.T-Z@Z.T)<1e-11,'source gone')
    require(worst<1e-11,'distance')
    for loss,value in [(0,.5),(1,.5),(3,0.),(9,0.),(21,.5)]:
        require(abs(theory(loss,trials[2])[1]-value)<1e-12,'full threshold')
    # At fixed first lost station, the location of another loss can matter.
    first=theory(3,trials[0])
    both=theory(3+12,trials[0])
    require(first[0]==both[0] and first[1]>both[1]+.01,'first loss only')
    return worst


def raw():
    # Cross operator after inverse contacts, in units 1/128.
    for mask in range(8):
        lost=[(mask&((1<<min(j,3))-1)).bit_count() for j in range(5)]
        for i,r in enumerate(lost):
            for j,t in enumerate(lost):
                w=0 if min(r,t)>0 else 64>>max(r,t)
                yield [mask,i,j]+[w*a*b for a in (1,0,0,-1) for b in (1,0,0,1)]


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('CROSS ')]
    require(len(rows)==200 and rows==list(raw()),'guest')


if __name__=='__main__':
    require(len(sys.argv)<=2,'optional guest log only')
    print('worst trace distance error',all_patterns())
    fixture=['CROSS '+' '.join(map(str,row)) for row in raw()]
    verify(fixture)
    for bad in (fixture[:-1],fixture[::-1],fixture+fixture[:1],
                [fixture[0].replace('64','65')]+fixture[1:]):
        try:
            verify(bad)
        except ValueError:
            continue
        raise ValueError('bad fixture accepted')
    if len(sys.argv)==2:
        verify(Path(sys.argv[1]).read_text(errors='replace').splitlines())
        print('guest 200 ordered blocks and 3200 entries exact')
    print('PASS 256 clock and loss configurations, both access rules, source loss, four mutations')
