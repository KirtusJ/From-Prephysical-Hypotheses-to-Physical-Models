# Tools installed for Director Z5 (4 December 2026)

Installed in the session container at the principal's request and saved as the setup script of the cloud environment "PCP" (unproven until a fresh session starts on it). Record the tool and version with any finding that uses one.

| Tool | Version | Use here |
|---|---|---|
| Lean, Mathlib | 4.12.0, v4.12.0 (elan; `PATH=$HOME/.elan/bin:$PATH`) | algebraic steps; edition Lean files |
| sympy, scipy, mpmath, numpy | 1.14.0, 1.18.1, 1.3.0, 2.5.3 | exact and high-precision checks |
| python-flint | 0.9.0 | the 21 subdirectory programs of Z5-02 that were NOT_RERUN for want of it |
| GAP with character tables | 4.12.1 | characters and subgroup lattices of gain groups (Z5-06 kind of question) without hand-written enumeration |
| PARI/GP | 2.15.4 | number theory, cyclotomic arithmetic |
| nauty (`nauty-geng`, `nauty-directg`) | 2.8.8 | exhaustive carriers up to isomorphism instead of random samples |
| z3 (binary 4.8.12; Python z3-solver 5.4.2), python-sat 1.9 | | existence or non-existence of small carriers and witnesses, exactly |
| galois 0.4.12, gmpy2 2.3.2, networkx 3.7, numba 0.68.1 | | finite fields, exact integers, graphs, speed |
| qutip 5.3.1, cvxpy 1.9.4 | | instruments and channels; optimisation over states |
| hypothesis 6.170 | | property tests of checkers |
| Maxima 5.46.0 | | second computer-algebra system against sympy |
| XeLaTeX (TeX Live 2023), graphviz 2.42.2, matplotlib 3.11.2 | | compiling G10 and manuscripts under review; figures |
| PCP OS host built from the pcp-os checkout (`~/.local/bin/pcpos-src`, sha256 `d7c33c86…c388`, source head 72bd536, version string 1.0.22) | | has `mathematics.statement`, `mathematics.protected_bins`, `science.incident_bounds`, which the packaged 1.0.22 binary lacks. Installed beside the packaged binary; it replaces nothing a live register depends on. |

Checked after install: GAP (order of S5, a character of C8), gp, `nauty-geng -c 4` (6 graphs), Maxima, z3, the Python imports, `pcpos-src instrument list` (11 instruments), `mathematics.exact` (TRUE, exit 0), `mathematics.statement` on `AcrG5.G_mode` (statement digest `faf51fcc…03b7`, NOT PINNED as expected without a pin).

Not installed: SageMath (large; GAP, PARI and Maxima cover its parts used here), Coq, Isabelle. No plugin in the catalogue matched the research need.
