"""Follow-up to K4b of check_reconciliation05.py (run 2: FAIL, kept). The failed predicate searched a 15-line window,
which includes the preceding sentence "The matrix below is symmetric positive definite on h1 > -1"; that sentence is
about the counterexample chi = diag(1, 1 + h1), not about the Hessian control. The window was this program's defect.

Usage: python3 check_reconciliation05_followup.py <extracted text of ACR02> <new result.json>   (refuses to overwrite)

Predicate, fixed before the first run.
K4b'  In the extracted text of ACR02, joined into one line, exactly one sentence contains "Hessian-derived control";
      that sentence contains neither "positive" nor "definite" nor any polynomial in h1, h2; and the words
      "positive definite" within section 2.4 (from the heading "2.4" to the heading "2.5") occur exactly once, in a
      sentence that contains "on h" and precedes the displayed matrix chi(h) = [[1,0],[0,1+h1]].
"""
import sys, os, json, re
src, out = sys.argv[1], sys.argv[2]
if os.path.exists(out): sys.exit("refuse to overwrite " + out)
t = " ".join(open(src, encoding="utf-8", errors="replace").read().split())
a = t.index("2.4 Positivity"); b = t.index("2.5 Positive", a); sec = t[a:b]
sents = re.split(r"(?<=[.\]])\s+", sec)
hs = [s for s in sents if "Hessian-derived control" in s]
pd = [s for s in sents if "positive definite" in s]
ok = (len(hs) == 1 and "positive" not in hs[0].lower() and "definite" not in hs[0].lower() and not re.search(r"h[₁₂12]", hs[0])
      and len(pd) == 1 and "on h" in pd[0] and sec.index(pd[0]) < sec.index("χ(h) = [[1,0],[0,1+h₁]]"))
R = {"K4b'": {"result": "PASS" if ok else "FAIL", "value": {"Hessian sentence": hs, "positive-definite sentences in 2.4": pd}}}
with open(out, "x") as fh: json.dump(R, fh, indent=1, ensure_ascii=False)
print(json.dumps(R, ensure_ascii=False))
