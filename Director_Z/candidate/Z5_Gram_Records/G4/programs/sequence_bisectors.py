"""Check of G6's statement (PR 321, 7629635761): with gates H, S = diag(1,i), T8 = diag(1, e^{i pi/4}), each a class
step on two vertices (up to the factor sqrt2 for H), sequences W give W^dag Z W equal to each of Renou et al.'s six
Charlie observables (P +- Q)/sqrt2, PQ in {ZX, ZY, XY}, and Alice's X, Y, Z. Director Z6, 11 Dec 2026. Exact (sympy).
Predicates (before the first run):
 G1  for each of the 9 target observables some word in {H, S, T8} of length <= 6 gives it exactly; the shortest word is printed.
 G2  control, forced: no word of length <= 6 gives (Z + X + Y)/sqrt3 (that would need irrational direction cosines 1/sqrt3,
     not reachable with H, S, T8 at this length; checked, not assumed: it FAILS if one is found).
 G3  each gate is a class step: sqrt(deg) * gate has unit-modulus-or-zero entries and gate^dag gate = I.
"""
import sys, itertools, sympy as sp
r2=sp.sqrt(2)
H=sp.Matrix([[1,1],[1,-1]])/r2; S=sp.diag(1,sp.I); T8=sp.diag(1,sp.exp(sp.I*sp.pi/4))
X=sp.Matrix([[0,1],[1,0]]); Y=sp.Matrix([[0,-sp.I],[sp.I,0]]); Z=sp.diag(1,-1)
gates={'H':(H,2),'S':(S,1),'T':(T8,1)}
def ec(M): return M.applyfunc(lambda e: sp.nsimplify(sp.expand_complex(e)))
g3=all(all(sp.nsimplify(sp.Abs(sp.expand_complex(sp.sqrt(d)*e))) in (0,1) for e in G) and ec(G.H*G)==sp.eye(2) for G,d in gates.values())
targets={'X':X,'Y':Y,'Z':Z,'D_zx':(Z+X)/r2,'E_zx':(Z-X)/r2,'D_zy':(Z+Y)/r2,'E_zy':(Z-Y)/r2,'D_xy':(X+Y)/r2,'E_xy':(X-Y)/r2}
targets={k:ec(v) for k,v in targets.items()}
ctrl=ec((Z+X+Y)/sp.sqrt(3))
found={}; ctrl_hit=None
seen={}
for L in range(0,7):
    for word in itertools.product('HST',repeat=L):
        W=sp.eye(2)
        for c in word: W=W*gates[c][0]
        O=ec(W.H*Z*W); key=tuple(O)
        if key in seen: continue
        seen[key]=''.join(word)
        for k,v in targets.items():
            if k not in found and O==v: found[k]=''.join(word) or '(empty)'
        if O==ctrl: ctrl_hit=''.join(word)
f=open(sys.argv[1],'x')
for k in targets: f.write(f"{k}: {found.get(k,'NOT FOUND')}\n")
f.write(f"distinct observables reached: {len(seen)}\n")
for n,o in (("G1",len(found)==9),("G2",ctrl_hit is None),("G3",g3)): f.write(f"{n} {'PASS' if o else 'FAIL'}\n")
f.close(); print(open(sys.argv[1]).read())
