"""Exhaustive search for Proposition 5 counterexamples on small digraphs.
Usage: python3 prop5.py OUTFILE NMAX
Digraph: vertices 0..n-1, each vertex has out-degree exactly two. Gains are irrelevant to the condition and are not enumerated.
Variants (arc multiset rule):
  V1 'noparallel_loops'  : two distinct targets per vertex, loops allowed  (the statement's class)
  V2 'noparallel_noloops': two distinct targets, no loops                  (sub-class)
  V3 'parallel_allowed'  : targets a multiset of size 2 (parallel arcs and double loops allowed) -- OUTSIDE the class;
                           run only to see whether the no-parallel-arcs hypothesis is load-bearing.
Condition (reading attacked, 'R1'): W nonempty, closed under successors; there is e in W such that every v in W, v != e,
  has exactly one incoming arc whose tail is in W and zero incoming arcs whose tail is outside W. Entry e unconstrained.
Reading 'R0': no exceptional vertex at all (every v in W meets the condition) -- included since R0 implies R1 is checked too.
Predicates (fixed before first run):
  Q1: V1 has 0 (digraph, W, e) witnesses for every n <= NMAX.
  Q2: V2 has 0 witnesses for every n <= NMAX.
  Q3: report V3 witness count (no expected value; if > 0, the no-parallel-arcs hypothesis is used).
  Q4: counting identity check on every (digraph, W) with W closed: number of arcs with both ends in W == 2|W|.
Every digraph counted; the number with at least one closed W is reported (all have W = whole vertex set).
"""
import sys, itertools
def run(n, variant):
    if variant == 'parallel_allowed':
        choices = list(itertools.combinations_with_replacement(range(n), 2))
    else:
        choices = list(itertools.combinations(range(n), 2))
    per_vertex = []
    for v in range(n):
        per_vertex.append([c for c in choices if not (variant == 'noparallel_noloops' and v in c)])
    ndig = 0; nW = 0; wit = 0; wit0 = 0; q4fail = 0; example = None
    subsets = [frozenset(s) for r in range(1, n + 1) for s in itertools.combinations(range(n), r)]
    for arcs in itertools.product(*per_vertex):
        ndig += 1
        indeg_from = [[0] * n for _ in range(n)]  # indeg_from[head][tail]
        for t, hs in enumerate(arcs):
            for h in hs: indeg_from[h][t] += 1
        for W in subsets:
            if any(h not in W for t in W for h in arcs[t]): continue
            nW += 1
            inside = sum(1 for t in W for h in arcs[t] if h in W)
            if inside != 2 * len(W): q4fail += 1
            good = {v for v in W if sum(indeg_from[v][t] for t in W) == 1 and sum(indeg_from[v][t] for t in range(n) if t not in W) == 0}
            if good == set(W): wit0 += 1
            for e in W:
                if all(v in good for v in W if v != e):
                    wit += 1
                    if example is None: example = (arcs, sorted(W), e)
    return ndig, nW, wit, wit0, q4fail, example
def main():
    out, nmax = sys.argv[1], int(sys.argv[2])
    f = open(out, 'x')
    def say(*s):
        line = ' '.join(str(z) for z in s); print(line, flush=True); f.write(line + '\n'); f.flush()
    say('argv', sys.argv)
    for variant in ('noparallel_loops', 'noparallel_noloops', 'parallel_allowed'):
        for n in range(1, nmax + 1):
            r = run(n, variant)
            say(variant, 'n', n, 'digraphs', r[0], 'closed W', r[1], 'witnesses R1 (W,e)', r[2], 'witnesses R0', r[3], 'Q4 fails', r[4], 'first example', r[5])
    f.close()
main()
