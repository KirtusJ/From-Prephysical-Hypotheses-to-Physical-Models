"""Replay Chen et al., arXiv:2606.26910v3, SI Table S1 (standard library)."""

import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import comb, fsum, log2, sqrt
import re
from tarfile import open as open_tar


if not __debug__:
    raise SystemExit("Run without -O or -OO.")

# Outcome Q1,Q2,Q3,Q4. For each power: phases 0, pi/4, pi/2, 3pi/4, then Z.
TABLE = """++++ 23 0 25 4 162 30 3 41 2 227
+++- 0 37 1 25 2 4 47 2 53 4
++-+ 0 28 3 30 2 0 43 2 64 8
++-- 25 1 27 0 0 31 5 51 3 0
+-++ 1 41 0 47 3 6 48 10 82 10
+-+- 32 0 42 0 1 44 1 59 5 2
+--+ 49 7 53 3 1 45 8 68 6 7
+--- 3 43 2 44 1 3 39 6 76 1
-+++ 2 23 1 20 0 3 25 7 29 5
-++- 24 1 16 1 0 26 3 31 1 6
-+-+ 19 0 23 0 0 29 0 43 7 6
-+-- 0 26 1 19 0 1 32 1 50 2
--++ 20 0 29 0 0 28 1 40 3 0
--+- 3 28 1 28 0 2 29 4 45 6
---+ 1 37 2 39 0 5 43 1 61 3
---- 37 2 36 3 140 27 3 41 11 200"""


def check_original(path, counts):
    # Never extract files to disk or execute any content from the archive.
    with open_tar(path) as archive:
        tex = archive.extractfile("SI.tex").read()
    if sha256(tex).hexdigest() != "2c29629aef41a64d3cb04b9c3e86852396e758bcc6a35f795eb66aa7394a86e8":
        raise ValueError("SI.tex differs from the checked arXiv:2606.26910v3 file")
    table = tex.decode().split(r"\label{tab:raw-ghz-coincidence}", 1)[1].split(r"\end{tabular}", 1)[0]
    pattern = r"\\texttt\{([+\-]{4})\}((?:\s*&\s*\d+){10})\s*\\\\"
    extracted = {s: list(map(int, re.findall(r"\d+", v))) for s, v in re.findall(pattern, table)}
    if extracted != counts:
        raise ValueError("Table S1 differs from the transcription")


def entropy(ns):
    total = sum(ns)
    return -sum(n / total * log2(n / total) for n in ns if n)


def fragment_ceiling(population, lost):
    plus, minus = Counter(), Counter()
    for s, n in population.items():
        group = plus if s[0] == "+" else minus
        group[tuple(s[j] for j in lost)] += n
    return 2 * fsum(sqrt(plus[x] * minus[x]) for x in plus.keys() | minus.keys()) / sum(population.values())


def cp_upper(k, n, alpha):
    """One-sided exact binomial endpoint: Pr_u(X <= k) = alpha."""
    if k == n:
        return 1.0
    lo, hi = 0.0, 1.0
    for _ in range(65):
        mid = (lo + hi) / 2
        cdf = fsum(comb(n, j) * mid**j * (1-mid)**(n-j) for j in range(k + 1))
        if cdf > alpha:
            lo = mid
        else:
            hi = mid
    return hi


def check_power(counts, start):
    totals = [sum(row[start + k] for row in counts.values()) for k in range(5)]
    parities = [Fraction(sum((-1)**s.count("-") * row[start+k] for s, row in counts.items()), totals[k])
                for k in range(4)]
    coherence = sum((-1)**k * mk for k, mk in enumerate(parities)) / 4
    coh_se = sqrt(sum((1 - mk**2) / n for mk, n in zip(parities, totals))) / 4
    pop = {s: row[start+4] for s, row in counts.items()}
    n = totals[4]
    aligned = Fraction(pop["++++"] + pop["----"], n)
    fid = (aligned + coherence) / 2
    fid_se = sqrt(aligned * (1-aligned)/n + coh_se**2) / 2
    assert totals == ([239, 274, 262, 263, 312] if start == 0 else [284, 330, 407, 498, 487])
    assert round(float(coherence), 8) == (0.91710159 if start == 0 else 0.84268969)
    assert (Fraction(pop["++++"] * pop["----"], n*n) >= (coherence/2)**2)
    print("Fourfold totals (four phases, Z):", totals)
    print("Equatorial parities:", [round(float(m), 8) for m in parities])
    print(f"P {float(aligned):.8f}; C {float(coherence):.8f} ± {coh_se:.8f}; "
          f"F {float(fid):.8f} ± {fid_se:.8f}; lower T to a Z-dephased state {float(coherence/2):.8f}")
    pointer = [sum(k for s, k in pop.items() if s[0] == value) for value in "+-"]
    gains = []
    print("Q1 pointer counts:", pointer)
    decoders = []
    for j in (1, 2, 3):
        joint = Counter()
        marker = Counter()
        for s, k in pop.items():
            joint[s[0],s[j]] += k
            marker[s[j]] += k
        agreement = joint["+","+"] + joint["-","-"]
        mi = entropy(pointer) + entropy(marker.values()) - entropy(joint.values())
        print(f"Q{j+1} matched {agreement}/{n}; empirical MI {mi:.8f} bits")
        gains.append(agreement)
        decoders.append((f"Q{j+1}", n-agreement))
    majority_errors = sum(k for s, k in pop.items() if s[1:].count(s[0]) < 2)
    decoders.append(("majority", majority_errors))
    assert gains == ([306, 308, 308] if start == 0 else [448, 454, 466])
    assert majority_errors == (3 if start == 0 else 27)
    print(f"Majority matched {n-majority_errors}/{n}")
    for size in range(4):
        for lost in combinations((1, 2, 3), size):
            label = "".join(str(j+1) for j in lost) or "none"
            print(f"Lost {label}: empirical upper {fragment_ceiling(pop,lost):.8f}")
    for name, errors in decoders:
        u = cp_upper(errors, n, .05/8)
        bound = 1.0 if u >= .5 else 2*sqrt(u*(1-u))
        print(f"Fixed {name}: {errors}/{n} errors; upper e {u:.8f}, upper phase contrast {bound:.8f}")
        if name == "majority":
            assert round(bound, 8) == (0.36149050 if start == 0 else 0.56290557)
    # Single equatorial marginals of the diagonal-plus-corner model are all fair.
    marginals = []
    for k in range(4):
        for j in range(4):
            plus = sum(row[start+k] for s, row in counts.items() if s[j] == "+")
            m = min(plus, totals[k]-plus)
            prob = min(1.0, 2 * sum(comb(totals[k], a) for a in range(m+1)) / 2**totals[k])
            marginals.append((prob, k, j+1, plus, totals[k]))
    prob, k, j, plus, total = min(marginals)
    print(f"Most imbalanced among 16 single equatorial marginals: setting {k}*pi/4, "
          f"Q{j} + {plus}/{total}; exact fair-binomial p {prob:.8g}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", help="optional copy of the pinned arXiv v3 source tar")
    args = parser.parse_args()
    counts = {s: list(map(int, v)) for s, *v in (line.split() for line in TABLE.splitlines())}
    if args.source:
        check_original(args.source, counts)
    for label, start in [("0.012", 0), ("0.026", 5)]:
        print("EPR pair-generation probability", label)
        check_power(counts, start)


if __name__ == "__main__":
    main()
