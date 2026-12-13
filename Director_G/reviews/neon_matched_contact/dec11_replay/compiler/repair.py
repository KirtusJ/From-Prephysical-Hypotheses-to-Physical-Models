"""Literal H,T compiler for one serial gauge-preserving simulation of a finite chain.

0 denotes H and 1..7 denote T to that power. A tuple multiplies left to right
as a matrix expression, so gates act on states from right to left. Powers can
always be expanded into positive T letters. Requires NumPy and SciPy.
"""
from itertools import product
from hashlib import sha256

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import expm_multiply

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
H = np.array([[1, 1], [1, -1]], complex) / np.sqrt(2)
ZETA = np.exp(1j*np.pi/4)
GATES = [H, *(np.diag([1, ZETA**k]) for k in range(1, 8))]


def phase(k):
    return (k % 8,) if k % 8 else ()


def scalar(k):
    if k % 8 == 0:
        return ()
    flip = (0, 4, 0)  # H T^4 H = X
    return flip + phase(k) + flip + phase(k)  # X T^k X T^k = omega^k I


def matrix(word):
    m = I
    for token in word:
        m = m @ GATES[token]
    return m


def inverse(word):
    return tuple(0 if i == 0 else 8-i for i in reversed(word))


def coordinates(m):
    return [m[0, 0].real, m[0, 0].imag, m[0, 1].real, m[0, 1].imag]


def make_net():
    words = []
    candidates = [(a,) for a in range(8)]
    candidates.extend((a,b,c) for a,b,c in product(range(8),range(1,8),range(8)))
    candidates.extend(product(range(0,8,2),range(1,8),range(1,8),range(1,8),(0,1,3,5)))
    for exponents in candidates:
        total_t = sum(exponents)
        if total_t % 2:
            continue
        word = phase(exponents[0])
        for k in exponents[1:]:
            word += (0,) + phase(k)
        # With even H parity, det(raw) = omega^total_t.
        # Correct the determinant with a native scalar. Both SU(2) signs are available.
        word += scalar(-total_t//2)
        words.append(word)
    mats = np.array([matrix(w) for w in words])
    assert max(abs(np.linalg.det(mats)-1)) < 2e-14
    return words, mats, np.asarray([coordinates(m) for m in mats])


def group_commutator_factors(u):
    # The eigenbasis alignment avoids an arbitrary choice at antiparallel axes.
    theta_half = np.arctan2(np.linalg.norm(u-I*np.trace(u)/2)/np.sqrt(2),
                            np.trace(u).real/2)
    if theta_half < 1e-13:
        return I, I
    phi_half = np.arcsin(np.sqrt(np.sin(theta_half/2)))
    v = I*np.cos(phi_half) - 1j*X*np.sin(phi_half)
    w = I*np.cos(phi_half) - 1j*Y*np.sin(phi_half)
    comm = v @ w @ v.conj().T @ w.conj().T
    _, cframe = np.linalg.eigh((comm-comm.conj().T)/(2j))
    _, uframe = np.linalg.eigh((u-u.conj().T)/(2j))
    turn = uframe @ cframe.conj().T
    a, b = turn @ v @ turn.conj().T, turn @ w @ turn.conj().T
    assert np.linalg.norm(a @ b @ a.conj().T @ b.conj().T-u,2) < 5e-11
    return a, b


def compile_target(target, depth, net):
    words, mats, vecs = net
    if depth == 0:
        dots = vecs @ coordinates(target)
        # Stable tie-breaking for algebraically identical approximants.
        i = int(np.argmax(np.round(abs(dots), decimals=12)))
        if dots[i] < 0:
            return scalar(4)+words[i], -mats[i]
        return words[i], mats[i]
    wp, up = compile_target(target, depth-1, net)
    v,w = group_commutator_factors(target @ up.conj().T)
    wv,vc = compile_target(v,depth-1,net)
    ww,wc = compile_target(w,depth-1,net)
    return wv+ww+inverse(wv)+inverse(ww)+wp, vc@wc@vc.conj().T@wc.conj().T@up


def make_chain(length):
    basis = [q for q in product(range(2), repeat=length) if sum(q)==length//2]
    index = {q:i for i,q in enumerate(basis)}
    mass = np.array([sum(q[x]*(-1)**x for x in range(length)) for q in basis])
    flux2 = np.array([sum(v%3 != 0 for v in np.cumsum(
        [q[x]-x%2 for x in range(length)])[:-1]) for q in basis])
    obs = np.array([sum(q[x] != x%2 for x in range(length))/length for q in basis])
    bonds = []
    h = np.diag(0.5*mass + flux2)
    for x in range(length-1):
        left, right = [], []
        for i,q in enumerate(basis):
            if q[x:x+2] != (1,0):
                continue
            j = index[q[:x]+(0,1)+q[x+2:]]
            left.append(i)
            right.append(j)
            h[i,j]=h[j,i]=-1
        bonds.append((np.asarray(left), np.asarray(right)))
    start = np.zeros((len(basis),2),complex)
    start[index[tuple(x%2 for x in range(length))],0]=1
    ref = expm_multiply(-2j*csr_matrix(h),start[:,0])
    nu = np.vdot(ref,obs*ref).real
    return start,mass,flux2,obs,bonds,nu


def tensor_dynamics(blocks, chain, n):
    bond,m,e = blocks
    psi,mass,e2,obs,bonds,_ = chain
    psi=psi.copy()
    # A coherent neutral scratch visits all links and sites in a fixed sequence.
    # These controls give precisely these matrix powers on each matter configuration.
    ops=np.array([np.linalg.matrix_power(m,int(mn))@np.linalg.matrix_power(e,int(en))
                  for mn,en in zip(mass,e2)])
    for _ in range(n):
        psi=np.einsum("bij,bj->bi",ops,psi)
        for left,right in bonds[::2]+bonds[1::2]:
            l=psi[left]
            r=psi[right]
            psi[left]=bond[0,0]*l+bond[0,1]*r
            psi[right]=bond[1,0]*l+bond[1,1]*r
    assert abs(np.linalg.norm(psi)-1)<1e-7
    return np.sum(np.abs(psi)**2*obs[:,None]).real,np.vdot(psi[:,1],psi[:,1]).real


def gauge_test():
    # Full local space: exterior fluxes are fixed constants; choose zero for both.
    # Gauss phases are determined by (e-n_left,-e-n_right) up to fixed offsets.
    for n,m,e,s in product(range(2),range(2),range(3),range(2)):
        old=((e-n)%3,(-e-m)%3)
        if n==m:
            after=(n,m,e,1-s)
        else:
            after=(m,n,(e-n+m)%3,s)
        a,b,f,_=after
        assert old==((f-a)%3,(-f-b)%3)
    print("Gauss: all 24 H support pairs preserve both endpoint syndromes; T is diagonal.")


def main():
    net=make_net()
    chain=make_chain(10)
    print(f"Half-filled dimension {len(chain[0])}; exact fixed-time pair density {chain[-1]:.10f}")
    gauge_test()
    for dt,depth in ((.1,4),(.05,4),(.025,5),(.025,6),(.0125,6)):
        n=round(2/dt)
        targets=(I*np.cos(dt)+1j*X*np.sin(dt),
                 np.diag(np.exp(1j*np.array([-.5,.5])*dt)),
                 np.diag(np.exp(1j*np.array([-1,1])*dt)))
        blocks=[]
        errs=[]
        for name,target in zip(("bond","mass","electric"),targets):
            word,expected=compile_target(target,depth,net)
            # Multiply the actual raw, positive-letter H,T word on active inputs.
            u=matrix(word)
            assert np.linalg.norm(u-expected,2)<2e-9
            assert word.count(0)%2==0
            assert abs(np.linalg.det(u)-1)<2e-9
            eps=np.linalg.norm(u-target,2)
            errs.append(eps)
            blocks.append(u)
            print(f"dt={dt} depth={depth} {name}: H={word.count(0)}, T={sum(word)}, eps={eps:.7g}, "
                  f"offdiagonal={abs(u[1,0]):.7g}, packed_sha256={sha256(bytes(word)).hexdigest()}")
        nu,leak=tensor_dynamics(blocks,chain,n)
        ideal,_=tensor_dynamics(targets,chain,n)
        print(f"dt={dt}: ideal={ideal:.10f}, literal={nu:.10f}, "
              f"|literal-exact|={abs(nu-chain[-1]):.7g}, final scratch-1={leak:.7g}, "
              f"telescoping compilation bound={n*(9*errs[0]+5*errs[1]+9*errs[2]):.7g}")


if __name__=="__main__":
    main()
