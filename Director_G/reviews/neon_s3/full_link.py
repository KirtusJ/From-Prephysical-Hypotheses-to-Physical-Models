"""Tree-free Krylov test on 6**7 link kets with direct local S3 projectors.

This implementation uses only the group multiplication table, the graph and
characters. It never selects a tree or loads the reduced calculation.
"""
from itertools import permutations

import numpy as np
from scipy.linalg import eigh

G=list(permutations((0,1,2)))
M=np.array([[G.index(tuple(a[i] for i in b)) for b in G] for a in G])
INV=np.array([list(row).index(0) for row in M])
FIX=np.array([sum(k==q[k] for k in range(3)) for q in G])
SIGN=np.array([(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3)) for p in G])
CHI=[np.ones(6,int),SIGN,FIX-1]
d=(1,1,2)
EVEN=np.where(SIGN==1)[0]
ODD=np.where(SIGN==-1)[0]
LINKS=((0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5))
SIZE=6**7
STRIDES=6**np.arange(6,-1,-1)
digits=((np.arange(SIZE)[:,None]//STRIDES)%6).astype(np.int8)


def vertex_maps():
    maps=[]
    for v in range(6):
        terms=[None]
        for g in range(1,6):
            new=digits.copy()
            for k,(a,b) in enumerate(LINKS):
                if a==v:
                    new[:,k]=M[g,digits[:,k]]
                if b==v:
                    new[:,k]=M[digits[:,k],INV[g]]
            terms.append((new@STRIDES).astype(np.int32))
        maps.append(terms)
    return maps


def local_project(vec,r,terms):
    # Gathering permutes by g inverse; all S3 characters are real and inversion-invariant.
    answer=CHI[r][0]*vec
    for h in range(1,6):
        if CHI[r][h]:
            answer += CHI[r][h]*vec[terms[h]]
    return answer*(d[r]/6)


def all_project(vec,reps,maps):
    for r,terms in zip(reps,maps):
        vec=local_project(vec,r,terms)
    return vec


def magnetic():
    value=np.zeros(SIZE)
    for k,j,l,i in ((0,5,2,4),(1,6,3,5)):
        h=M[M[digits[:,k],digits[:,j]],M[INV[digits[:,l]],INV[digits[:,i]]]]
        value += 2-CHI[2][h]
    return value


def operator(x,mag,u):
    out=(7*u+mag/u)*x
    # The three transpositions map any even element to the three odd elements,
    # and conversely. This uses the full group basis on each of the seven links.
    for k in range(7):
        source=x.reshape(6**k,6,-1)
        target=out.reshape(source.shape)
        for src,dst in ((ODD,EVEN),(EVEN,ODD)):
            mean=source[:,src,:].mean(axis=1)
            for i in dst:
                target[:,i,:] -= u*mean
    return out


def solve(label,reps,mag,maps,u=.5):
    # The full isotypic degeneracy does not change the distinct eigenvalues.
    # A reorthogonalized Krylov subspace stays in the targeted symmetry sector.
    rng=np.random.default_rng(81264)
    q=all_project(rng.normal(size=SIZE),reps,maps)
    q/=np.linalg.norm(q)
    vecs=[]
    diag=[]
    off=[]
    for j in range(52):
        vecs.append(q)
        z=operator(q,mag,u)
        diag.append(np.dot(z,q))
        z -= diag[-1]*q
        if j:
            z -= off[-1]*vecs[-2]
        for _ in range(2):
            for basis in vecs:
                z -= np.dot(basis,z)*basis
        # Project numerical roundoff back into the same local charge sector.
        z=all_project(z,reps,maps)
        beta=np.linalg.norm(z)
        tri=np.diag(diag)
        if j:
            tri+=np.diag(off,1)+np.diag(off,-1)
        levels,V=eigh(tri,subset_by_index=[0,0])
        if j>=4 and (beta<2e-12 or abs(beta*V[-1,0])<5e-12):
            break
        if j==51:
            raise RuntimeError("Krylov reaching limit before residual convergence")
        off.append(beta)
        q=z/beta
    psi=sum(c*v for c,v in zip(V[:,0],vecs))
    en=np.dot(psi,operator(psi,mag,u))/np.dot(psi,psi)
    err=np.linalg.norm(operator(psi,mag,u)-en*psi)
    prerr=max(np.linalg.norm(psi-local_project(psi,r,terms)) for r,terms in zip(reps,maps))
    assert err<5e-10 and prerr<2e-11, (err,prerr)
    print(label,"Krylov",j+1,"energy",f"{en:.12f}","residual",f"{err:.3g}","charge error",f"{prerr:.3g}",flush=True)
    return en


if __name__=="__main__":
    maps=vertex_maps()
    mag=magnetic()
    vacuum=solve("vacuum",(0,)*6,mag,maps)
    pair=solve("pair",(2,0,0,0,0,2),mag,maps)
    baryon=solve("baryon",(2,0,2,0,2,0),mag,maps)
    print("g2=0.5 Epair-Evac",f"{pair-vacuum:.12f}","Ebaryon-Evac",f"{baryon-vacuum:.12f}")
