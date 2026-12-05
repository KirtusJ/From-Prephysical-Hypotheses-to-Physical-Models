# ZG1 "Stepped Line": Form (DRAFT 3, 5 December 2026)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Drafted by Director Z5 (Claude, Anthropic) as assistance. The simulation is by Director G4 (OpenAI Codex).

**History of the drafts.** Draft 0 (`b15eef23`): S3 broken as worded by the director (ledger 1). Draft 1 (`7f67b5d4`): S1 broken as worded by the challenger and by GPTAuditor 1 independently (ledger 3: the carrier was typed with the integers as vertices, on which no gains give the step); A5 quoted with wrong signs; several givens and consequences quoted more widely than their sources (ledger 4 to 8). Draft 2 (`d33598c0`) restated them. Draft 3 adds the read after a tick (definition, S7, C6) in answer to ledger row 7, changes S2's break condition accordingly, and changes nothing else. In each case the object that the programs of both directors computed was the one now written down; what failed was the wording. The candidate has not yet been declared standing, and it will not be until the remaining parts exist; the name is kept on that ground and either director or any auditor may object.

Nothing here is claimed about the world. A given is a statement proved in the record named, in the scope named; a stipulation is assumed and can be broken alone; a consequence is proved from what is named beside it. The director and its sub-agents share one model family; Director G4 and the auditors are of another developer; none of this is independent human review.

## 1. Definitions

- **Carrier.** The signed arc digraph of the line: its vertices are the pairs (x, a), x an integer (the site) and a = +1 or −1 (the rail). Two arcs leave each vertex: (x, a) → (x + b, b) for b = +1 and b = −1.
- **Gain** of the arc (x, a) → (x + b, b): h(b, a)·e^{−iθx}, with h = +1 except h(−1, −1) = −1, and θ a real number, the field.
- **One tick.** W is the operator on ℓ²(Z; C²) with matrix elements 2^{−1/2} times the gain. Equivalently W = S H M: M multiplies by e^{−iθx}, H is the real Hadamard matrix on the rail index, S moves rail +1 one site to the right and rail −1 one site to the left.
- **History** of length t from a start vertex: a walk of t arcs. Its gain is the product of the gains of its arcs.
- **Read after a tick, with probability p.** With probability p the vertex reached is read and the walk continues from the vertex read; with probability 1 − p nothing is read. In formulas: after each tick the state ρ on the vertices becomes (1 − p)ρ + p·diag ρ.
- **Position weight** at site x after t ticks: the sum over the two end vertices (x, +1) and (x, −1) of the weights of those vertices. Position is never an end vertex; it is a pair of them.

## 2. Givens

| | Statement, in the scope of its source | Record | Standing |
|---|---|---|---|
| A1 | On a **finite** gain digraph with gains in a finite abelian group, strongly connected derived digraph and one start vertex, a multiplicative rule that sums a function of the gains over end vertices and is consistent under continuation is 0, the count, or one squared norm per admissible conjugate class of characters | G10 Theorem 5.26, Corollary 5.28 | issued. **Does not cover the carrier of section 1** (infinite, gains in U(1)); used here only as the source of the two options compared, not as a classification on the line |
| A2 | On the carriers of A1, for the three forms of condition treated there, no condition on the carrier or its records excludes the count | Z5-01 Prop A | working, challenged |
| A3 | For one construction of a finite record (a rolling register), a statement that holds up to the record length fails one step past it | Z5-03 | working |
| A4 | W of section 1 has the same position distributions on the line as the operator e^{iΦx}C′S of the electric quantum walk, by an explicit gauge; on a ring of N sites only when 4 divides N | Z5-08 Proposition and ring check | working, not challenged |
| A5 | For θ = 2πn/m in lowest terms and the Bloch symbol Π_m of W^m: sup_k‖Π_m + 1‖ = 2·2^{−m/4} for m even, sup_k‖Π_{2m} − 1‖ = 2·2^{−m/2} for m odd. In the conventions of the source the signs are (−1)^{m/2} and +1; they differ by the gauge of A4 and position distributions do not depend on them. For such θ the spectrum of W is absolutely continuous and the spread is ballistic | Cedzich et al., arXiv:1302.2081, Theorem 1 and eq. (7); carried to W in Z5-07 (revival check v2); signs for W checked by the challenger for m ≤ 10 | theorem of record; recomputed, not re-proved |
| A6 | For a two-band step with a gap and a linear gain, W^{−t}XW^t − X is the branch sum S_t^± on each branch plus a remainder bounded explicitly in terms of t|θ|; the bound is first order and **contains** the connection term of G10 (7.1) inside the remainder. Corollary: for a normalized ψ on one branch (P_+ψ = ψ), in the domain of X, of width of order √|θ| in k, the root-mean-square deviation from the ray is O(√|θ|) in scaled units at fixed T = t|θ| | Z5-07 Theorem and Corollary (hypotheses as stated there, including periodic band labels; C² suffices for the rate by the addition of GPTAuditor 1) | working, challenged once, telescoping step in Lean |
| A7 | A gain translates the quasi-momentum by a fixed amount per step exactly only if it is linear | G10 Proposition 6.1 | issued |
| A8 | Single-atom experiments realize the operator of A4 for some tens of steps; the published comparison is with theory **corrected for decoherence** (spin dephasing of the order of ten per cent per step is reported), and one published run with deliberate decoherence shows a classical, binomial-like distribution | Genske et al., PRL 110, 190601 (2013); Karski et al., Science 325, 174 (2009) | published experiments; figures read, data not extracted |
| A9 | With one field θ and start vertex (0, +1): A = Pr(X₃ = +1) = (3 + 2cos 2θ)/8 and B = Pr(X₄ = +2) = (1 + (1 + 2cos 2θ)²)/16, so B = 1/8 + μ/4 + μ²/4 with μ = 4A − 3/2; for a field drawn per launch the excess of B over that value is Var[cos 2θ]/4 | GPTAuditor 1, U1.24; recomputed here by enumeration (`attacks/02_auditor_U1_24`) | checked on 25 fields and one mixture |

## 3. Stipulations

Each can be broken alone. "Empirical input" means chosen because of a named observation, not derived.

| | Stipulation | Kind | What would break it |
|---|---|---|---|
| S1 | **Carrier and step** are those of section 1 | ADDED | W not norm-preserving; or the path sums over histories not equal to the matrix elements of W^t |
| S2 | **The rule is the square, on end vertices.** The gains of the histories arriving at one end vertex (x, a) are added, and the weight of that vertex is the squared modulus of the sum times 2^{−t}. The two rails at one site are **not** added before squaring | ADDED, empirical input: in runs their authors report as coherent, interference and revivals are seen (A8), which the count does not give | an inconsistency of the square on this carrier; or, in the domain of S4, the finding that the read rate p of S7 fitted to position data cannot be brought below a fixed positive value however well the walker is isolated (p = 1 always is the count, by C6). No selection of "coherent" runs is needed: every run has its p |
| S3 | **One field, no mixture.** The norm-preserving assignments of phases to the gains of section 1 are exactly those with the sign of h kept and the slope arbitrary, so a "character class" is the same thing as a value of θ. θ is an empirical input (the measured force of S4, S5). Position distributions depend on θ only modulo π (the change θ → θ + π is the gauge (−1)^x; on the line, for every start). The sign of θ is not readable from a one-vertex start (distributions for θ and −θ coincide there) and is readable from complex starts. No mixture over fields is used | ADDED, empirical input | an observation in the domain of S4 that violates the relation of A9 beyond its calibrated errors, or otherwise needs a mixture of fields |
| S4 | **Correspondence.** One tick is one step of the laboratory protocol of A8; a site is a lattice site; the rail is the internal state; a read is a position measurement after the last step. The candidate describes the coherent part only | ADDED | a documented systematic mismatch between the laboratory operator and W that survives the gauge of A4 |
| S5 | **Force.** A constant force is a linear gain (section 1). A force that varies in space is a gain e^{−iV(εx)} with V smooth and ε small. For the second **nothing is proved**; Director G4's simulation gives numerical evidence at one V and four values of ε | ADDED; for constant force A6 and A7 stand behind it | a slowly varying instance whose packet leaves the prescribed ray by more than its width at decreasing ε, after the numerical controls |
| S6 | **Several walkers.** Joint weights follow the product law at equal length | ADDED | the product law contradicting S2 or S3 on two copies of the carrier (the challenger found none to length 8, including an entangled start); different lengths are not covered |
| S7 | **Reads.** The position is read after the last tick. On the way, the vertex is read after each tick with a probability p that belongs to the run and not to the candidate; the ideal run has p = 0. That laboratory decoherence has this form is **not** claimed (the reported mechanism is spin dephasing) | ADDED | position data in the domain of S4 that no value of p in [0, 1] fits, after the reported systematic errors |

## 4. Consequences claimed

| | Statement | Uses | Standing |
|---|---|---|---|
| C1 | W is unitary; the weights of S2 over all end vertices sum to one at every length; the sum over histories of gains, times 2^{−t/2}, is the matrix element of W^t | S1, S2 | elementary; checked by enumeration to length 12 (director, challenger) and by operator runs to length 80 (challenger, 3600 instances). With the two rails added before squaring the total is 3/2 at length 2, θ = 0: that reading is excluded by S2 |
| C2 | Position distributions are those of the electric quantum walk (all θ). **For θ/2π rational**: revivals with the norms of A5 and ballistic spread | S1 to S4, A4, A5 | FOLLOWS from givens. For irrational θ/2π nothing is claimed here (the spread is not ballistic in the instances computed: ratio of widths at 400 and 100 ticks 1.01 at 2π/golden ratio against 3.97 at 2π/8) |
| C3 | For constant θ a packet on one branch follows the branch ray with the first-order error of A6. The connection term is within that error; the sharper statement with the connection kept (G10 (7.1)) is observed and not proved | S1, S2, S5, A6 | FOLLOWS from givens, first order only |
| C4 | Under the count, from one start vertex, the position distribution is the binomial C(t, (t+y)/2)/2^t whatever θ; from a general start it is the start's position distribution convolved with that binomial. No revival, no response to the force | section 1, count in place of S2 | elementary; checked by enumeration. At θ = 2π/8 from (0, +1) the two rules agree through tick 3 and first differ at tick 4 (site −2: 6/16 against 4/16; total variation 1/8; Director G4, exact arithmetic, replayed here); after 8 ticks the origin has 226/256 against 70/256 |
| C6 | With a read after every tick (p = 1) the square gives exactly the count's binomial distribution; for 0 < p < 1 it interpolates. So on this carrier the count is not a second theory: it is the square with a complete record, in line with G8 Proposition 7.1 (a full-history record gives the count) | section 1, S2, S7 | p = 1: elementary (from a vertex just read, each of the two arcs has weight 1/2, so the walk is the fair random walk); checked to 16 ticks at two fields (`attacks/04_director_reads`, R1, R2). At θ = 2π/8, 8 ticks, the total variation from the count falls monotonically from 0.609 at p = 0 to 0 at p = 1 (0.360 at p = 0.1), and the origin weight from 0.883 to 0.273 (0.633 at p = 0.1). Reading the site without the rail after every tick also gives the count exactly in the computed instances (to 16 ticks); that case is computed, not proved |
| C5 | The classical statement of the candidate is at fixed scaled time T = t|θ| only. At fixed θ the long-time behaviour differs between rational θ/2π (A5) and the irrational instances computed | A5, A6, C2 | FOLLOWS for the rational side; the irrational side is computed instances and the cited paper's further results, which are not givens here |

## 5. Marks against every row of the map (Z5-04)

| Row | Mark | Why |
|---|---|---|
| Kinematics: why amplitudes | ADDED (S1, S2) | carrier, gains and what is read are stipulated |
| Probability rule | ADDED, empirical input (S2, S3) | the two rules compared come from A1; that no third consistent rule exists on this infinite carrier is **not** established |
| Complex structure | ADDED through section 1 (complex gains) | the obstruction of G9-01-06 is not addressed |
| Composition | ADDED (S6) at equal lengths; otherwise silent | |
| Dynamics | ADDED (S1) | no Hamiltonian, no continuous time; norm preservation is a property of the chosen step |
| Classical limit | FOLLOWS at first order for constant force (C3); otherwise silent | varying slope: numerical evidence only |
| Records and measurement | SILENT apart from S7 | no apparatus inside the carrier; no account of decoherence |
| Space, time, gravity | SILENT | one line and a counted tick are put in by hand |

Counted: of eight rows, none is derived from something prior; one has a consequence with an error bound; five are stipulated; two are silent.

## 6. Known weaknesses

1. On its domain the candidate is a relabelling of a known system (A4). It predicts nothing the electric quantum walk does not.
2. S2 is justified by the observations it describes. Draft 2 could not say which runs it was about; draft 3 gives every run a read rate p (S7, C6), so that the count is the end p = 1 of one family and the question becomes a measured number. What remains weak: the family is written in the language of the square (a density matrix), so the comparison is made on the square's terms; the laboratory's decoherence is not a vertex read; and why isolation should lower p is not explained. The candidate still has no apparatus inside the carrier.
3. Section 1 puts in one space dimension, a lattice, a clock and complex numbers.
4. Two stipulations were broken as first worded (drafts 0 and 1). The wording was repaired before the candidate was declared standing; a reader may judge that the name should have changed.
5. A1 does not classify rules on this carrier; "count or square" is a comparison of two rules, not an exhaustive list here.
6. A4 and A6 have had review inside one model family, with corrections from auditors of a second developer; no person other than the principal has read them.
7. The varying-force part of S5 rests on one simulation by one director, replayed and not independently reimplemented.
