"""Reconstruct Neon's 3 by 2 open matter-gauge ladder and matched static controls.

Site order is (0,0),(1,0),(2,0),(2,1),(1,1),(0,1).
Links are oriented east or north. Electric representatives are 0,+1,-1.
"""
from itertools import product
from collections import Counter

import numpy as np
from scipy.linalg import eigh, eigvalsh

XY = ((0,0),(1,0),(2,0),(2,1),(1,1),(0,1))
EDGES = ((0,1),(1,2),(5,4),(4,3),(0,5),(1,4),(2,3))
ETA = (1,1,1,1,1,-1,1)
BACKGROUND = np.array([(x+y)%2 for x,y in XY])
PARITY = 1-2*BACKGROUND
PLAQUETTES = ((0,5,2,4), (1,6,3,5))
NEUTRAL = (0,)*6
BOTTOM = (1,0,-1,0,0,0)
CORNER = (-1,0,0,1,0,0)
INCIDENCE = np.zeros((6,7),dtype=int)
for ell,(tail,head) in enumerate(EDGES):
    INCIDENCE[tail,ell]=1
    INCIDENCE[head,ell]=-1


def states(external):
    out=[]
    for flux in product(range(3),repeat=7):
        n=(INCIDENCE@flux-np.asarray(external)+BACKGROUND)%3
        if not np.any(n==2):
            out.append((tuple(n),flux))
    return out


def operators(external,eta=ETA):
    all_states=states(external)
    counts=Counter(sum(n) for n,_ in all_states)
    assert counts=={0:9,3:180,6:9}
    space=[(n,e) for n,e in all_states if sum(n)==3]
    idx={p:i for i,p in enumerate(space)}
    bit=np.asarray([n for n,e in space],int)
    e=np.asarray([f for n,f in space],int)
    e[e==2]=-1
    mass=bit @ PARITY
    electric=(e**2).sum(axis=1)
    defects=np.mean(bit!=BACKGROUND,axis=1)
    hop=np.zeros((len(space),len(space)))
    field=np.zeros_like(hop)
    adverse=0
    active=0
    for i,(n,f) in enumerate(space):
        for ell,(a,b) in enumerate(EDGES):
            if n[a]==n[b]:
                continue
            active+=1
            occ=list(n)
            occ[a],occ[b]=n[b],n[a]
            # A forward fermion move removes one unit of left-vertex charge.
            flux=list(f)
            flux[ell]=(flux[ell]+n[b]-n[a])%3
            j=idx[(tuple(occ),tuple(flux))]
            if (tuple(occ),f) not in idx:
                adverse+=1
            jw=(-1)**sum(n[min(a,b)+1:max(a,b)])
            hop[j,i]=-eta[ell]*jw
        for plaq in PLAQUETTES:
            for sign in (-1,1):
                flux=list(f)
                for ell,d in zip(plaq,(1,1,-1,-1)):
                    flux[ell]=(flux[ell]+sign*d)%3
                j=idx[(n,tuple(flux))]
                field[j,i]-=1
    assert np.array_equal(hop,hop.T) and np.array_equal(field,field.T)
    assert active==adverse==756
    return dict(mass=mass,electric=electric,n=bit,defects=defects,E=e,
                hop=hop,field=field,counts=counts)


def ground(ops,m,g2,b):
    h=np.diag(m*ops['mass']+g2/2*ops['electric'])+ops['hop']+b*ops['field']
    levels,vec=eigh(h,subset_by_index=[0,1])
    prob=vec[:,0]**2
    e=ops['E']
    n=ops['n']
    vals=dict(energy=levels[0],gap=levels[1]-levels[0],electric=prob@ops['electric'],
              bot=prob@e[:,:2].mean(axis=1),top=prob@e[:,2:4].mean(axis=1),
              bot2=prob@(e[:,:2]**2).mean(axis=1),top2=prob@(e[:,2:4]**2).mean(axis=1),
              defects=prob@ops['defects'],screen=prob@(n[:,0]*(1-n[:,3])),
              left=prob@n[:,0],right=prob@(1-n[:,3]))
    # The N=0 and N=6 Gauss sectors have no matter hops. They share a plaquette
    # spectrum up to the different allowed electric backgrounds; checked separately.
    return vals


def outer_energies(external,m,g2,b):
    all_states=states(external)
    answer=[]
    for target in (0,6):
        sub=[(n,e) for n,e in all_states if sum(n)==target]
        index={state:i for i,state in enumerate(sub)}
        matrix=np.diag([m*np.dot(n,PARITY)+g2/2*sum(i!=0 for i in e) for n,e in sub])
        for i,(n,e) in enumerate(sub):
            for p in PLAQUETTES:
                for s in (1,-1):
                    f=list(e)
                    for l,d in zip(p,(1,1,-1,-1)):
                        f[l]=(f[l]+s*d)%3
                    matrix[index[n,tuple(f)],i]-=b
        answer.append(float(eigvalsh(matrix,subset_by_index=[0,0])[0]))
    return answer


def line_control(length,ext,m,g2):
    """Half-filled open path with zero exterior flux and no independent loop."""
    background=np.arange(length)%2
    space=[n for n in product(range(2),repeat=length) if sum(n)==sum(background)]
    bit=np.asarray(space)
    def vacuum_or_charged(q):
        flux=np.cumsum(bit-background+q,axis=1)[:,:-1]%3
        flux[flux==2]=-1
        electric=(flux**2).sum(axis=1)
        h=np.diag(m*(bit@(1-2*background))+g2*electric/2)
        for i,n in enumerate(space):
            for x in range(length-1):
                if n[x]!=n[x+1]:
                    j=space.index(n[:x]+(n[x+1],n[x])+n[x+2:])
                    h[j,i]=-1
        E,v=eigh(h,subset_by_index=[0,0])
        p=v[:,0]**2
        return E[0],p@(bit[:,0]*(1-bit[:,-1])),p@electric
    vac,_,e0=vacuum_or_charged(np.zeros(length,int))
    en,s,e1=vacuum_or_charged(np.array(ext))
    return en-vac,s,e1-e0


def main():
    srcs={q:operators(q) for q in (NEUTRAL,BOTTOM,CORNER)}
    print("Gauss dimension 198 = 9 + 180 + 9; active undressed changes 756/756.")
    print("m g2 B V bottomE topE topE2 defect matched_topE matched_topE2 delta_topE delta_topE2 delta_defect")
    reported_bottom=((1.9165,.9515,.0001,.0214,.0582),
                     (1.6845,.7732,.0485,.1580,.0629),
                     (.7630,.3005,.0934,.4926,.0694))
    for b,reported in zip((0,.5,1.5),reported_bottom):
        m,g2=2.5,2
        z=ground(srcs[NEUTRAL],m,g2,b)
        r=ground(srcs[BOTTOM],m,g2,b)
        for q,v in ((NEUTRAL,z),(BOTTOM,r)):
            assert min(outer_energies(q,m,g2,b))>v["energy"]+1e-9
        assert np.allclose([r["energy"]-z["energy"],r["bot"],r["top"],r["top2"],r["defects"]],
                           reported,atol=.00005,rtol=0)
        print(m,g2,b,*[f"{v:.8f}" for v in (r["energy"]-z["energy"],r["bot"],
              r["top"],r["top2"],r["defects"],z["top"],z["top2"],r["top"]-z["top"],
              r["top2"]-z["top2"],r["defects"]-z["defects"])])
    print("m g2 B V Pscreen excess_E2 excess_H_E Pscreen0 PscreenExcess n_left hole_right gap")
    reported_diagonal=((2.1287,.00419,2.8521),(1.2615,.00420,2.7859),
                       (1.8420,.85585,.2038),(1.8513,.63339,.8339))
    settings=((2.5,1.5,0),(2.5,1.5,.5),(.5,2.5,0),(.5,2.5,.4))
    for (m,g2,b),reported in zip(settings,reported_diagonal):
        z=ground(srcs[NEUTRAL],m,g2,b)
        r=ground(srcs[CORNER],m,g2,b)
        for q,v in ((NEUTRAL,z),(CORNER,r)):
            assert min(outer_energies(q,m,g2,b))>v["energy"]+1e-9
        de=r["electric"]-z["electric"]
        assert abs(r["energy"]-z["energy"]-reported[0])<=.00005
        assert abs(r["screen"]-reported[1])<=.000005 and abs(de-reported[2])<=.00005
        print(m,g2,b,*[f"{v:.8f}" for v in (r["energy"]-z["energy"],r["screen"],
              de,g2*de/2,z["screen"],r["screen"]-z["screen"],r["left"],r["right"],r["gap"])])
    print("All seven full 198-state ground energies lie in N=3 for both source assignments per row.")
    print("Additional light diagonal rows: B V Pscreen Pscreen_excess")
    for b in (.05,.25):
        v=ground(srcs[CORNER],.5,2.5,b)
        z=ground(srcs[NEUTRAL],.5,2.5,b)
        print(b,v['energy']-z['energy'],v['screen'],v['screen']-z['screen'])
    print("Actual open-line controls: sites mass g2 V Pscreen excess_E2")
    for L,ext,m,g2 in ((3,(1,0,-1),2.5,2.),(4,(-1,0,0,1),2.5,1.5),
                        (4,(-1,0,0,1),.5,2.5)):
        print(L,m,g2,*line_control(L,ext,m,g2))
    print("Light diagonal b=.4 no frustrated hopping: V, Pscreen")
    signless=ground(operators(CORNER,(1,)*7),.5,2.5,.4)
    baseline=ground(operators(NEUTRAL,(1,)*7),.5,2.5,.4)
    print(signless["energy"]-baseline["energy"],signless["screen"])


if __name__=="__main__":
    main()
