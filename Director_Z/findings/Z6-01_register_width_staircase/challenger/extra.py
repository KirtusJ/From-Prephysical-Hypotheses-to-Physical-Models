"""Extra checks. Usage: python3 extra.py TMAX_COUNT NODECAP OUTFILE
PREDICATES fixed before the run:
 E1 (scope of Cor 1 lower bound) For ARBITRARY tag functions (not XOR/flux), full separation needs exactly
    ceil(log2(max end-vertex class size)) bits. Report this against t-2 for t=2..TMAX_COUNT.
    Prediction to test: it equals t-2 for some small t and is SMALLER than t-2 for larger t (so the
    bound t-2 depends on the flux/linearity hypothesis of the Setting, not on counting).
 E2 Exhaustive backtracking over ALL linear kappa: F_2^P -> F_2^(t-3) at t=6 and t=7 (plaquettes in
    (s,y) order, prune when a realised enclosed set with all members assigned maps to 0):
    no fully separating kappa exists. Node cap NODECAP; if hit, report NOT COMPLETED.
"""
import sys, os, itertools, math
TM, CAP, OUT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
if os.path.exists(OUT): sys.exit("refuse to overwrite")
out = open(OUT, "x")
def P(*a):
    s = " ".join(str(x) for x in a); print(s); out.write(s + "\n"); out.flush()
P("argv:", " ".join(sys.argv))
for t in range(2, TM + 1):
    cl = {}
    for a in itertools.product((1, -1), repeat=t): cl[(sum(a), a[-1])] = cl.get((sum(a), a[-1]), 0) + 1
    mx = max(cl.values()); need = math.ceil(math.log2(mx)) if mx > 1 else 0
    P(f"E1 t={t} max class={mx} bits needed by arbitrary tags={need} t-2={t-2} {'EQUAL' if need==t-2 else 'SMALLER' if need<t-2 else 'LARGER'}")
sys.setrecursionlimit(10000)
for t in (6, 7):
    PL = [(s, y) for s in range(1, t - 1) for y in range(-(s - 1), s, 2)]; idx = {p: i for i, p in enumerate(PL)}; n = len(PL)
    H = list(itertools.product((1, -1), repeat=t)); R = set()
    X = [[0] + list(itertools.accumulate(a)) for a in H]
    for i in range(len(H)):
        for j in range(i + 1, len(H)):
            if X[i][t] != X[j][t] or H[i][-1] != H[j][-1]: continue
            m = 0
            for s in range(1, t - 1):
                lo, hi = sorted((X[i][s], X[j][s]))
                for y in range(lo + 1, hi, 2): m |= 1 << idx[(s, y)]
            R.add(m)
    bymax = [[] for _ in range(n)]
    for m in R: bymax[m.bit_length() - 1].append(m)
    for b in (t - 3, t - 2):
        nodes = 0; found = None; capped = False
        kappa = [0] * n
        def rec(i):
            global nodes, found, capped
            if found or capped: return
            if i == n: found = list(kappa); return
            for v in range(1 << b):
                nodes += 1
                if nodes > CAP: capped = True; return
                kappa[i] = v; ok = True
                for m in bymax[i]:
                    r = 0; mm = m
                    while mm:
                        lb = mm & -mm; r ^= kappa[lb.bit_length() - 1]; mm ^= lb
                    if r == 0: ok = False; break
                if ok: rec(i + 1)
                if found or capped: return
        rec(0)
        P(f"E2 t={t} |P|={n} |R|={len(R)} width b={b}: fully separating kappa found={found is not None} nodes={nodes} {'NOT COMPLETED (cap)' if capped else 'search complete' if found is None else 'stopped at first witness'}")
out.close()
