"""cyclic_quarter.py OUT -- Director Z5, 5 Dec 2026 (prompted by the other director, PR 293 comment 7445811653).
Cyclic M-coin walk (as in extension.py E3) with V(1)=pi/2, V(-1)=0, other sites 0. Predicate fixed first: at t=M+2 the
position law equals B_t (max deviation < 1e-12) for M=1..8; control: at V=0 it does not (deviation > 1e-3)."""
import sys, os, json, math, cmath
from collections import defaultdict
out = sys.argv[1]; assert not os.path.exists(out)
def law(M, T, V):
    st = {(0, (1,) * M): 1 + 0j}
    for s in range(1, T + 1):
        k = (s - 1) % M; nx = defaultdict(complex)
        for (x, cs), A in st.items():
            for b in (1, -1):
                sg = -1 if (cs[k] == -1 and b == -1) else 1
                nx[(x + b, cs[:k] + (b,) + cs[k + 1:])] += sg * A * cmath.exp(-1j * V.get(x, 0))
        st = nx
    P = defaultdict(float)
    for (x, cs), A in st.items(): P[x] += abs(A) ** 2 / 2 ** T
    return max(abs(P[x] - math.comb(T, (x + T) // 2) / 2 ** T) for x in range(-T, T + 1, 2))
rec = {'quarter': {M: law(M, M + 2, {1: math.pi / 2}) for M in range(1, 9)},
       'zero': {M: law(M, M + 2, {}) for M in range(1, 9)}}
rec['pass'] = all(v < 1e-12 for v in rec['quarter'].values()) and all(v > 1e-3 for v in rec['zero'].values())
open(out, 'x').write(json.dumps(rec, indent=1) + '\n'); print(rec['pass'])
