# Micro-review of Proposition "Seven steps need four bits" (5 December 2026)

Reviewer: sub-agent `pcp-micro-review` (Claude family, same as the director; not independent review). Tools: Python 3, z3 5.4.2 (version string rechecked).

Commands: `timeout 300 python3 -I check.py` (writes stdout to out.txt), then `python3 -I check2.py <dir> vertex 120000` and `python3 -I check2.py <dir> position 150000` (out2.txt).

Findings (no break):
- Control (20 six-step prefixes with x_6 = 0), prefix/mask structure, sign change exactly at a_6 = -1, equal visit vectors: PASS.
- Vertex search: 8 blocks UNSAT (one-hot encoding with symmetry breaking, 78 equations); 9 blocks SAT. PASS.
- Position relaxation: 262 equations (77, 77, 54, 54 at sites -1, 1, -3, 3); sites +-1 alone (154) SAT with 8 labels. PASS. The 8-label UNSAT on all 262 was NOT rechecked here: z3 returned unknown at 60 s and 150 s. It rests on `../w7possat.py` (PySAT/CaDiCaL) and the other director's LRAT-checked search.
- Zero-field example: B_7 at V = 0 and the 8/128 shift at V(-4) = pi: PASS.
- Two ambiguous wordings, both fixed in the manuscript at 9bc9ce9: the per-vertex form of the criterion is now stated in Theorem "Criterion"; "independent implementations of each system" now reads "each implemented separately by both systems".

Director's recheck in fresh directories: `check.py` output identical apart from timing lines; `check2.py ... vertex 120000` again gives "P7 vertex k=8 equations 78 unsat", exit 0.
