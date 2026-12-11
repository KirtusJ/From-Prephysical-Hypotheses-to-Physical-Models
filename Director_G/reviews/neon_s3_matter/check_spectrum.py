"""Independent tree-gauge single-plaquette S3 checker. Dependency: NumPy only."""

from collections import Counter
from functools import cache
from itertools import product
from math import sqrt
import numpy as np

G = range(6)
Z = np.exp(1j*np.pi/3)
PHASE = [Z**j for j in range(6)]


def mul(g,h):
    a,b = divmod(g,3)
    c,d = divmod(h,3)
    return 3*(a^c) + ((-1)**c*b+d)%3


INV = [next(h for h in G if mul(g,h)==0) for g in G]


def occ(mask):
    return tuple(((mask>>(2*v))&3).bit_count() for v in range(4))


@cache
def site_transform(g,mask,start):
    """Act with g on sites start,...,3. Include odd-site sign twist."""
    a,b = divmod(g,3)
    phase = 0
    out = mask
    for v in range(start,4):
        pair = (mask>>(2*v)) & 3
        phase += 3*a*(v%2)
        if pair == 3:
            phase += 3*a
        elif pair in (1,2):
            phase += 2*b*(3-2*pair)
            if a:
                out ^= 3<<(2*v)
    return out,phase%6


def occupation_basis(nf):
    return [(u,m) for u in G for m in range(256) if m.bit_count()==nf]


def spin_networks():
    # Link irreps 0=trivial, 1=sign, 2=standard. Fusion is multiplicity free.
    counts = Counter()
    for ns in product(range(3),repeat=4):
        matter = tuple(2 if n==1 else ((n//2)^(v%2)) for v,n in enumerate(ns))
        for links in product(range(3),repeat=4):
            for v,r in enumerate(matter):
                a,b = links[v-1],links[v]
                pair = (0,1,2) if a==b==2 else ((2,) if 2 in (a,b) else (a^b,))
                if r not in pair:
                    break
            else:
                cost = sum((0,2,1)[x] for x in links)
                counts[sum(ns),cost,ns] += 1
    return counts


def build(nf,wrap_phase=-1):
    states = occupation_basis(nf)
    ix = {st:i for i,st in enumerate(states)}
    remaining = set(states)
    cols = []
    while remaining:
        u,m = min(remaining)
        orbit = {}
        allowed = True
        for g in G:
            new,ph = site_transform(g,m,0)
            key = mul(mul(g,u),INV[g]),new
            if key in orbit and orbit[key]!=ph:
                allowed = False
            orbit[key] = ph
        remaining -= orbit.keys()
        if allowed:
            v = np.zeros(len(states),complex)
            for key,ph in orbit.items():
                v[ix[key]] = PHASE[ph]/sqrt(len(orbit))
            cols.append(v)
    b = np.array(cols).T.copy()
    assert np.max(abs(b.conj().T@b - np.eye(len(cols)))) < 2e-14
    ep = 4*b.copy()
    hops = [np.zeros_like(b) for _ in range(4)]
    ms, bs = [], []
    for i,(u,m) in enumerate(states):
        n = occ(m)
        ms.append(n[0]+n[2]-n[1]-n[3])
        bs.append((0,3,3,2,2,2)[u])
        for l in range(4):
            for s in (3,4,5):
                m2,ph = site_transform(s,m,l+1)
                ep[ix[mul(s,u),m2]] -= PHASE[ph]*b[i]/3
            g = u if l==3 else 0
            a,exp = divmod(g,3)
            for color in (0,1):
                src = 2*((l+1)%4)+color
                dst = 2*l+(color^a)
                if not (m>>src)&1 or (m>>dst)&1:
                    continue
                between = ((1<<max(src,dst))-(1<<(min(src,dst)+1)))
                sgn = (-1)**((between&m).bit_count())
                val = sgn*PHASE[2*exp*(1-2*color)%6]*(wrap_phase if l==3 else 1)
                j = ix[u,m^(1<<src)^(1<<dst)]
                hops[l][j] += val*b[i]
                hops[l][i] += val.conjugate()*b[j]
    def restrict(applied):
        a = b.conj().T@applied
        assert np.max(abs(applied-b@a))<3e-14
        assert np.max(abs(a-a.conj().T))<2e-14
        return (a+a.conj().T)/2
    pieces = [restrict(x) for x in hops+[np.array(ms)[:,None]*b,ep,np.array(bs)[:,None]*b]]
    return states,b,pieces


def evs(p,g2):
    *hops,m,e,mag = p
    return np.linalg.eigh(.5*sum(hops)+m+g2*e+mag/g2)


def probability(st,b,ground,patterns):
    rows = [i for i,(_,mask) in enumerate(st) if occ(mask) in patterns]
    y = (b@ground)[rows]
    return np.linalg.eigvalsh(y.conj().T@y)


def low_joint(st,b,p):
    """Exact analytic checks use link irreps; identify leading sectors numerically."""
    m,e = p[-3:-1]
    de,ve = np.linalg.eigh(e)
    assert np.max(abs(de-np.round(de)))<1e-12
    dim_e = np.count_nonzero(de<de[0]+.5)
    v = ve[:,:dim_e]
    dm,vm = np.linalg.eigh(v.conj().T@m@v)
    n = np.count_nonzero(dm<dm[0]+.5)
    low = v@vm[:,:n]
    counts = Counter()
    for (_,mask),wt in zip(st,np.sum(abs(b@low)**2,axis=1)):
        counts[occ(mask)] += wt
    return (round(de[0]),dim_e,round(dm[0]),n,
            {k:round(x) for k,x in counts.items() if x>1e-8})


def expu(a,t):
    w,v = np.linalg.eigh(a)
    return (v*np.exp(-1j*t*w))@v.conj().T


def propagation(st,b,p):
    *hs,m,e,mag = p
    hs = [.5*h for h in hs]
    mag = mag/1.5
    vac = sum((b[j,:].conjugate()/sqrt(6) for j,(u,mask) in enumerate(st)
               if occ(mask)==(0,2,0,2)))
    assert abs(np.linalg.norm(vac)-1)<1e-13
    exact = expu(sum(hs)+m+1.5*e+mag,1)@vac
    energy = lambda psi: np.vdot(psi,e@psi).real
    print("Continuous ideal <H_E> =",round(energy(exact),9))
    def repeated(sequence):
        step = np.eye(len(exact),dtype=complex)
        for u in sequence:
            step = u@step
        return np.linalg.matrix_power(step,k)@vac
    for k in (4,8,16,32):
        dt = 1/k
        edges = [mag,1.5*e,m]
        half = [expu(h,dt/2) for h in edges]
        grouped = repeated(half+[expu(sum(hs),dt)]+half[::-1])
        bond_half = [expu(h,dt/2) for h in hs[:3]]
        local = repeated(half+bond_half+[expu(hs[3],dt)]+bond_half[::-1]+half[::-1])
        lie = repeated([expu(h,dt) for h in hs+edges[::-1]])
        print(k,"grouped / local palindrome / ordered errors",
              *(f"{np.linalg.norm(y-exact):.8f}" for y in [grouped,local,lie]),
              "grouped electric",f"{energy(grouped):.8f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    sec = {n:build(n) for n in range(9)}
    assert [b.shape[1] for st,b,p in sec.values()]==[3,4,34,40,95,40,34,4,3]
    counts = spin_networks()
    for n in range(9):
        bands = Counter()
        for (num,cost,pat),mult in counts.items():
            if num==n:
                bands[cost] += mult
        eigs = np.linalg.eigvalsh(sec[n][2][-2])
        assert np.max(abs(np.rint(eigs)-eigs)) < 1e-12
        assert bands == Counter(np.rint(eigs).astype(int))
    for n,labels in [(5,[(1,2,0,2),(0,2,1,2)]),(6,[(2,2,0,2),(0,2,2,2)])]:
        assert all(min(cost for (num,cost,pat) in counts if num==n and pat==ns)==4 for ns in labels)
    for n in (1,7):
        *hs, m, e, mag = sec[n][2]
        A = sum(hs)
        eye = np.eye(4)
        assert max(np.max(abs(x)) for x in [A@A-2*eye,m@m-eye,m@A+A@m,e-4*eye,mag-2*eye]) < 1e-13
    for flux in (0.,np.pi/3,np.pi):
        _,_,p = build(1,wrap_phase=np.exp(1j*flux))
        levels = evs(p,6.)[0]
        center = 24+2/6
        predicted = np.sort([center+sign*sqrt(1+np.cos((flux+2*np.pi*j)/4)**2)
                             for sign,j in product((1,-1),(0,1))])
        assert np.max(abs(levels-predicted))<3e-13
        print("External wrap phase, Nf=1 lowest",round(flux,6),round(float(levels[0]),9))
    for n in (1,4,5,6):
        print("Leading joint electric / mass sectors",n,low_joint(*sec[n]))
    for g2 in (.4,.8,1.5,3.,6.):
        vals = {n: evs(sec[n][2],g2) for n in (1,4,5,6)}
        e0 = vals[4][0][0]
        print(g2,*(f"{x:.6f}" for x in (e0,vals[4][0][1]-e0,vals[5][0][0]-e0,
                                    vals[6][0][0]-e0,vals[1][0][0])))
    for n,patterns in [(5,[(1,2,1,1),(1,1,1,2)]),(5,[(1,2,0,2),(0,2,1,2)]),
                       (6,[(1,2,1,2)]),(6,[(2,2,0,2),(0,2,2,2)])]:
        w,v = vals[n]
        print("Occupation probabilities at g^2=6",n,patterns,
              probability(*sec[n][:2],v[:,w<w[0]+1e-8],patterns))
    propagation(*sec[4])
