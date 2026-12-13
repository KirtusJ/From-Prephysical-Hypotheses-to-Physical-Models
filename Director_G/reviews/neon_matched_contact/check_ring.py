"""Four-site periodic consistency check, including the Fock sign on the wrap bond."""
from itertools import product
import numpy as np
from scipy.sparse import diags, eye


def main():
    L=4
    configs=[(occ,f) for occ in product(range(2),repeat=L) for f in product(range(3),repeat=L)]
    ids={state:i for i,state in enumerate(configs)}
    g=np.array([[(f[x]-f[x-1]-occ[x]+(x % 2)) % 3 for x in range(L)] for occ,f in configs])
    omega=np.exp(2j*np.pi/3)
    physical=np.all(g==0,axis=1)
    for undressed in (set(),{0},set(range(4))):
        # Diagonal phase values are immaterial to both tests. Include one nontrivial choice.
        phases=[np.exp(-1j*(np.pi/2*sum(((-1)**x)*occ[x] for x in range(L))+
                              2*np.pi/3*sum(e!=0 for e in f))) for occ,f in configs]
        w=diags(phases,format='csr')
        for x in (0,2,1,3):
            y=(x+1)%L
            bond=eye(len(configs),dtype=complex,format='lil')
            for i,(occ,f) in enumerate(configs):
                if (occ[x],occ[y])!=(1,0):
                    continue
                b=list(occ); b[x],b[y]=0,1
                e=list(f)
                if x not in undressed:
                    e[x]=(e[x]-1)%3
                j=ids[tuple(b),tuple(e)]
                fermion_sign=(-1)**(sum(occ)-1) if y==0 else 1
                bond[i,i]=bond[j,j]=np.cos(np.pi/4)
                bond[i,j]=bond[j,i]=1j*fermion_sign*np.sin(np.pi/4)
            w=bond.tocsr()@w
            if x == 0:
                first_comm=max(abs((diags(omega**g[:,i])@w-w@diags(omega**g[:,i])).data)
                               .max(initial=0) for i in range(L))
            if x == 2:
                # The checker has now applied both disjoint even bonds.
                even_comm=max(abs((diags(omega**g[:,i])@w-w@diags(omega**g[:,i])).data)
                              .max(initial=0) for i in range(L))
        err=w.getH()@w-eye(len(configs))
        max_commutator=max((abs((diags(omega**g[:,x])@w-w@diags(omega**g[:,x])).data)
                            .max(initial=0)) for x in range(L))
        print('undressed bonds',undressed,'dimension',len(configs),'physical',physical.sum(),
              'unitary error',abs(err.data).max(initial=0),'1-bond commutator',first_comm,
              'full-even-layer commutator',even_comm,'full-step max local commutator',max_commutator)
        if not undressed:
            assert even_comm<1e-13 and max_commutator<1e-13
        else:
            assert np.isclose(first_comm,np.sqrt(1.5)) and np.isclose(even_comm,np.sqrt(1.5))
            assert np.isclose(max_commutator,np.sqrt(3)/2)


if __name__=='__main__':
    main()
