# Closure audit of Z6-02: sharp starts, event consistency and power rules

**Target:** Z branch `73e06e0e8bc9c1ebbf1621b0b88b3ce811da824c`, `Director_Z/findings/Z6-02_total_stipulations/README.md`, the final follow-up program and its recorded results. The original G10 Setting and powers theorem were also read from the parent-fetched source. This is a narrow current-claim audit, not a rerun of the entire stipulations register or of its numerical optimizer.

## Findings

The leaky-coin construction and the finite-horizon counterexamples survive. The leaky law has a short all-horizon proof, and the p=4 example can be made exact. The numerical search remains an unresolved classification problem, as the record ultimately acknowledges.

Two **current narrative statements need correction**:

1. S9 summarizes the paper's consistency condition as preservation of the total weight from sharp starts. G10 actually requires continuation consistency **for every event**, meaning every subset of histories of every length from the chosen start. The search's explicitly weaker local definition is legitimate for that search, but it does not reproduce the source condition.
2. The final paragraph of §2 says that p=2 and histories meeting stand or fall together in the examined cases. Its own p=2 leaky coins have no meeting histories. Conversely, positive column-stochastic coins at p=1 preserve every sharp-start total and have merging histories. Meeting, destructive cancellation, and nonlinear interference of event weights are different properties.

These defects concern the current summary and inference. They do not revive the seven failed predicates, which the record already preserves and explains. Nor do they refute G10's qualified theorem for norm-preserving unit-gain carriers with the specified merging condition and every-event consistency.

## 1. The leaky family is sharply consistent for every p>0 and every time

For

\[
M=\begin{pmatrix}a&0\\b&1\end{pmatrix},\qquad |a|^p+|b|^p=1,
\]

a right-rail sharp start has one never-leaked history with amplitude `a^t`. If leakage first occurs on tick `k`, its amplitude is `b a^(k-1)` and its terminal position is `2k-t-2` on the left rail. Distinct leakage times give distinct terminal vertices. A left-rail sharp start has a single surviving history of unit amplitude. Thus, writing `r=|a|^p`,

\[
N_p(t)=r^t+(1-r)\sum_{k=0}^{t-1}r^k=1.
\]

This telescoping argument includes the boundary cases and establishes all times, rather than merely the eight checked in the source. The reflected family has the same proof. No nonzero histories merge.

For `b≠0`, the coin does not preserve the p-power sum of every vector. On the two-rail vector `(1,-b)`, it gives `(a,0)`, changing that sum from `1+|b|^p` to `1-|b|^p`. The explicit p=2 example `a=3/5,b=4/5` changes squared norm from `41/25` to `9/25`. This proves the distinction between the sharp-start statement and global norm preservation without relying on an optimizer.

The external comparison is appropriate: Aaronson, *Is Quantum Mechanics An Island In Theoryspace?*, arXiv:quant-ph/0401062v2, §2, PDF pages 3–4, states its preservation problem for **all vectors** and separately discusses stochastic preservation on nonnegative vectors. The leaky coin is outside those global-isometry premises. This branch inspected that passage; it did not audit the paper's other claims or correction history.

## 2. A p=4 interfering example is exact, not merely a small numerical residual

Set

\[
x=\frac{5-\sqrt{21}}{10},\qquad A=x^{1/4},\quad B=(1-x)^{1/4},
\qquad M=\begin{pmatrix}A&-B\\B&A\end{pmatrix}.
\]

Then `A^4+B^4=1`. The printed three-step equation at p=4 reduces, with `z=sqrt(x(1-x))`, to `4z(5z-1)=0`; here `z=1/5`. Fresh symbolic path propagation gives, from both sharp rails,

\[
N_4(1)=N_4(2)=N_4(3)=1,
\]
\[
N_4(4)=\frac{643-6\sqrt{21}}{625},\qquad
N_4(4)-1=\frac{6(3-\sqrt{21})}{625}
\approx-0.0151927266715761.
\]

The opposite-sign meeting is nonzero. Thus the finite-horizon point is established exactly for p=4: consistency through three ticks does not settle the fourth tick. This is outside G10's unit-gain carrier class and does not violate its theorem.

A separate 100-digit bisection and fresh path enumeration reproduce the p=3/2 and p=3 examples, with fourth-tick deviations approximately `+0.00094035335` and `-0.0017308138`. Those two computations are numerical, not interval-certified existence proofs. The p=3/2 cancellation is approximately `0.088271283`, so the source's arbitrary `>0.1` predicate still fails. Its disclosed failure is retained; positivity of the cancellation is sufficient for the actual example's stated purpose.

## 3. The current biconditional is false

The p=2 leaky family alone refutes the direction “p=2 implies histories meet.” It is one of the examples the record actually tests.

For the reverse direction, take

\[
M=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad p=1.
\]

All amplitudes from a sharp start remain nonnegative. Each column has sum one, and spatial shifting only rearranges components, so the total remains one at every time. At tick three, distinct histories already merge at the same rail/site vertex. Their amplitudes have the same sign: there is no destructive cancellation, and the p=1 event weight remains additive. This is consistent with the final search's p=1 description but inconsistent with equating “histories meet” with “p=2.”

The charitable narrower interpretation is that the numerical search found substantial cancellation for selected p=2 solutions and only very small meeting metrics for its p=3 and p=4 approximate solutions. That observation is supportable at the recorded numerical scope. It cannot become a biconditional over the enlarged real-coin class. A separate theorem in G10 has stronger carrier, event and merging premises; those premises must remain attached.

## 4. G10's event quantifier is a substantive difference

G10's Setting defines an event `S` as any set of walks of a fixed length from one starting vertex. Its displayed consistency equation requires

\[
\mu_{j+1}(\operatorname{Ext}S)=c\mu_j(S)
\quad\text{for every event S of every length j}.
\]

The powers theorem explicitly applies that condition to a selected **two-history event**, not only the complete history set. Its proof and the finite/countable carrier scope were read. The Z6-02 search instead tests `N_p(t)=1` for the complete sharp-start evolution. Its H5 correctly says that the power-form search does not extend the paper's broader classification; that does not repair the S9 ledger's missing event quantifier.

A concrete finite-horizon control shows the practical consequence inside the signed Hadamard carrier itself. Use its unnormalized integer gains and define

\[
\phi(n)=n^2\text{ for }n\ne6,\qquad\phi(6)=37.
\]

For both sharp starts, every complete history set through six ticks still has total weight `2^t`, so its normalized total is one. All full endpoint amplitude moduli through that horizon belong to `{0,1,2,3,4,5}`; the modified value is invisible to that test.

Now choose the six length-five paths

`RRLRL`, `RLRRL`, `RLRLR`, `LRRRL`, `LRRLR`, `LRLRR`.

Each has positive gain. Three end at `(1,R)` and three at `(1,L)`, giving event vector `(3,3)` there and weight `18`. Continuing the entire event gives amplitudes `(6,0)` at the successor vertices, so its weight is `37`, whereas the required factor-two continuation gives `36`.

This is an exact adverse control for the six-step **coverage comparison**, not a claim that the modified rule belongs to the restricted power-form search or remains fully normalized at every later time. It shows why full-history finite tests cannot be substituted for the source's event law. The smallest correction is to label the search condition “sharp-start total normalization” and restore G10's every-event condition in S9 and in any inference drawn back to the paper.

## 5. What the 300 restarts establish

The recorded final outputs report 244 approximate accepted solutions at p=3, 263 at p=4, 298 at p=1, and 76 selected p=2 solutions with cancellation above 0.3. Their reported metrics and thresholds agree with the README. This branch inspected the program and result files; it **did not rerun the optimization**.

An optimizer restart samples a chosen initialization and numerical procedure, not a representative draw from the mathematical solution set. A small residual does not certify an exact root. A small nonzero meeting metric is not a proof of zero meeting. The reported separation factors compare selected finite collections, and the factor-100 threshold was chosen after earlier results; the program discloses this. No exclusion probability or universal classification follows. Z3's recorded `unknown` likewise decides neither satisfiability nor unsatisfiability.

The three-step counterexamples validate the record's warning that horizon matters. They do not prove six steps sufficient. The universal question for the enlarged coin class remains **UNRESOLVED**.

## Evidence and dispositions

The fresh script passes **72/72 controls on its first run**. It imports no supplied checker. General all-time and event-quantifier arguments are stated here; finite check counts do not replace them. Numerical root recomputations and exact symbolic/rational controls are separately labelled in `results.json`.

**SUPPORTED_IN_SCOPE:** the all-p leaky construction and distinction from global norm preservation; exact p=4 finite-horizon counterexample; the reported numerical examples at their declared numerical precision.

**REFUTED_IN_SCOPE:** the current p=2/meeting biconditional over the enlarged class, and the attribution of the search's complete-history normalization condition as G10's full event-consistency condition.

**UNRESOLVED:** the numerical search's universal classification; any physical realization or derivation from a prephysical carrier. The admitted false predicates remain admitted false predicates, not newly discovered undisclosed defects.
