"""A local two-register latch. Clock density blocks in the ordinary complex basis."""
from pathlib import Path
import json
import numpy as np
from scipy.sparse import coo_matrix, bmat
from scipy.sparse.linalg import expm_multiply
from evolve import check

def graph():
    # No latch, A frozen, B frozen, both frozen.
    blocks=[list(range(-10,0))+[(a,b) for a in range(3) for b in range(3)],
          [(3,b) for b in range(3)],[(a,3) for a in range(3)],[(3,3)]]
    edge=[(j,j+1) for j in range(-10,-1)]+[(-1,(0,0))]
    for k in range(4):
        for j in range(2):
            edge.extend([((j,k),(j+1,k)),((k,j),(k,j+1))])
    jumps=[{(2,k):(3,k) for k in range(4)},{(k,2):(k,3) for k in range(4)}]
    return blocks,edge,jumps
blocks,edge,jumps=graph()
pairs=[(x,y) for b in blocks for x in b for y in b]
I={p:i for i,p in enumerate(pairs)}
D=len(I)
diagn=np.array([x==y for x,y in pairs],int)
def sparse(parts):
    a,b,c=zip(*parts)
    s=coo_matrix((np.array(c,dtype=np.int64),(a,b)),shape=(D,D)).tocsr()
    s.eliminate_zeros()
    return s
def make(g=2,d=0,q=0,den=1):
    # Inputs are integers, physical forward rate g/den, shift d/den, return q/den.
    # Returns the generator times 2*den in real/imaginary coordinates.
    check(g>0 and q>=0 and den>0,'rates')
    r=[];s=[]
    for i,(x,y) in enumerate(pairs):
        for a,b in edge:
            for u,v in [(a,b),(b,a)]:
                if u==x:s.append((I[v,y],i,-2*den))
                if u==y:s.append((I[x,v],i,2*den))
        if d:s.append((i,i,2*d*(int(y==-10)-int(x==-10))))
        for jump in jumps:
            for t,k in [(jump,g),({v:u for u,v in jump.items()},q)]:
                if x in t and y in t:r.append((I[t[x],t[y]],i,2*k))
                r.append((i,i,-k*(int(x in t)+int(y in t))))
    R=sparse(r);J=sparse(s)
    G=bmat([[R,-J],[J,R]],format='csr')
    check(not (np.r_[diagn,diagn*0]@G).any(),'trace')
    return G
def trace(x):
    return [(x[...,:D]*diagn)[...,a:b].sum(axis=-1) for a,b in [(0,361),(361,379),(379,380)]]
def floating(g,d=0,q=0,den=1,T=160,num=161):
    G=make(g,d,q,den)/(2*den)
    v=np.zeros(2*D);v[0]=1
    x=expm_multiply(G,v,start=0,stop=T,num=num)
    y=np.stack(trace(x),axis=1)
    check(abs(y.sum(1)-1).max()<1e-10 and y.min()>-1e-10,'mass')
    return x,y
if __name__=='__main__':
    for g,d,q,den in [(1,0,0,2),(1,0,0,1),(2,0,0,1),(3,0,0,1),(4,0,0,1),(8,0,0,1),(32,0,0,1),(2,6,0,1),(2,0,2,1)]:
        x,y=floating(g,d,q,den,320,321)
        print((g,d,q,den),y[[40,56,80,120,160,240,320],2],flush=True)
