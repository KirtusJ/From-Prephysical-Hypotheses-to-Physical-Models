"""Exact-integer check on a reconstructed S3 two-site, two-link ring."""
from itertools import product
from collections import Counter
import numpy as np

G = range(6)  # 3*b + k means s^b r^k
def sgn(x): return 1 if x < 3 else -1
def mul(x,y): return 3*((x//3+y//3)%2)+(sgn(y)*x%3+y%3)%3
def inv(x): return (-x)%3 if x<3 else x
def conj(x,y): return mul(mul(x,y),inv(x))

states = list(product(G,G,(1,-1),(1,-1)))
index = {state:i for i,state in enumerate(states)}
def gauge(z,h,k):
    a,b,u,v=z
    return (mul(mul(h,a),inv(k)),mul(mul(k,b),inv(h)),sgn(h)*u,sgn(k)*v)
def dressing(z):
    a,b,u,v=z
    hol = mul(a,b)
    return (u*sgn(a)*v, (hol if u==1 else conj(3,hol)) if hol<3 else 3)

def operators():
    dim=len(states)
    bare_z=np.zeros((dim,dim),int)
    bare_y=np.zeros_like(bare_z)
    wrong_z=np.zeros_like(bare_z)
    hg=np.array([z[2] for z in states])
    for j,(a,b,u,v) in enumerate(states):
        hol=mul(a,b)
        bare_z[j,j] = int(hol==1)-int(hol==2)
        wrong_z[j,j] = u*(int(b==1)-int(b==2))
        for q,t in [(1,1),(2,-1)]:
            bare_y[index[a,mul(b,q),u,v],j] = t
    return bare_z, bare_y, hg[:,None]*bare_z, hg[:,None]*bare_y, wrong_z

def main():
    assert all(mul(mul(g,h),k)==mul(g,mul(h,k)) for g,h,k in product(G,repeat=3))
    z,y,Z,Y,wrong_z=operators()  # physical electric operator is iY/√3
    classes={key:[i for i,t in enumerate(states) if dressing(t)==key]
             for key in product([1,-1],range(4))}
    assert sum(map(len,classes.values())) == 144
    for ids in classes.values():
        z0=states[ids[0]]
        assert {index[gauge(z0,h,k)] for h,k in product(G,repeat=2)} == set(ids)
    for h,k in product(G,repeat=2):
        perm=[index[gauge(st,h,k)] for st in states]
        def sq(A): return int(np.sum((A[np.ix_(perm,perm)]-A)**2))
        assert sq(Z)==sq(Y)==0
        assert sq(z)==(192 if sgn(h)<0 else 0)
        assert sq(y)==(1152 if sgn(h)<0 else 0)
        if h==0 and k==1: assert sq(wrong_z)>0
    # Quotient action on unnormalized orbit vectors; nonzero off-diagonals
    # only connect equal-size classes, hence the normalized orbit matrix agrees.
    # Partial traces of the three normalized holonomy orbit states on B+root
    # Higgs. Complement basis labels A+remote Higgs; reduced state is I_12/12.
    for t in [1,-1]:
        for j in range(3):
            coeff=np.zeros((12,12),int)
            for ix in classes[t,j]:
                a,b,u,v=states[ix]
                coeff[2*b+int(u<0),2*a+int(v<0)]=1
            assert np.array_equal(coeff@coeff.T,np.eye(12,dtype=int))
    print("every computational orbit has reduced state I_12/12 on return link + root Higgs")
    mat=[]
    for A in [Z,Y]:
        cols=[]
        for ids in classes.values():
            col=A[:,ids].sum(axis=1)
            assert all(len(set(col[ix]))==1 for ix in classes.values())
            cols.append([col[ix[0]] for ix in classes.values()])
        mat.append(np.array(cols).T)
    shift=np.roll(np.eye(3,dtype=int),1,axis=0)
    block_z=np.diag([0,1,-1,0])
    block_y=np.zeros((4,4),int)
    block_y[:3,:3]=shift-shift.T
    assert np.array_equal(mat[0],np.kron(np.eye(2,dtype=int),block_z))
    assert np.array_equal(mat[1],np.kron(np.eye(2,dtype=int),block_y))
    assert np.array_equal(block_y@block_y,np.pad(np.ones((3,3),int)-3*np.eye(3,dtype=int),((0,1),(0,1))))
    print("orbits", Counter(len(ids) for ids in classes.values()))
    print("dressed Frobenius norms 0,0 for all 36 transformations")
    print("odd root: squared bare Frobenius norms 192, 1152/3=384")
    print("logical blocks: Z=diag(0,1,-1), E=i(T-T^T)/sqrt(3); reflection orbit zero")
    print("wrong raw-link diagonal failed under remote rotation as expected")

if __name__=="__main__":
    main()
