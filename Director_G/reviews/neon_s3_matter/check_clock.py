"""A clock with exact native roots for the four-site matter model, at changed step pi/12.

Each occupied pair is one mode at each end of a link. The matter-coordinate
order here runs from the two left colors to the two right colors.
"""
from itertools import product
import numpy as np
from scipy.linalg import expm

ROOT = np.exp(2j*np.pi/720)
ANGLE = np.pi/12


def homogeneous(mat,degree):
    for row in (mat,mat.T):
        assert np.all(np.count_nonzero(abs(row)>1.e-11,axis=0)==degree)
    z=mat[abs(mat)>1.e-11]*np.sqrt(degree)
    assert np.max(abs(z**720-1)) < 2.e-10


def gauge_color(a,b):
    w=np.exp(2j*np.pi/3)
    return np.linalg.matrix_power(np.array([[0,1],[1,0]]),a)@np.diag([w**b,w**(-b)])


def fermion_hop(left,right,phase):
    # c_left† c_right and its adjoint in the ordered occupation basis.
    h=np.zeros((16,16),complex)
    for n in range(16):
        if ((n>>right)&1)==0 or ((n>>left)&1):
            continue
        between=sum((n>>j)&1 for j in range(left+1,right))
        target=n^(1<<left)^(1<<right)
        h[target,n]=(-1)**between*phase
        h[n,target]=h[target,n].conjugate()
    return h


def one_color_compiler(left,right,h):
    # In each doublet {01,10}, diagonalize h. Pair {00,11} too to keep degree two.
    # The inactive doublet gets eigenphase 1 on both outputs, undoing its mixing.
    mix=np.zeros_like(h)
    eigenphase=np.ones(16,complex)
    for n in range(16):
        if n & (1<<left):
            continue
        partner=n^(1<<left)^(1<<right)
        z=h[partner,n]
        if abs(z)>.5:
            eigenphase[n]=np.exp(-1j*ANGLE)
            eigenphase[partner]=np.exp(1j*ANGLE)
        else:
            z=1
        mix[n,n]=mix[n,partner]=1/np.sqrt(2)
        mix[partner,n]=z/np.sqrt(2)
        mix[partner,partner]=-z/np.sqrt(2)
    first=mix.conj().T
    second=mix*eigenphase
    homogeneous(first,2)
    homogeneous(second,2)
    assert np.allclose(second@first,expm(-1j*ANGLE*h),atol=2e-14,rtol=0)
    return second@first


def main():
    for a,b,orientation in product(range(2),range(3),(-1,1)):
        rep=gauge_color(a,b)
        total=np.zeros((16,16),complex)
        out=np.eye(16,dtype=complex)
        for right in range(2):
            left=np.argmax(abs(rep[:,right]))
            h=fermion_hop(int(left),2+right,orientation*rep[left,right])
            total+=h
            out=one_color_compiler(int(left),2+right,h)@out
        assert np.allclose(out,expm(-1j*ANGLE*total),atol=3e-14,rtol=0)

    f2=np.array([[1,1],[1,-1]])/np.sqrt(2)
    f3=np.exp(2j*np.pi*np.outer(range(3),range(3))/3)/np.sqrt(3)
    f=np.kron(f2,f3)
    cas=np.eye(6)-np.kron(np.array([[0,1],[1,0]]),np.ones((3,3))/3)
    values=np.array([0,1,1,2,1,1])
    second=f.conj().T*np.exp(-1j*ANGLE*1.5*values)
    homogeneous(f,6)
    homogeneous(second,6)
    assert np.allclose(second@f,expm(-1j*ANGLE*1.5*cas),atol=1e-14,rtol=0)
    for angle in (ANGLE,.8*ANGLE,1.5*ANGLE,ANGLE/1.5):
        assert abs(np.exp(-720j*angle)-1)<2e-13
    print("12 dressed bond blocks and their two color factors verified at pi/12.")
    print("Six-way electric gates verified. All primitive phases are 720th roots or smaller.")


if __name__=="__main__":
    main()
