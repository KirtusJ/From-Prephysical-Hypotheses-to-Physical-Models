"""Follow-up predicates (fixed before first run); reuses the helper definitions of chal.py.
P15 Thm 3(c)/abstract 'static pi-fluxes': for each non-static one-bit flux kappa at t=5, is there
    a static flux kappa' (kappa'(s,y) independent of s) with the same own vertex law at every V
    (exact Laurent identity)? Count non-static fluxes with no static match.
P16 Thm 6 d=0: over ALL subspaces Z of F2^{plaquettes} at t=5 (every register partition) and
    all Z spanned by <=3 pair regions at t=6, count partitions with C(d)=0 for all d!=0 but
    C(0)!=0 (only the d=0 class decides), position and vertex versions.
Usage: python3 chal3.py (chal2.py failed: regions() not imported; run2 kept) <new result file>
"""
import sys
src = open(__file__.replace('chal3.py', 'chal.py')).read().split('# ================= P0')[0]
exec(src)
_full = open(__file__.replace('chal3.py', 'chal.py')).read()
exec(_full[_full.index('def regions'):_full.index('findings_d0 = []')])
import itertools

out('== P15 static flux matching, t=5')
t = 5; P = plaqs(t); basis = flux_basis_g(t)
def ownlaw_with_flux(m):
    g = g_for_flux([p for i, p in enumerate(P) if (m >> i) & 1], basis)
    own = {}
    for h in hists(t):
        ev = endv(h); n = visit(h, t); sg = sigma(h) * (-1) ** tag_of(g, h)
        d = own.setdefault(ev, {}); d[n] = d.get(n, 0) + sg
    return tuple(sorted((ev, tuple(sorted(sq(pl).items()))) for ev, pl in own.items()))
def is_static(m):
    seen = {}
    for i, (s, y) in enumerate(P): seen.setdefault(y, set()).add((m >> i) & 1)
    return all(len(v) == 1 for v in seen.values())
static_laws = {ownlaw_with_flux(m) for m in range(2 ** len(P)) if is_static(m)}
nonstatic = [m for m in range(2 ** len(P)) if not is_static(m)]
nomatch = [m for m in nonstatic if ownlaw_with_flux(m) not in static_laws]
out(f'non-static fluxes={len(nonstatic)} with no static flux giving same own vertex law at every V={len(nomatch)}')
if nomatch:
    m = nomatch[0]; out('example flux plaquettes', [p for i, p in enumerate(P) if (m >> i) & 1])

out('== P16 d=0 decisive partitions')
def all_subspaces(n):
    subs = {frozenset([0])}; frontier = [frozenset([0])]
    while frontier:
        new = []
        for S in frontier:
            for v in range(1, 2 ** n):
                if v not in S:
                    T = frozenset(S | {s ^ v for s in S})
                    if T not in subs: subs.add(T); new.append(T)
        frontier = new
    return subs
for t, mode in ((5, 'all'), (6, 'le3')):
    R = regions(t); z0 = zero_t(t)
    if mode == 'all': Zs = all_subspaces(len(plaqs(t)))
    else:
        masks = sorted(set(m for m, *_ in R if m)); Zs = set()
        for k in range(1, 4):
            for comb in itertools.combinations(masks, k): Zs.add(span(comb))
    for vertex in (False, True):
        dec = []; d0present = 0
        for Z in Zs:
            C = criterion_from_Z(Z, R, vertex)
            if any(d == z0 for (x, d) in C): d0present += 1
            if all(v == 0 for (x, d), v in C.items() if d != z0) and any(v for (x, d), v in C.items() if d == z0):
                dec.append(Z)
        out(f't={t} {mode} subspaces={len(Zs)} vertex={vertex} with a d=0 pair merged={d0present} d=0-decisive={len(dec)}')
OUT.close()
