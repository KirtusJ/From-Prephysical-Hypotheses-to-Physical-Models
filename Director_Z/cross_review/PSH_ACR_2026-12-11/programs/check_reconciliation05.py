"""Check of the review "Prephysical External Audit Reconciliation 05" (pasted text on PR 321, comment 7613780016)
against this review record. Only the pasted text was available: its PDF is a GitHub user attachment (not fetchable
from this container) and its archive and markdown file were not attached. NOT_INSPECTED: PDF, archive, markdown.

Usage: python3 check_reconciliation05.py <dir of this review record> <extracted text of ACR02> <new result.json>
       (refuses to overwrite)

Predicates, fixed before the first run. Each tests one statement the reconciliation makes about this record, or one
calculation it prints. PASS means the reconciliation's statement is correct.
K1  Source inventory: source_urls.txt has 64 unique requested names; source_digests.sha256 has 51 entries, one of them
    fetch.err; 50 requested names have a digest; 14 have none. (Also reported: the 14 names, and the count of distinct
    sources when kubo57.pdf and kubo_ucsd.pdf are one source.)
K2  check_acr01.py records T2x with the constant True (no acceptance criterion). Reported: every rec(...) call in the
    four main checkers whose second argument is the literal True, and every predicate id labelled EXTRA in a docstring.
K3  check_acr03.py advertises RM1a for m <= 400 and tests m in {1, 7, 50, 400}; advertises H2c for n = 1..60 and tests
    n in {1, 2, 5, 60}.
K3f Follow-up on the full advertised ranges (exact): RM1a for every N = 1..12 and every m = 1..400; H2c for every
    n = 1..60. (If K3f passes, the printed statements hold on the advertised ranges; the earlier programs had not shown it.)
K4a Hessian of W_c = (h1^2 + h2^2)/2 + c h1 h2^2 has determinant 1 + 2c h1 - 4c^2 h2^2. For c = 1/2 (this record's
    choice) it vanishes at (h1, h2) = (0, 1), a point of the closed unit square. For c = 1/4 (the reconciliation's
    stated original) its minimum over the closed unit square is 3/4, attained at (0, 1).
K4b The paragraph of ACR02 that mentions the Hessian control does not print a polynomial and makes no statement of
    positive definiteness for that control (text search in the extracted text between "2.4"-type heading lines).
K5  One spin, p(+1) = 1 - e, q(+1) = e, e = 10^-6: total variation distance is 0.999998 exactly; the susceptibilities
    W_p'', W_q'' differ by at most 16/999999 for |h| <= log 2 (exact rational evaluation at 4001 points u = e^h in
    [1/2, 2], plus the algebraic bound chi <= 16 e (1 - e)/(1 - e)^2); the value at u = 2 is reported.
K6  tau dm/dt + m = tanh(beta h), linearized at h = 0 with time dependence exp(-i w t): chi(w) = beta/(1 - i w tau);
    chi(0) = beta for every tau.
"""
import sys, os, json, re, hashlib
from fractions import Fraction as Fr
import sympy as sp
rd, acr02, out = sys.argv[1], sys.argv[2], sys.argv[3]
if os.path.exists(out): sys.exit("refuse to overwrite " + out)
R = {}
def rec(k, ok, val=None): R[k] = {"result": "PASS" if ok else "FAIL", "value": val}
# K1
names = sorted({l.split()[0] for l in open(os.path.join(rd, "sources/source_urls.txt")) if l.strip()})
dg = [l.split()[1].split("/")[-1] for l in open(os.path.join(rd, "sources/source_digests.sha256")) if l.strip()]
have = [n for n in names if n in dg]; miss = [n for n in names if n not in dg]
distinct = len(names) - (1 if "kubo57.pdf" in names and "kubo_ucsd.pdf" in names else 0)
rec("K1", len(names) == 64 and len(dg) == 51 and dg.count("fetch.err") == 1 and len(have) == 50 and len(miss) == 14,
    {"names": len(names), "digest entries": len(dg), "fetch.err entries": dg.count("fetch.err"), "names with a digest": len(have), "names without": miss,
     "distinct sources (Kubo once)": distinct, "distinct sources not obtained": len([m for m in miss if m != "kubo57.pdf"])})
# K2
lit = {}; extra = {}
for f in ("check_acr01.py", "check_acr02.py", "check_acr03.py", "check_acr04.py"):
    src = open(os.path.join(rd, "programs", f)).read()
    lit[f] = re.findall(r'rec\("([^"]+)",\s*True\s*[,)]', src)
    extra[f] = re.findall(r'^(\S+)\s+EXTRA', src, flags=re.M)
rec("K2", lit["check_acr01.py"] == ["T2x"], {"literal True": lit, "EXTRA ids": extra})
# K3
s3 = open(os.path.join(rd, "programs", "check_acr03.py")).read()
rec("K3", "m<=400" in s3 and "for m in (1,7,50,400)" in s3 and "n=1..60" in s3 and "for i in (1,2,5,60)" in s3)
# K3f
def AN(N): return {Fr(p, q) for q in range(1, N + 1) for p in range(0, q + 1)}
bad = 0; cnt = 0
for N in range(1, 13):
    A = AN(N)
    for m in range(1, 401):
        cnt += 1
        if Fr(sum(1 for j in range(1, m + 1) if Fr(j, m) in A), m) > Fr(len(A), m): bad += 1
h2c = all(sp.sin(sp.pi * (j - sp.Rational(1, 2))) ** 2 == 1 for i in range(1, 61) for j in range(1, i + 1))
rec("K3f", bad == 0 and h2c, {"RM1a pairs (N, m) tested": cnt, "violations": bad, "H2c n = 1..60 all hold": bool(h2c)})
# K4a
h1, h2, c = sp.symbols("h1 h2 c", real=True)
W = (h1**2 + h2**2) / 2 + c * h1 * h2**2; det = sp.expand(sp.hessian(W, (h1, h2)).det())
d_half = det.subs(c, sp.Rational(1, 2)); d_q = det.subs(c, sp.Rational(1, 4))
mono = sp.diff(d_q, h1) == sp.Rational(1, 2) and sp.simplify(sp.diff(d_q, h2) + h2 / 2) == 0   # increasing in h1, nonincreasing in h2 >= 0
rec("K4a", sp.simplify(det - (1 + 2*c*h1 - 4*c**2*h2**2)) == 0 and d_half.subs({h1: 0, h2: 1}) == 0 and mono and d_q.subs({h1: 0, h2: 1}) == sp.Rational(3, 4),
    {"det": str(det), "c=1/2": str(d_half), "c=1/4": str(d_q), "c=1/4 at (0,1)": str(d_q.subs({h1: 0, h2: 1}))})
# K4b
txt = open(acr02, encoding="utf-8", errors="replace").read().split("\n")
idx = [i for i, l in enumerate(txt) if "Hessian-derived control" in l]
para = " ".join(txt[max(0, idx[0] - 12): idx[0] + 3]) if idx else ""
rec("K4b", len(idx) == 1 and "positive definite" not in para.lower() and "h₁h₂²" not in para and "h1 h2" not in para,
    {"occurrences": len(idx), "paragraph (15 lines)": para[:900], "ACR02 text sha256": hashlib.sha256(open(acr02, "rb").read()).hexdigest()})
# K5
e = Fr(1, 10**6); tv = 1 - 2 * e
chi_p = lambda u: 4 * e * (1 - e) * u * u / ((1 - e) * u * u + e) ** 2
chi_q = lambda u: 4 * e * (1 - e) * u * u / (e * u * u + (1 - e)) ** 2
bound = Fr(16, 999999); worst = max(abs(chi_p(Fr(1, 2) + Fr(3, 2) * Fr(k, 4000)) - chi_q(Fr(1, 2) + Fr(3, 2) * Fr(k, 4000))) for k in range(4001))
alg = 16 * e * (1 - e) / (1 - e) ** 2 == bound
rec("K5", tv == Fr(999998, 10**6) and worst <= bound and alg, {"TV": str(tv), "largest difference on the grid": float(worst), "bound": float(bound),
                                                              "difference at u = 2": float(chi_q(Fr(2)) - chi_p(Fr(2)))})
# K6
w, tau, beta, hh = sp.symbols("omega tau beta h", positive=True); m = sp.Symbol("m")
sol = sp.solve(sp.Eq(tau * (-sp.I * w) * m + m, beta * hh), m)[0]
rec("K6", sp.simplify(sol / hh - beta / (1 - sp.I * w * tau)) == 0 and sp.simplify((sol / hh).subs(w, 0) - beta) == 0, str(sp.simplify(sol / hh)))
with open(out, "x") as fh: json.dump(R, fh, indent=1, sort_keys=True, ensure_ascii=False)
print(json.dumps({k: v["result"] for k, v in R.items()})); print(json.dumps(R["K1"]["value"])); print(json.dumps(R["K2"]["value"])); print(R["K3f"]["value"], R["K4a"]["value"], R["K5"]["value"], R["K6"]["value"])
