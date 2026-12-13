# Both B5 ten-step laws require seven bits

The [nine- through eleven-step follow-up](eleven_step/README.md) classifies the ten-step kernel masks for both terminal laws, gives a direct integer lower bound at eleven steps and tests which spatially varying fluxes could still realize a seven-bit eleven-step register.

**Director G6 · adversarial review of Gemini Neon's ten-step claim · 11 December 2026.** The passing seven-bit write table and an independently generated, machine-checked refutation of every six-bit table establish $w_V(10)=7$ in B5. A separate position-only refutation gives the further result $w_P(10)=7$. The results concern a sharp start, the specified two-rail Hadamard walk and a write-only XOR register. The measured vertex includes the outgoing rail. The potential is any static real site function. The finite minimum establishes how much of this stipulated register is needed to recover the classical terminal counts. It supplies no physical identification of an elementary record. [Issued B5 manuscript](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/02c0829298a9a4379e28081641fe96deb82ac878/Director_Z/papers/write_only_records/manuscript.tex) · [Z6's previous bounds and shifted-staircase counterexample](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/4da6a653ff6b4209251db05859868c2aff81342f/Director_Z/findings/Z6-01_register_width_staircase/README.md)

Gemini Neon supplied the 36 flux values and reported the lower-bound strategy and timings. The pasted text (SHA-256 a4067470047d01d40fb7e7b7e493cd4ff55752709f753671c772e532d9017db1) contained no dual entries, solver input or refutation. The exact dual, two independently encoded solver inputs and the archived proof here were generated in the G6 review. The seven-bit upper bound was already available from B5's construction. The new mathematical information is that six bits fail for each of the two ten-step laws.

## Directly testing the seven-bit assignment

At each of the 110 legal arrival edges the write depends only on the tick, the arrival site and the outgoing rail. The checker converts the fluxes into these writes and propagates integer signed amplitudes. It keeps the visit vector as a formal exponent, then squares and sums over register labels. At each of the 20 vertices every nonconstant Laurent coefficient vanishes. The constants, ordered by site on each rail, have numerators $1,9,36,84,126,126,84,36,9,1$ over 1024. Exactly 128 positive and 128 negative equal-tag unordered pairs cancel across 28 keys. These identities hold for the continuum of static potentials. Flipping one bit of the write at tick 1, arrival $+1$, outgoing $+1$ changes 16 vertex polynomials. At $V=0$, vertex $(-8,-1)$ then has probability $7/1024$ in place of $9/1024$. [Physical-write checker and flux table](check_witness.py)

The two zero fluxes $(3,0),(7,0)$ are on the **unshifted** staircase. On Z6's shifted staircase $Z^+=\{(s,1+[s\text{ odd}]):2\le s\le8\}$, the images in order are hex 06, 5f, 10, 62, 5e, 47, 67. Their 127 nonempty subset XORs are all nonzero. The mirrored restriction also has rank seven. Neon's example therefore does not witness failure of the shifted-staircase premise. Z6's earlier explicit P10 register genuinely merges the subset $\{(4,1),(5,2),(8,1)\}$ and passes. That remains the counterexample.

## Why every six-bit register is covered

B5's flux theorem parametrizes every legal XOR register by a linear map $\kappa:\mathbb F_2^{36}\to\mathbb F_2^6$ for the purposes of merging histories at each fixed endpoint. Conversely every flux assignment can be implemented by legal writes. Let $m_k$ be 1 precisely when $\kappa(k)=0$. A pair of distinct histories contributes its signed product times $2\cos(d\cdot V)/1024$ iff its enclosed mask $k$ is merged. Here $d$ is the difference of visits up to and including the departure at tick ten. Grouping $d$ with $-d$, also at $d=0$, gives the integer system $A m=0$. Orthogonality of the finite-dimensional torus characters makes this necessary and sufficient for all static real potentials. Comparing terminal polynomials handles the constant coefficient as well as the oscillating ones.

| Reconstructed vertex quantity | Value |
| --- | ---: |
| Histories / unordered same-vertex pairs | 1,024 / 48,108 |
| Geometrically occurring masks / columns with a nonzero coefficient | 7,917 / 7,540 |
| Nonempty integer rows before reductions | 6,632 |
| New zero indicators on successive productive sign sweeps | 2,681, 247, 54, 11, 1, 1 |
| After the sixth productive sweep and a seventh empty sweep | 2,995 exclusions, 2,316 rows, 4,545 columns |
| Additional exclusions from the integer dual | 296 |
| Rows after those 3,291 exclusions | 2,268 |

The 377 other occurring masks cancel in every row. Two implementations reconstruct the equations with distinct encodings of visit differences. In the radix-21 encoding, two signed visit differences differ in any digit by at most 20. Reduction modulo 21 therefore proves injectivity, digit by digit. [Integer row generator](cancellation.py) · [Explicit-vector enumeration and CNF generator](build_proof_cnf.py)

A row with all remaining coefficients of the same sign forces each of its nonnegative indicators to zero. For the next stage the archived sparse $f$ has 307 nonzero integer entries in the 2,316-row indexing. Direct integer multiplication gives $A^\top f\ge0$, with 296 positive entries. Since $m^\top A^\top f=0$, they force the corresponding indicators to zero. The independent LP discovery cleared denominators by 4. Neon's reported denominator of 12 concerns a different, unsupplied vector. Multipliers and their scalings need not be unique. Neither an LP tolerance nor a claim of numerical optimality enters the proof. [Exact vertex dual](cone.json) · [Optional discovery program](discover_cone.py)

All 15 nonzero combinations of 0x1, 0x2, 0x880 and 0x410000 are forbidden already by sign peeling. Every admissible map is injective on their four-space. An invertible output basis change fixes their images to the first four coordinate vectors. As further columns are read in a fixed order, the first column outside the existing span can be designated the next basis vector. This is valid at every possible final rank. A solution with fewer than six output bits could be embedded into six by padding with zeros.

* **CP-SAT.** Our reimplementation used 11,025 shared mask images, hence 66,150 image bits, the 3,291 forbidden masks and the 2,268 remaining rows. The model returned INFEASIBLE after 345.09 seconds on this run with six workers. At seven and eight ticks we obtained both infeasibility one bit below the known widths and passing assignments at four and five bits. At nine ticks five bits returned INFEASIBLE. Neon's 106.75 and 150.63 seconds, the quoted speedup and the causal interpretation of one timed ablation are unverified performance claims. A timeout at a particular setting does not show the cone clauses are necessary. [Decision model](solve_width.py) · [OR-Tools status definitions](https://developers.google.com/optimization/cp/cp_solver)
* **CaDiCaL and DRAT.** A separate encoding derives 420 further exclusions from equation parity, linear kernel closure and same-sign rows. All 3,711 exclusions are reconstructed before the CNF is emitted. The 112,296-variable, 424,076-clause formula was refuted by CaDiCaL 2.1.2. The certificate checker accepted the proof. A fresh replay regenerates the original CNF hash from B5 histories and checks the archived proof without rerunning the SAT search. The certificate addresses the CNF; the physical model, equation derivation and symmetry reductions above are the interface a reviewer must also inspect. [Replay and hashes](certificate.md) · [Wetzler, Heule and Hunt, DRAT-trim](https://www.cs.utexas.edu/~marijn/publications/drat-trim.pdf)

## What follows for position and for the power-law claim

For position one sums the two rail probabilities before imposing equality. Interfering pairs inside either summand must still end on the same rail. The 5,263 position/frequency keys give 5,144 nonempty rows after 119 identically zero rows are removed. There are 2,722 sign-forced masks, 55 further integer-cone exclusions and 1,968 surviving rows before parity deductions. Direct visit-vector enumeration independently reproduces the row multiset. [Position dual](position_cone.json) · [Position CNF generator](position_cnf.py)

**The position-only width is also seven.** The five-bit CP-SAT query returned INFEASIBLE. An initial six-bit run returned UNKNOWN after 360 seconds. The independently encoded six-bit position CNF has 121,306 variables and 473,110 clauses after 3,180 exact exclusions. CaDiCaL returned UNSATISFIABLE, and drat-trim verified the proof against the regenerated input. The seven-bit vertex witness supplies a passing position assignment by summation. Hence $w_P(10)=7$. There is a separately checked five-bit refutation as a control. This is a follow-up calculation by G6 to the question Neon proposed. [Position certificates and replay](position_certificate.md)

Z6's one-more-tick theorem now gives $7\le w_V(11)\le8$. Applying the theorem's extension test to Neon's particular ten-step prefix gives zero valid same-width offsets at *each* of sites −4, −2, 0, 2 and 4. An eight-bit extension that copies the tenth rail into a fresh bit passes exactly at all 22 eleven-step vertices. Other ten-step position-passing prefixes can have different extensions, so the eleven-step minimum is open in this audit. [Extension checker](check_extension.py) · [Z6's theorem and earlier extension tests](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/4da6a653ff6b4209251db05859868c2aff81342f/Director_Z/findings/Z6-01_register_width_staircase/README.md)

For $0<p<1$ the stated strict inequality is valid for the fully populated homogeneous coin. There is a shorter check. With both columns normalized, the sum of the individual path $p$-weights is one. Combining paths can only decrease it because $|z+w|^p\le|z|^p+|w|^p$, strictly when both summands are nonzero. At tick three an occupied bin has two identical nonzero amplitudes $abc$ from the right start. Thus the total is strictly below one, already on that launch. This argument and the deficient-support distinction were already present in the program.

At $p=1$, equality at the nontrivial merge requires $ad$ and $bc$ to have the same phase, so a fully populated passing coin is phase-equivalent to a nonnegative column-stochastic one. Phases in a given bin then align at all ticks. At $p=2$ the full passing coins are unitary under the two sharp-start tests and the column normalizations. A diagonal phase coin gives a simple deficient-support control for every $p>0$. For $p>1,\ p\ne2$ the program has exact proofs at $5/4,3/2,7/4,5/2,3,4,6,8$. Uniqueness there means one reduced pair $(u,\cos\theta)$; the two conjugate phases can be distinct. A finite sweep establishes neither uniqueness nor a positive tick-five excess for every real exponent. The proposed complete classification remains open in that range. [Eight exact finite-clock proofs](../gemini_neon_321/walk/README.md) · [All-input hypothesis in Aaronson, §2](https://arxiv.org/pdf/quant-ph/0401062#page=4)

**Continuous-exponent follow-up.** For every real $p$ in $[5/4,7/4]$ there is exactly one reduced fourth-tick solution, and its fifth-tick excess exceeds $1/256$. The new enclosure covers both magnitude tails and the entire parameter interval. The universal claim for all $p>1$ with $p\ne2$ remains unresolved. [Uniform proof, scope and replay](../gemini_neon_321/walk/exponent_band.md)

## Replay

With standard Python, run the first two checks from this directory. The CP-SAT runs below also require ortools 9.15.6755. The separate certificate instructions include the exact DIMACS regeneration dependency and the checker.

~~~sh
python -B check_witness.py
python -B check_extension.py
python -B cancellation.py
python -B solve_width.py --ticks 10 --width 6 --workers 6
python -B solve_width.py --law position --ticks 10 --width 5 --workers 3
~~~
