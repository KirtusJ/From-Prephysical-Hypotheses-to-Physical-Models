"""Integer 2x2 standard representation in a nonorthonormal root basis."""
import numpy as np
from itertools import product
def replay():
    I=np.eye(2,dtype=int)
    r=np.array([[0,-1],[1,-1]]);s=np.array([[0,1],[1,0]])
    r2=r@r
    assert np.array_equal(r2,s@r@s)
    matrices=np.array([I,r,r2,s,r@s,r2@s])
    triples=np.array(list(product(range(6), repeat=3)))
    par=np.count_nonzero(triples>=3,axis=1)%2
    letters=matrices[np.column_stack([triples,np.array([0,2,1,3,4,5])[triples]])].transpose(1,0,2,3)
    state=np.repeat(I[None,:,:],216,axis=0)
    counts=[0]*6;hashes=[2166136261]*6;fail=[0]*6
    def sums(state):
        t=np.trace(state,axis1=1,axis2=2)
        return [int(t[par==b].sum()) for b in [0,1]]
    def scan(state,n):
        a,b=sums(state)
        counts[n]+=1;fail[n]+=(a!=b)
        hashes[n]=((hashes[n]^(a+216))*16777619)&0xffffffff
        if n<5:
            for M in letters:scan(state@M,n+1)
    scan(state,0)
    for i in (0,0,1,1,2,2):state=state@letters[i]
    assert sums(state)==[0,54]
    data={f"{k},{j}":round(1e6*(0.5+v*np.cos(2*np.pi*j/24)/432)) for k,v in enumerate(sums(state)) for j in range(24)}
    return data,[(n,counts[n],fail[n],hashes[n]) for n in range(6)]
