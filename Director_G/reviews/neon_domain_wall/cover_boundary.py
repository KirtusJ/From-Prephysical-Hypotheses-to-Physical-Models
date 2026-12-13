"""Check the small set of |k|=.8 boundary cells omitted by the outer grid summary."""

from itertools import product
from math import acos, cos, pi
import numpy as np


I = np.eye(2)
X = np.array([[0,1],[1,0]])
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1,-1])
I4 = np.eye(4)
G = [np.kron(X,m) for m in (X,Y,Z)] + [np.kron(Y,I)]
g5 = np.kron(Z,I)
L = 16
phi = -5*pi/12
theta = pi/12


def rotation(angle):
    return np.diag(np.exp(-1j*angle*np.diag(g5)))


def along(k,gen):
    # e^(-ik gamma/2) cancels the scalar factors of the conditional shifts.
    b = np.cos(k/2)*I4 - 1j*np.sin(k/2)*gen
    return b @ rotation(phi) @ b @ rotation(-phi)


def transverse():
    fwd = np.roll(np.eye(L),1,axis=0)
    p = (I4+G[3])/2
    m = (I4-G[3])/2
    plus = np.kron(fwd,p)+np.kron(np.eye(L),m)
    minus = np.kron(np.eye(L),p)+np.kron(fwd.T,m)
    mass = np.diag(np.concatenate([np.diag(rotation(theta if s<L//2 else -theta)) for s in range(L)]))
    return mass @ minus @ np.kron(np.eye(L),rotation(phi)) @ plus @ np.kron(np.eye(L),rotation(-phi))


def check():
    outer_node_lower = .200826 # downward-rounded value from the author's 16^3 replay
    coarse_half = pi/16
    fine_half = pi/32
    outer_margin = outer_node_lower-3*cos(phi)*coarse_half
    left = transverse()
    def node_bound(k):
        unit = along(k[2],G[2]) @ along(k[1],G[1]) @ along(k[0],G[0])
        walk = left @ np.kron(np.eye(L),unit)
        assert np.max(abs(walk @ walk.conj().T-np.eye(4*L))) < 3e-14
        # min distance of eigenphase to either 0 or pi = acos(||Herm(W)||).
        h = (walk + walk.conj().T)/2
        _,v = np.linalg.eigh(h)
        row_norm = lambda a: np.max(np.sum(abs(a),axis=1))
        gram_defect = row_norm(v.conj().T @ v - np.eye(4*L))
        assert gram_defect < 1e-11
        cosine_upper = row_norm(v.conj().T @ h @ v)/(1-gram_defect)
        return acos(min(1,cosine_upper+1e-8))
    ctr = 0
    fine_ctr = 0
    worst = pi
    for pos in product(range(-2,3),repeat=3):
        center = np.array(pos)*(pi/8)
        if np.linalg.norm(center) >= .8 or np.linalg.norm(abs(center)+coarse_half) < .8:
            continue
        ctr += 1
        for offsets in product((-fine_half,fine_half),repeat=3):
            k = center+offsets
            if np.linalg.norm(abs(k)+fine_half) < .8:
                continue
            fine_ctr += 1
            worst = min(worst,node_bound(k))
    inner_margin = worst-3*cos(phi)*fine_half
    assert ctr > 0 and inner_margin > outer_margin > .048
    print(f"Boundary coarse cells: {ctr}; refined test centers: {fine_ctr}; minimum nodal gap {worst:.9f}.")
    print(f"Refined boundary margin {inner_margin:.9f}; external-cell margin {outer_margin:.9f}.")

    # Independently check all cells centered *inside* the original 0.8 cutoff
    # (including the origin). Dyadic cubes are discarded only after they have
    # sufficient nodal clearance for their entire derivative error allowance.
    queue = [(np.array(p)*pi/8,coarse_half,0) for p in product(range(-2,3),repeat=3)
             if np.linalg.norm(np.array(p)*pi/8) < .8]
    tested = 0
    finest = 0
    global_margin = outer_margin
    target_margin = .0004
    while queue:
        k,r,level = queue.pop()
        tested += 1
        finest = max(finest,level)
        lower = node_bound(k) - 3*cos(phi)*r
        if lower >= target_margin:
            global_margin = min(global_margin,lower)
        else:
            assert level < 14
            queue.extend((k+offset,r/2,level+1) for offset in product((-r/2,r/2),repeat=3))
    print(f"All central cells: {tested} evaluated centers, deepest bisection {finest}, "
          f"whole-torus margin {global_margin:.9f} at Ls=16.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    check()
