"""Follow-up 4: single z3 query, fixed before the run: is there a b-bit flux map passing law LAW at horizon T?
Predicate J1 (t=8 upper side of the inequality): horizon 9, law V, b=6 is sat (with w_P(8)=5 from followup run 2 and
b=4 unsat at horizon 9, this gives 5 <= w_V(9) <= 6 = w_P(8)+1). A sat model is re-verified WITHOUT z3 by evaluating
every key on the returned matrix. Usage: python3 followup4.py OUTFILE T LAW b TLIM
"""
import sys, itertools, time, z3
OUT = open(sys.argv[1], 'x'); T, law, b, TLIM = int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.write(s+"\n"); OUT.flush()
say("command: python3", " ".join(sys.argv))
def plaq(T): return [(s, y) for s in range(1, T-1) for y in range(-(s-1), s) if (y-s+1) % 2 == 0]
def path(h):
    xs = [0]
    for a in h: xs.append(xs[-1]+a)
    return xs
def sgn(h):
    N = sum(1 for i in range(len(h)) if (h[i-1] if i else 1) == -1 and h[i] == -1); return -1 if N % 2 else 1
def vis(h):
    n = {}
    for x in path(h)[:-1]: n[x] = n.get(x, 0)+1
    return n
def dcl(n1, n2):
    d = {k: n1.get(k, 0)-n2.get(k, 0) for k in set(n1) | set(n2)}
    p = tuple(sorted((k, v) for k, v in d.items() if v)); m = tuple((k, -v) for k, v in p); return min(p, m)
PL = plaq(T); g = {}; tab = {}
for h in itertools.product((1, -1), repeat=T): g.setdefault((path(h)[-1], h[-1]), []).append(h)
for v, hs in g.items():
    for h, k in itertools.combinations(hs, 2):
        xh, xg = path(h), path(k)
        E = frozenset(i for i, (s, y) in enumerate(PL) if min(xh[s], xg[s]) < y < max(xh[s], xg[s]))
        d = tab.setdefault((v if law == 'V' else v[0], dcl(vis(h), vis(k))), {}); d[E] = d.get(E, 0)+sgn(h)*sgn(k)
s = z3.Solver(); s.set("timeout", TLIM*1000)
K = [[z3.Bool(f"k_{i}_{j}") for j in range(len(PL))] for i in range(b)]; mc = {}
def merged(E):
    if E not in mc:
        bits = []
        for i in range(b):
            x = z3.BoolVal(False)
            for j in E: x = z3.Xor(x, K[i][j])
            bits.append(z3.Not(x))
        mc[E] = z3.And(bits) if bits else z3.BoolVal(True)
    return mc[E]
for d in tab.values(): s.add(z3.Sum([z3.If(merged(E), c, 0) for E, c in d.items() if c]) == 0)
t1 = time.time(); r = str(s.check()); say(f"horizon {T} law {law} b={b}: {r} in {time.time()-t1:.1f}s; keys {len(tab)}, |P|={len(PL)}")
if r == 'sat':
    m = s.model(); M = [[1 if z3.is_true(m.eval(K[i][j], model_completion=True)) else 0 for j in range(len(PL))] for i in range(b)]
    def mg(E): return all(sum(M[i][j] for j in E) % 2 == 0 for i in range(b))
    bad = sum(1 for d in tab.values() if sum(c for E, c in d.items() if mg(E)) != 0)
    nm = sum(1 for d in tab.values() for E in d if mg(E))
    say(f"model re-verified without z3: keys violated {bad} of {len(tab)}; merged (key, enclosed set) entries {nm}; matrix rows {M}")
    sys.exit(0 if bad == 0 else 1)
sys.exit(2)
