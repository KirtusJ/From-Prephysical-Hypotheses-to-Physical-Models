"""Audit rounded time averages; no Hamiltonian or trajectories are assumed."""
from math import log
from itertools import product

rows = (
    # J, average probabilities (trivial, standard, sign), H, edge, multiplicity, total
    (0, (.1719,.7486,.0795), .6707,.5189,.7978,1.9874),
    (.4,(.1921,.7524,.0555), .6404,.5216,1.1833,2.3452),
    (.8,(.1915,.7521,.0564), .6483,.5213,1.4923,2.6618),
    (1.2,(.1782,.7454,.0764), .6769,.5166,1.5837,2.7772),
)
tol=.00005
for j,ps,h,edge,mult,total in rows:
    assert abs(sum(ps)-1)<1e-12
    assert abs(edge-ps[1]*log(2))<=tol*(1+log(2))
    assert abs(total-h-edge-mult)<=4*tol+1e-12
    # Unconstrained coordinate boxes include all normalized rounded triples.
    # Entropy terms have no interior stationary point in any of these tiny intervals.
    assert all(abs(p-1/2.718281828459)>tol for p in ps)
    ent=[-sum(p*log(p) for p in v) for v in
         product(*[(p-tol,p+tol) for p in ps])]
    info=-sum(p*log(p) for p in ps)-h
    print(f"J={j}: time-sector information {info:.5f}, conservative "
          f"rounding range [{min(ent)-h-tol:.5f},{max(ent)-h+tol:.5f}]")
# Standard-sector-only state: product or entangled multiplicity wave functions.
for rank in (1,2,24):
    eigenvalues=[1/(2*rank)]*(2*rank)
    S=-sum(v*log(v) for v in eigenvalues)
    assert abs(S-log(2)-log(rank))<1e-12
    print("fixed standard flux, multiplicity Schmidt rank",rank,"entropy",S)
