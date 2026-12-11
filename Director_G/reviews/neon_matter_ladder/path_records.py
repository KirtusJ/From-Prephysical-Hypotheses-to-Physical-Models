"""Probabilities of whole, sharply specified oriented paths at the bottom sources."""
import numpy as np
from scipy.linalg import eigh
from static_ladder import BACKGROUND, BOTTOM, EDGES, INCIDENCE, operators, states


def simple_paths(vertex, end, prefix=()):
    visited=prefix+(vertex,)
    if vertex==end:
        yield visited
        return
    for a,b in EDGES:
        if vertex not in (a,b):
            continue
        other=b if vertex==a else a
        if other not in visited:
            yield from simple_paths(other,end,visited)


def flux_residues(path):
    flux=np.zeros(len(EDGES),int)
    for v,w in zip(path,path[1:]):
        if (v,w) in EDGES:
            flux[EDGES.index((v,w))]=1
        else:
            flux[EDGES.index((w,v))]=-1
    assert tuple((INCIDENCE@flux)%3)==tuple(np.array(BOTTOM)%3)
    return tuple(flux%3)


def main():
    ops=operators(BOTTOM)
    basis=[key for key in states(BOTTOM) if sum(key[0])==3]
    paths=sorted(simple_paths(0,2),key=lambda p:(len(p),p))
    assert len(paths)==4 and [len(p) for p in paths]==[3,5,5,5]
    reference=tuple(BACKGROUND)
    columns=[basis.index((reference,flux_residues(p))) for p in paths]
    assert len(set(columns))==4
    print("Sites are in snake order. Path vertices and signed electric fields on seven links:")
    for path,c in zip(paths,columns):
        print("-".join(map(str,path)),*(int(v) for v in ops["E"][c]))
    print("b direct detour1 detour2 detour3 sum_detours any_pure_string p_Dirac_matter mixed_or_other")
    for b in (0,.5,1.5):
        h=np.diag(2.5*ops["mass"]+ops["electric"])+ops["hop"]+b*ops["field"]
        energy,v=eigh(h,subset_by_index=[0,0])
        prob=v[:,0]**2
        assert abs(prob.sum()-1)<1e-12
        weights=prob[columns]
        p_background=prob@np.all(ops["n"]==BACKGROUND,axis=1)
        print(b,*[f"{x:.10f}" for x in (*weights,sum(weights[1:]),sum(weights),p_background,1-sum(weights))])
        contributions=weights*((ops["E"][columns,2:4]**2).mean(axis=1))
        print("  sum pure-path contribution to charged rail-mean E²:",f"{sum(contributions):.10f}")


if __name__=="__main__":
    main()
