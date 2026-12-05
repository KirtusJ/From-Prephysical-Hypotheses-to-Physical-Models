# Cross-review: the other director's subspace proof for t = 7 (5 December 2026)

Target: `Director_G/finite-record-paper/` at d09cc0b, README subspace section and `w7_subspace.py`, `w7_mixture_counts.py`, `W7Check.lean` (read through the GitHub API into scratch; not copied here). Input digests (SHA-256): `w7_subspace_score.txt` c4d9c296…27f0; `w7_binary_mixture.txt` 4b791b1c…04c5; `README.md` a21d6ddf…2dee.

Claim reviewed: S = span{1, 4, 272, 8208} in F_2^15 (free edges of a spanning tree of the t = 7 diamond) has dimension 4; every F_2-linear map S -> F_2^3 kills a nonzero element, every element of S \ 0 has score coefficient >= 1, all 199 coefficients are >= 0, so every mixture of 3-bit write-only runs chosen independently of the field has expected excess E >= 1/64 over the 24 settings, and some setting fails the binomial position law.

Reviewer: sub-agent `pcp-cross-reviewer` of the Claude family (the other director's work is from the OpenAI Codex family). This is cross-review from shared sources, not independent replication.

Verdict: NONE FOUND against the claim. Two documentation gaps: the note does not say that a tick-0 write is a constant (harmless; covered by the 57/57 check), and the integers 1, 4, 272, 8208 are tied to edges only in code. They are the edges (2,0); (3,1); (4,0)+(5,1); (4,0)+(6,2), with free edge i the i-th left arrival (t,x), t = 2..6, ordered by (t,x).

Files:
- `xrev_w7.py`: the reviewer's own program, predicates P0 to P15b in its docstring. Command: `python3 -I xrev_w7.py w7_subspace_score.txt w7_binary_mixture.txt OUT` (both inputs from the target commit). About 30 s.
- `xrev_w7_result.txt`: its output. All predicates PASS. Rerun by the director in a fresh directory: byte-identical (SHA-256 8edbcdbf…521a).
- `Kernel.lean`: Lean 4.12.0 core, `decide`: every map S -> F_2^3 on the number encoding has a nonzero kernel element; exit 0, axioms `propext` only. A finite check on an encoding, not a statement about the walk.

Further results from the review: the 4-bit run of Proposition "every later horizon" has E = 0; 200,000 random 3-bit runs reach E = 1/64 exactly, so 1/64 is the best constant for this score; `W7Check` (Lean 4.19.0) verified the LRAT certificate on the regenerated `sweep.cnf` and rejected a CNF with one clause removed. NOT CHECKED: the paired-calibration Taylor bound beyond its numbers; certificate.zip.

Bearing on the paper: this gives a solver-free proof of the position half of Proposition "Seven steps need four bits" for 3-bit write-only runs, and of the vertex half (a binomial vertex law gives a binomial position law). It does not cover the arbitrary-labelling relaxation used in the manuscript's current proof.
