"""Complete charge-singlet sectors of the open S3 ladder, including source colors."""
from collections import Counter
from functools import lru_cache
from itertools import product

import numpy as np
from scipy.linalg import eigh

# r^k s^e has index k+3e.
def mul(a,b):
    return (a%3 + (-1)**(a//3)*(b%3))%3 + 3*((a//3+b//3)%2)


def inv(a):
    return a if a>=3 else (-a)%3


G=tuple(range(6))
TRANS=(3,4,5)
CHARS=((1,1,1),(1,-1,1),(2,0,-1))  # trivial, sign, standard; identity, trans., cycle
DIMS=(1,1,2)
LINKS=((0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5))
TREE=(0,1,4,5,6)   # ordered starting at root zero; all forward
SECTORS={"vac":(), "single2":((0,2),),"singleSign":((0,1),),
         "pair2":((0,2),(5,2)),"pairSign":((0,1),(5,1)),
         "baryon":((0,2),(2,2),(4,2))}


def cl(g):
    return 0 if g==0 else (1 if g>=3 else 2)


def character(r,g):
    return CHARS[r][cl(g)]


@lru_cache(None)
def rep(r,g):
    if r!=2:
        return np.array([[character(r,g)]],float)
    theta=2*np.pi*(g%3)/3
    c,s=np.cos(theta),np.sin(theta)
    rotation=np.array([[c,-s],[s,c]])
    return rotation@np.diag([1,(-1)**(g//3)])


def color(charges,frames):
    ans=np.ones((1,1))
    for v,r in charges:
        ans=np.kron(ans,rep(r,frames[v]))
    return ans


def canonical(link_values,tree,loops):
    frame=[0]*6
    for k in tree:
        a,b=LINKS[k]
        frame[b]=mul(frame[a],link_values[k])
    x,y=(mul(frame[LINKS[k][0]],mul(link_values[k],inv(frame[LINKS[k][1]]))) for k in loops)
    return 6*x+y,frame


def multiplicity(charges):
    total=sum((6,2,3)[cl(g)]**2*np.prod([character(r,g) for _,r in charges],dtype=int) for g in G)
    assert total%6==0
    return int(total//6)


def blocks(charges,tree=TREE,with_flux=False,with_seed=False):
    d=int(np.prod([DIMS[r] for _,r in charges],dtype=int))
    size=36*d
    electric=7*np.eye(size)
    magnetic=np.zeros(size)
    no_rot=np.empty(size)
    loops=tuple(k for k in range(7) if k not in tree)
    group_sum=np.zeros((size,size))
    for a,b in product(G,repeat=2):
        i=6*a+b
        col=slice(i*d,(i+1)*d)
        links=[0]*7
        links[loops[0]]=a
        links[loops[1]]=b
        hol=[mul(links[e0],mul(links[e1],mul(inv(links[e2]),inv(links[e3]))))
             for e0,e1,e2,e3 in ((0,5,2,4),(1,6,3,5))]
        magnetic[col]=4-sum(character(2,q) for q in hol)
        no_rot[col]=int(not any(cl(q)==2 for q in hol))
        for g in G:
            idx=6*mul(g,mul(a,inv(g)))+mul(g,mul(b,inv(g)))
            group_sum[idx*d:(idx+1)*d,col]+=color(charges,[g]*6)
        for k in range(7):
            for t in TRANS:
                shifted=links.copy()
                shifted[k]=mul(t,shifted[k])
                idx,frame=canonical(shifted,tree,loops)
                electric[idx*d:(idx+1)*d,col]-=color(charges,frame)/3
    P=group_sum/6
    assert np.max(np.abs(P@P-P))<2e-14
    assert np.max(np.abs(electric.T-electric))<2e-14
    assert np.max(np.abs(electric@P-P@electric))<2e-14
    assert np.max(np.abs(P*magnetic[:,None]-P*magnetic))<2e-14
    w,u=eigh(P)
    basis=u[:,w>.5]
    assert len(w[w>.5])==multiplicity(charges)
    a,b=basis.T@electric@basis,basis.T@(magnetic[:,None]*basis)
    if with_flux:
        return a,b,basis.T@(no_rot[:,None]*basis)
    if with_seed:
        # A tree-identity link basis ket leaves no free source-color index.
        # Its columns have amplitudes U_(i,c;m) in multiplicity x carrier.
        seeds=basis.reshape(36,d,len(a)).transpose(0,2,1).reshape(36,-1).T
        left,svals,_=np.linalg.svd(seeds,full_matrices=False)
        q=left[:,svals>1e-9]
        return np.kron(a,np.eye(d)),np.kron(b,np.eye(d)),q
    return a,b


def vertex_mult(labels):
    p=sum((1,3,2)[k]*np.prod([CHARS[r][k] for r in labels],dtype=int) for k in range(3))
    assert p%6==0
    return int(p//6)


@lru_cache(None)
def intertwiner(labels):
    return vertex_mult(labels)


def spin(charges,cost=(0,2,1)):
    insertion=dict(charges)
    levels=Counter()
    low=np.inf
    minimizers=[]
    for edge in product(range(3),repeat=7):
        mult=1
        for v in range(6):
            labels=sorted([insertion.get(v,0)]+[edge[k] for k,e in enumerate(LINKS) if v in e])
            mult*=intertwiner(tuple(labels))
            if not mult:
                break
        if mult:
            en=sum(cost[r] for r in edge)
            levels[en]+=mult
            if en<low:
                low=en
                minimizers=[]
            if en==low:
                minimizers.append((edge,mult))
    return levels,minimizers


def analyze():
    H={name:blocks(ch) for name,ch in SECTORS.items()}
    for name,ch in SECTORS.items():
        a,b=H[name]
        spec=eigh(a,eigvals_only=True)
        spin_spec,minim=spin(ch)
        # Fully fix a different tree. The second elementary plaquette now
        # involves both independent loops. This tests the source transport.
        a1,b1=blocks(ch,tree=(0,1,4,2,3))
        for u in (.5,2.,10.):
            assert np.max(abs(eigh(u*a+b/u,eigvals_only=True)-eigh(u*a1+b1/u,eigvals_only=True)))<2e-11
        assert np.max(np.abs(spec-np.rint(spec)))<1e-11
        assert Counter(np.rint(spec).astype(int))==spin_spec
        print(name,"singlet",len(a),"link isotypic",len(a)*int(np.prod([DIMS[r] for _,r in ch],dtype=int)),
              "electric minimum",min(spin_spec),"multiplicity",spin_spec[min(spin_spec)],
              "magnetic spectrum",dict(sorted(Counter(np.rint(eigh(b,eigvals_only=True)).astype(int)).items())))
        print("  minimal electric networks",minim)
    print("g2 single2 singleSign pair2 pairSign sign/standard baryon")
    for g2 in (.1,.5,1.,2.,4.,10.,50.):
        levels={n:eigh(g2*a+b/g2,eigvals_only=True,subset_by_index=[0,0])[0] for n,(a,b) in H.items()}
        E={n:v-levels["vac"] for n,v in levels.items()}
        print(g2,*[f"{x:.8f}" for x in (E["single2"],E["singleSign"],E["pair2"],E["pairSign"],E["pairSign"]/E["pair2"],E["baryon"])])
    sa,sb,no_cycle=blocks(SECTORS["singleSign"],with_flux=True)
    ba,bb=H["baryon"]
    _,y=eigh(ba,subset_by_index=[0,0])
    for u in (.2,.5,1.,10.):
        _,sg=eigh(u*sa+sb/u,subset_by_index=[0,0])
        _,bg=eigh(u*ba+bb/u,subset_by_index=[0,0])
        print("g2",u,"singleSign P(neither plaquette is a three-cycle)",float((sg.T@no_cycle@sg).item()),
              "baryon P(exact Y network)",float(abs((y.T@bg).item())**2))
    for name in ("pair2","pairSign"):
        spectrum,_=spin(SECTORS[name],cost=(0,1,1))
        assert min(spectrum)==3
        print("all-nonidentity electric generator:",name,"minimum cost 18/5")
    for name in ("single2","pair2","baryon"):
        for tree in (TREE,(0,1,4,2,3)):
            a,b,q=blocks(SECTORS[name],tree,with_seed=True)
            u=.5
            c=u*a+b/u
            restricted=q.T@c@q
            vac=eigh(u*H["vac"][0]+H["vac"][1]/u,eigvals_only=True,subset_by_index=[0,0])[0]
            print(name,"tree",tree,"seed rank",q.shape[1],"u=.5 seed gap",
                  float(eigh(restricted,eigvals_only=True,subset_by_index=[0,0])[0]-vac),
                  "||offblock H||",float(np.linalg.norm(c@q-q@restricted,2)))


if __name__=="__main__":
    analyze()
