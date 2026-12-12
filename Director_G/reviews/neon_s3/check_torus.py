"""Independent S3 torus checks. NumPy, SciPy and SymPy. No packet imports.

For 2x2, all 6^8 unreduced configurations are classified by repeated local
group minima. A separate local-neighborhood expansion handles larger tori.
"""
from collections import Counter
from itertools import permutations, product
import os

os.environ.setdefault("OPENBLAS_NUM_THREADS","3")

import numpy as np
import scipy.linalg as la
import scipy.sparse as sparse
import sympy as sp


perms=list(permutations(range(3)))
mul=np.array([[perms.index(tuple(a[b[i]] for i in range(3))) for b in perms]
              for a in perms],dtype=np.int8)
inv=np.array([list(row).index(0) for row in mul])
chi=np.array([sum(i==p[i] for i in range(3))-1 for p in perms])
trans=np.where(chi==0)[0]
conj=mul[mul,inv[:,None]]
assert len(trans)==3 and np.array_equal(conj[0],np.arange(6))


class Torus:
    def __init__(self,nx,ny):
        self.nx,self.ny=nx,ny
        self.V=nx*ny
        self.L=2*self.V
        self.edges=[]
        self.squares=[]
        v=lambda x,y:(y%ny)*nx+(x%nx)
        for y in range(ny):
            for x in range(nx):
                j=v(x,y)
                self.edges.extend([(j,v(x+1,y)),(j,v(x,y+1))])
                self.squares.append((2*j,2*v(x+1,y)+1,2*v(x,y+1),2*j+1))
        self.hloops=[[2*v(x,y) for x in range(nx)] for y in range(ny)]
        self.vloops=[[2*v(x,y)+1 for y in range(ny)] for x in range(nx)]

    def plaquettes(self,cfg):
        return np.stack([mul[mul[cfg[...,a],cfg[...,b]],inv[mul[cfg[...,d],cfg[...,c]]]]
                         for a,b,c,d in self.squares],axis=-1)

    def flat_basis(self):
        # Holonomies on wrap edges, with a commuting (a,b) at the base point.
        seeds={}
        for a,b in product(range(6),repeat=2):
            if mul[a,b]!=mul[b,a]:
                continue
            path=np.zeros(self.L,np.int8)
            for e,(src,_) in enumerate(self.edges):
                if e%2==0 and src%self.nx==self.nx-1:
                    path[e]=a
                if e%2==1 and src//self.nx==self.ny-1:
                    path[e]=b
            seeds[self.canonical(path)]=path
        assert len(seeds)==8
        return seeds

    def canonical(self,g):
        # Tree paths run east along the bottom followed by north in each column.
        h=[0]*self.V
        for y in range(self.ny):
            for x in range(self.nx):
                k=y*self.nx+x
                if y:
                    h[k]=mul[h[k-self.nx],g[2*(k-self.nx)+1]]
                elif x:
                    h[k]=mul[h[k-1],g[2*(k-1)]]
        word=np.array([mul[mul[h[a],g[e]],inv[h[b]]] for e,(a,b) in enumerate(self.edges)])
        return min(row.tobytes() for row in conj[:,word])

    def neighbors(self,g):
        for e,h in product(range(self.L),trans):
            y=g.copy()
            y[e]=mul[h,y[e]]
            yield y


def perturbation(t):
    flat=t.flat_basis()
    rows=list(flat)
    first={}
    outward=[]
    for k in rows:
        dest=Counter()
        for y in t.neighbors(flat[k]):
            assert sum(2-chi[t.plaquettes(y)])==4
            target=t.canonical(y)
            first[target]=y
            dest[target]+=1
        outward.append(dest)
    shell=list(first)
    index={k:i for i,k in enumerate(shell)}
    flat_index={k:i for i,k in enumerate(rows)}
    F=np.array([[d[k] for k in shell] for d in outward],int)
    G=np.zeros((len(shell),8),int); J=np.zeros((len(shell),len(shell)),int)
    for i,k in enumerate(shell):
        for y in t.neighbors(first[k]):
            dest=t.canonical(y)
            if dest in flat_index:
                G[i,flat_index[dest]]+=1
            if dest in index:
                J[i,index[dest]]+=1
    second=-sp.Matrix(F@G)/36
    third=-sp.Matrix(F@J@G)/432
    sym=sp.Symbol("lambda")
    polynomials={
      (2,2):(3*sym+2)**4*(27*sym**2+36*sym+10)*(81*sym**2+108*sym+22),
      (2,3):(sym+1)**4*(2*sym+1)*(2*sym+3)*(6*sym+5)*(6*sym+7),
      (3,3):(2*sym+3)**8}
    proposed=sp.Poly(polynomials[t.nx,t.ny],sym).monic()
    assert sp.expand(second.charpoly(sym).as_expr()-proposed.as_expr())==0
    print(t.nx,t.ny,"first shell",len(shell),"second-order characteristic polynomial",
          sp.factor(second.charpoly(sym).as_expr()))
    if second==second[0,0]*sp.eye(8):
        proposed=sp.Poly(sym**4*(96*sym**2-1)*(288*sym**2-7),sym).monic()
        assert sp.expand(third.charpoly(sym).as_expr()-proposed.as_expr())==0
        print("scalar second order",second[0,0],"next-order characteristic polynomial",
              sp.factor(third.charpoly(sym).as_expr()))
    return second,third


def raw_orbits(t):
    # No tree, chord choice or Hilbert-space reduction from the submitted code.
    nd=6**t.L
    ids=np.arange(nd,dtype=np.int32)
    radix=(6**np.arange(t.L)).astype(np.int32)
    digits=np.array([(ids//w)%6 for w in radix],np.int8)
    labels=ids.copy()
    for vertex in range(t.V):
        reduced=labels.copy()
        for h in range(1,6):
            translated=ids.copy()
            for e,(src,dst) in enumerate(t.edges):
                if vertex not in (src,dst):
                    continue
                d=digits[e]
                y=mul[h,d] if src==vertex else d
                if dst==vertex:
                    y=mul[y,inv[h]]
                translated+=(y-d).astype(np.int32)*radix[e]
            reduced=np.minimum(reduced,labels[translated])
        labels=reduced
    representatives,orbit,size=np.unique(labels,return_inverse=True,return_counts=True)
    g=digits[:,representatives].T
    roots=np.arange(len(size))
    bvals=(2-chi[t.plaquettes(g)]).sum(axis=1)
    src=[];dst=[];weights=[]
    for e,h in product(range(t.L),trans):
        diff=(mul[h,g[:,e]]-g[:,e]).astype(np.int32)
        d=orbit[representatives+radix[e]*diff]
        src.extend(roots);dst.extend(d);weights.extend(np.sqrt(size/size[d])/3)
    adjacency=sparse.coo_matrix((weights,(dst,src)),shape=(len(size),len(size))).tocsr()
    assert np.max(abs((adjacency-adjacency.T).data),initial=0)<1e-14
    electric=t.L*sparse.eye(len(size))-adjacency
    assert max(abs(electric@np.sqrt(size/nd)))<1e-13
    loops=[]
    for edges in t.hloops+t.vloops:
        h=np.zeros(len(size),int)
        for e in edges:
            h=mul[h,g[:,e]]
        loops.append(np.sqrt(size/nd)*chi[h])
    return electric,bvals,np.array(loops)


def spectrum():
    t=Torus(2,2)
    electric,bvals,loops=raw_orbits(t)
    assert np.allclose(loops@loops.T,np.eye(4)) and np.allclose(electric@loops.T,2*loops.T)
    assert len(bvals)==1393 and sum(bvals==0)==8 and min(bvals[bvals>0])==3
    print("2 2 physical dimensions by bare magnetic energy",dict(sorted(Counter(map(int,bvals)).items())))
    he=electric.toarray()
    kinetic=la.eigh(he,eigvals_only=True,subset_by_index=(0,9))
    print("lowest bare electric energies",kinetic.round(8))
    assert np.allclose(kinetic,[0,2,2,2,2,4,4,4,4,4])
    source_rows=[
      (.15,1.1963,.000485,.002807,19.989015,.99993),
      (.4,3.1304,.009337,.053543,7.288109,.99648),
      (.8,5.7872,.102208,.479651,2.275451,.92316),
      (1.2,5.9335,1.518479,2.570794,2.640175,.25979),
      (2,3.8663,3.861967,7.201314,7.453924,.06933),
      (5,1.5919,9.992442,19.784803,19.797370,.01015)]
    for x,e0,g1,g7,g8,w in source_rows:
        ham=x*he+np.diag(bvals/x)
        energies,V=la.eigh(ham,subset_by_index=(0,12))
        E=energies-energies[0]
        prob=abs(V)**2
        W=1-np.dot(bvals,prob[:,0])/(2*t.V)
        assert abs(energies[0]-e0)<5.1e-5 and abs(W-w)<5.1e-6
        assert np.max(abs(E[[1,7,8]]-[g1,g7,g8]))<5.1e-7
        sel=abs(energies-energies[1])<1e-8
        loop=(abs(loops@V[:,sel])**2).sum(axis=0).mean()
        print(f"x={x:4.2f} E0={energies[0]:.9f} E1gap={E[1]:.9f} "
              f"E7gap={E[7]:.9f} E8gap={E[8]:.9f} E8-E7={E[8]-E[7]:.9f} W={W:.9f} "
              f"P(flat|gs)={prob[bvals==0,0].sum():.8f} P(B=3|level8)={prob[bvals==3,8].sum():.8f} "
              f"P(short winding loops|level1)={loop:.8f}; lowest gaps {E[1:8].round(6)}")
        assert np.max(abs(ham@V-V*energies))<1e-9


if __name__=="__main__":
    spectrum()
    for size in ((2,2),(2,3),(3,3)):
        perturbation(Torus(*size))
