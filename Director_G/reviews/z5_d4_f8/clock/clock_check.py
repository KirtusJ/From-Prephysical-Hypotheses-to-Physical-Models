"""Independent D8 clock and sharp-start agreement replay. Requires NumPy only.

The D8 inputs are Gaussian integers. Arithmetic uses complex128 solely for
integer additions and multiplications within its exact mantissa range.
Visibility uses the interference cross term, without any square roots.
The agreement blocks are integer matrices over Z[w]/(w^4+1), w=e^(iπ/4).
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product

import numpy as np


def step(p, d):
    h = np.array([[1,1],[1,-1]])
    return np.kron(h,np.eye(2))[:,list(p)] * np.array(d)


def sampled():
    rng = np.random.default_rng(20261211)
    perms = list(permutations(range(4)))
    roots = (1,1j,-1,-1j)
    return [step(perms[rng.integers(24)], [roots[rng.integers(4)] for _ in range(4)])
            for _ in range(40)]


def family():
    return [step(p,(1,*d)) for p in permutations(range(4))
            for d in product((1,1j,-1,-1j),repeat=3)]


def density(v):
    return v @ np.swapaxes(v.conj(),-2,-1)


def d8(matrices, check_clock, report=True):
    A = np.array(matrices,dtype=complex)
    assert len(set(m.tobytes() for m in A)) == len(A)
    assert np.all(A.conj().transpose(0,2,1) @ A == 2*np.eye(4))
    tags=np.array(list(product((0,1),repeat=4))[1:-1],bool)
    # Axes: walker step, tag map, walker vertex, record bit.
    at_write=(A@A)[:,:,0]
    at_write=at_write[:,None,:]
    marked=np.stack((at_write*~tags,at_write*tags),axis=-1)
    changed=(marked[:,:,:,0]!=0).any(axis=-1)&(marked[:,:,:,1]!=0).any(axis=-1)
    first=np.zeros(changed.shape,int)
    first_sqrt=np.zeros_like(first)
    spurious=0
    worst=np.zeros(changed.shape)
    clocks={L:marked.copy() for L in (4,11,12,13)} if check_clock else {}
    failures={L:np.zeros_like(changed) for L in clocks}
    first_boundary={}
    for lag in range(1,14):
        marked=A[:,None]@marked
        a,b=marked[:,:,0,0],marked[:,:,0,1]
        exact=2*(a*b.conj()).real
        assert np.max(abs(marked.real)) <= 2**15 and np.max(abs(marked.imag)) <= 2**15
        assert np.all(marked.real == np.rint(marked.real)) and np.all(marked.imag == np.rint(marked.imag))
        first[(first==0)&(exact!=0)]=lag
        worst=np.maximum(worst,abs(exact)/2**(2+lag))
        if lag==5:
            first_five=worst.copy()
        approximate=(abs(a+b)**2)!=((abs(a)**2)+(abs(b)**2))
        first_sqrt[(first_sqrt==0)&approximate]=lag
        spurious+=np.count_nonzero(approximate&(exact==0))
        for L in clocks:
            v=clocks[L]
            if lag>1 and (lag-1)%L==0:
                v=np.where(tags[None,:,:,None],v[:,:,:,::-1],v)
            clocks[L]=A[:,None]@v
            different=(density(clocks[L])!=density(marked)).any(axis=(-1,-2))
            failures[L]|=different
            if lag==L+1:
                first_boundary[L]=int(np.count_nonzero(different&changed))
    assert np.array_equal(first!=0,changed)
    counts=Counter(map(int,first[changed]))
    margin_five=Fraction(float(first_five[changed].min()))
    margin_thirteen=Fraction(float(worst[changed].min()))
    if report:
        print("steps",len(A),"changed/total",changed.sum(),changed.size,
              "first positive lag",sorted(counts.items()),"min largest 5/13-lag contrasts",
              margin_five,margin_thirteen)
        print("sqrt-square false positives (individual read cells)",spurious,
              "wrong first lag among changed",np.count_nonzero((first!=first_sqrt)&changed))
    for L in clocks:
        print("period",L,"first reinstrumented lag",L+1,"changed then",
              first_boundary.get(L,0),"ever changed in 13 lags",np.count_nonzero(failures[L]&changed))
    return counts,margin_five,margin_thirteen


def all_four_vertex():
    # Orthogonal columns cannot overlap on one row. Each support therefore
    # occurs twice, and its complement twice. Order both row/column pairs,
    # and fix the first block's leading entry to 1 by removing global phase.
    # A 2×2 block [[a,b],[c,-conj(a)*b*c]] is then determined by a,b,c.
    roots=(1,1j,-1,-1j)
    count=Counter()
    margin_five=margin_thirteen=1
    total=0
    for partner in (1,2,3):
        rows0=[0,partner]
        rows1=sorted(set(range(4))-set(rows0))
        for cols0 in combinations(range(4),2):
            cols1=sorted(set(range(4))-set(cols0))
            batch=[]
            for b,c,d,e,f in product(roots,repeat=5):
                A=np.zeros((4,4),complex)
                A[np.ix_(rows0,cols0)]=[[1,b],[c,-b*c]]
                A[np.ix_(rows1,cols1)]=[[d,e],[f,-d.conjugate()*e*f]]
                batch.append(A)
            subcounts,subfive,subthirteen=d8(batch,False,False)
            total+=len(batch)
            count.update(subcounts)
            margin_five=min(margin_five,subfive)
            margin_thirteen=min(margin_thirteen,subthirteen)
    print("full four-vertex class, one launch, modulo global phase:",total,"walkers,",
          sum(count.values()),"/",total*14,"changed, first-lag histogram",sorted(count.items()),
          "min largest 5/13-lag contrasts",margin_five,margin_thirteen)
    assert total==18432 and count=={1:61440,2:75264,3:38400,4:19968,5:1536}
    assert (margin_five,margin_thirteen)==(Fraction(1,8),Fraction(7,32))


def block_edges(tick, mode, state):
    a,b,r,p=state
    if tick==0:
        return [((x,b,r,p),4*a*x+x) for x in (0,1)]  # D_w H_a
    if tick==1:
        return [((a,x,r,p),4*b*x+x) for x in (0,1)]  # D_w H_b
    if tick==2:
        b^=a
        r^=b if mode!="none" else 0
        return [((a,b,r,x),4*p*x) for x in (0,1)]
    if tick==3:
        r^=b if mode=="erase" else 0
        return [((a,b,r,x),4*p*x-2*a*(1-b)) for x in (0,1)]
    if tick==4:
        return [((x,b,r,p),4*a*x) for x in (0,1)]
    return [((a,x,r,p),4*b*x-b) for x in (0,1)]  # H_b D_w^†


def add_root(vec, power, n):
    j=power%8
    vec[j%4]+=n if j<4 else -n


def agreement():
    states=list(product((0,1),repeat=4))
    for mode in ("none","record","erase"):
        blocks=[]
        for tick in range(6):
            edges=[[(states.index(y),j) for y,j in block_edges(tick,mode,x)] for x in states]
            assert all(len(col)==len(set(y for y,_ in col))==2 for col in edges)
            assert Counter(y for col in edges for y,_ in col)=={i:2 for i in range(16)}
            for i,ci in enumerate(edges):
                for j,cj in enumerate(edges):
                    gram=[0]*4
                    for y,u in ci:
                        for z,v in cj:
                            if y==z:
                                add_root(gram,v-u,1)
                    assert gram==[2*(i==j),0,0,0]
            blocks.append(edges)
        for s,t in product((0,1),repeat=2):
            v=np.zeros((16,4),dtype=int)
            v[states.index((s,t,0,0)),0]=1
            for edges in blocks:
                out=np.zeros_like(v)
                for i,col in enumerate(edges):
                    for y,j in col:
                        for power,coef in enumerate(v[i]):
                            add_root(out[y],power+j,coef)
                v=out
            if mode in ("none","erase"):
                expected=np.zeros_like(v)
                expected[states.index((s^t,t,0,0)),0]=8
                assert np.array_equal(v,expected)
            else:
                # The only nonzero output amplitudes are real ±4.
                assert np.all(v[:,1:]==0)
                weights=Counter()
                for (a,b,r,p),row in zip(states,v):
                    weights[a,b]+=int(row[0])**2
                assert weights[s^t,t]==weights[s^t,t^1]==32 and sum(weights.values())==64
        print("six-block clock",mode,"96-vertex homogeneous degree 2; all four sharp inputs passed")
    # The clock always advances and the three-valued start flag is conserved.
    # Distinct input (clock,flag) slices have disjoint output slices. Their
    # block Gram checks above therefore certify this single joint step.
    print("conserved mode flag: 288-vertex homogeneous degree-two eighth-root step")


if __name__=="__main__":
    d8(sampled(),True)
    # Fix the first column phase to 1. Each listed instance stands for four
    # global fourth-root phases giving identical normalized probabilities.
    d8(family(),False)
    all_four_vertex()
    agreement()
