"""One-fermion caging and an algebraic physical-basis check of the full Floquet obstruction."""
from itertools import permutations, product

import numpy as np
from scipy.linalg import expm

GROUP = list(permutations(range(3)))
INDEX = {p:j for j,p in enumerate(GROUP)}
PRODUCT = [[INDEX[tuple(p[q[i]] for i in range(3))] for q in GROUP] for p in GROUP]
SIGN = [(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3)) for p in GROUP]
REFLECTIONS = [i for i,s in enumerate(SIGN) if s==-1]


def physical_empty_sector():
    links = list(product(range(6),repeat=4))
    coefficients = np.zeros((len(links),3),dtype=int)
    for row,(a,b,c,d) in enumerate(links):
        loop = PRODUCT[PRODUCT[a][b]][PRODUCT[c][d]]
        index = 0 if loop==0 else 1 if SIGN[loop]<0 else 2
        coefficients[row,index] = SIGN[b]*SIGN[c]
    # Three independent physical basis vectors in the group-coordinate embedding.
    assert np.array_equal(coefficients.T@coefficients,np.diag([216,648,432]))
    translated = np.zeros_like(coefficients)
    for row,word in enumerate(links):
        for edge in range(4):
            for t in REFLECTIONS:
                new = list(word)
                new[edge] = PRODUCT[t][word[edge]]
                index = sum(g*6**i for i,g in enumerate(reversed(new)))
                translated[row] += coefficients[index]
    # The sum of all twelve transpositions vanishes identically on this basis.
    assert not np.any(translated)
    for row,word in enumerate(links):
        for vertex in range(4):
            for g in range(6):
                inv = PRODUCT[g].index(0)
                w = list(word)
                w[vertex] = PRODUCT[g][w[vertex]]
                prev = (vertex-1)%4
                w[prev] = PRODUCT[w[prev]][inv]
                index = sum(v*6**i for i,v in enumerate(reversed(w)))
                assert np.array_equal(coefficients[index], coefficients[row]*(SIGN[g] if vertex%2 else 1))
    print("Exact empty-sector orbit sizes: 216, 648, 432; H_E=4I; H_B=diag(0,2,3)")


def caging():
    eye = np.eye(4)
    z = np.diag([1,-1,1,-1])
    edges = []
    for j in range(4):
        op = np.zeros((4,4))
        op[j,(j+1)%4] = op[(j+1)%4,j] = -1 if j==3 else 1
        edges.append(op)
    adj = sum(edges)
    assert np.array_equal(adj@adj,2*eye) and not np.any(adj@z+z@adj)
    for m,tau,g in ((1,.5,.4),(1,.5,6),(.8,1,1.5)):
        kinetic = tau*adj+m*z
        omega = np.sqrt(m*m+2*tau*tau)
        offset = 4*g+2/g
        assert np.allclose(np.linalg.eigvalsh(kinetic+offset*eye),
                           offset+omega*np.array([-1,-1,1,1]))
        for time in (.25,1.,np.pi):
            psi = expm(-1j*time*kinetic)[:,0]
            assert abs(psi[2]) < 1e-14
            assert np.allclose(abs(psi[[1,3]])**2,(tau*np.sin(time*omega)/omega)**2)
    dt=.25
    u=eye.astype(complex)
    for edge in edges:
        u=expm(-1j*dt*edge)@u
    u=expm(-1j*.8*dt*z)@u
    p=abs(u[2,0])**2
    assert abs(p-np.sin(dt)**4*np.cos(dt)**2)<1e-15
    zero_flux=adj.copy()
    zero_flux[0,3]=zero_flux[3,0]=1
    assert abs(abs(expm(-1j*np.pi/2*zero_flux)[2,0])**2-1)<1e-14
    print("Opposite vertex, one submitted ordered tick from site 0:",p)
    print("Same Hamiltonian run continuously: zero for all times; wrap-flux removal enables transfer.")


if __name__=="__main__":
    physical_empty_sector()
    caging()
