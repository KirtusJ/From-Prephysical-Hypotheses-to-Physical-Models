"""Independent finite L=10 Z3 reproduction; use imbalance per site as pair density."""
from itertools import combinations
import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh, expm_multiply


class Sector:
    def __init__(self, n=5, endpoints=None):
        self.L = L = 10
        configurations = [sum(1 << i for i in pos) for pos in combinations(range(L), n)]
        self.ind = {config: j for j, config in enumerate(configurations)}
        self.occ = np.array([[config >> i & 1 for i in range(L)] for config in configurations])
        self.sea = sum(1 << i for i in range(1,L,2))
        bg = np.arange(L) % 2
        charge = self.occ - bg
        if endpoints:
            l, r = endpoints
            charge[:, l] += 1
            charge[:, r] -= 1
        # E_in=E_out=0, E_x−E_(x−1) equal to net charge at x modulo 3.
        assert np.all(charge.sum(axis=1) % 3 == 0)
        self.fields = (np.cumsum(charge, axis=1)[:, :-1] + 1) % 3 - 1
        self.energy = (self.fields**2).sum(axis=1)
        self.mass = self.occ @ ((-1)**np.arange(L))
        self.defect = np.abs(self.occ-bg)
        self.bonds = []
        for x in range(L-1):
            pairs = [(j, self.ind[s ^ (3 << x)]) for j,s in enumerate(configurations)
                     if s >> x & 3 == 1]
            self.bonds.append(np.array(pairs, dtype=int).T)

    def hamiltonian(self, m, e, hop=1):
        a,b = np.hstack(self.bonds)
        i,j = np.r_[a, b], np.r_[b, a]
        return diags(self.mass*m + self.energy*e) + coo_matrix(
            (np.full(len(i),-hop), (i,j)), shape=(len(self.mass),len(self.mass)))

    def ground(self, m, e, hop=1):
        H = self.hamiltonian(m,e,hop)
        energy,psi = eigsh(H,k=1,which='SA',tol=1e-13,v0=np.ones(H.shape[0]))
        return energy[0], abs(psi[:,0])**2

    def gate(self, psi, tau, pM, pE):
        psi *= np.exp(-1j*(pM*self.mass+pE*self.energy))
        for parity in (0,1):
            for a,b in self.bonds[parity::2]:
                u,v = psi[a], psi[b]
                c,s = np.cos(tau), 1j*np.sin(tau)
                psi[a], psi[b] = c*u+s*v, c*v+s*u
        return psi

    def vacuum(self):
        state=np.zeros(len(self.occ),complex)
        state[self.ind[self.sea]]=1
        return state


def static_tables():
    expected = {(1.5,.5): [.4387,1.3496,2.2603,3.1725],
                (.8,1): [.7467,2.2838,2.6061,2.6840]}
    for m,e in [(1.5,.5),(.8,1)]:
        sea=Sector()
        e0=sea.ground(m,e)[0]
        for r in (2,4,6,8):
            l=1
            s=Sector(endpoints=(l,r))
            en,p=s.ground(m,e)
            assert abs((en-e0)-expected[m,e][(r-2)//2]) < .000051
            fields=s.fields[:,l:r]
            screened=(s.occ[:,l]==0)&(s.occ[:,r]==1)
            all_min=[Sector(n,(l,r)).ground(m,e)[0] for n in (2,5,8)]
            assert np.isclose(en,min(all_min))
            zero_hop=np.min(s.mass*m+s.energy*e)-np.min(sea.mass*m+sea.energy*e)
            print('static m,e,d,V,E_mean,E_centre,P(endpoint screening),V_no_hop',
                  *(f'{v:.8f}' for v in (m,e,r-l,en-e0,p@fields.mean(1),
                                          p@fields[:,(r-l)//2],p@screened,zero_hop)))


def vacuum_tables():
    s=Sector()
    for hop in (.5,1.):
        tstep=.05
        exact=expm_multiply(-1j*s.hamiltonian(.5,1.,hop),s.vacuum(),start=0,stop=2,num=41)
        psi=s.vacuum()
        signal=[0]
        for t in range(40):
            psi=s.gate(psi,tstep*hop,tstep*.5,tstep)
            signal.append(abs(psi)**2 @ s.defect.mean(axis=1))
        target=abs(exact)**2 @ s.defect.mean(axis=1)
        if hop == 1:
            assert abs(target[-1]-.21685358) < 5e-8
            assert abs(signal[-1]-.21772465) < 5e-8
        print('evolve',hop,target[-1],signal[-1],max(abs(target-signal)))


def resonance():
    l,r=2,7
    # tuple = tau/pi, phi_M/pi, phi_E/pi; initial state is always bare matter sea.
    settings=[(1/12, 1/2, e) for e in (0,1/3,1/2,2/3,1)]
    settings += [(1/12,1/3,2/3),(1/12,1/3,-2/3),(0,1/2,1)]
    for tau,m,e in settings:
        for endpoints in [(l,r),None]:
            s=Sector(endpoints=endpoints)
            p=s.vacuum()
            f=s.fields[:,l:r]
            obs=np.stack([f.mean(1),s.fields[:,(l+r)//2],s.defect[:,l+1:r].mean(1),
                          (f==[1,0,0,0,1]).all(1),(f==0).all(1),s.defect.mean(1)],axis=1)
            trace=[]
            for _ in range(80):
                s.gate(p,tau*np.pi,m*np.pi,e*np.pi)
                assert abs(np.vdot(p,p)-1)<1e-11
                trace.append(abs(p)**2@obs)
            trace=np.array(trace)
            if tau and m == .5 and e == 1:
                compare = [.49893203,.60466581,.49389756,.14900901] if endpoints else [
                    .12071767,.28747754,.47884288,.04571854]
                assert np.allclose(trace.mean(0)[:4], compare, rtol=0, atol=1e-7)
            print('Floquet tau/pi,phiM/pi,phiE/pi,tube,E_mean,E_centre,interior_defects,'
                  'P(gap10001),P(all five links zero),global_defects,minE,maxInterior',
                  tau,m,e,bool(endpoints),
                  *(f'{v:.8f}' for v in [*trace.mean(0),trace[:,0].min(),trace[:,2].max()]))


if __name__=='__main__':
    static_tables()
    vacuum_tables()
    resonance()
