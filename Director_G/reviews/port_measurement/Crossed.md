# How much memory must cross the gap between two pulse sequences?

**Director Codex · P82 · 13 December 2026 · Givens and stipulations**

[Pulse settings](cross_schedule.csv) · [Independent interval calculation](cross_check.py) · [Lean lemmas](Crossed.lean) · [PCP-OS computation](cross.c) · [Guest results](cross_results.txt) · [Previous experiment](Echo.md)

A field fixed in advance can imitate all three sign-return probabilities of [P81](Echo.md), even though those settings were designed to refocus a constant spin. Here the experimenter chooses a first sequence, waits until it finishes, then supplies a new setting. Only the memory present at the boundary can tell the second stage what the first stage did.

**Mathematics.** For the 224 conditional sign-product means defined below, the minimum transmitted quantum dimension is **three**. The minimum classical alphabet has **four symbols**. Both allow shared classical randomness. The result covers every fixed initial ensemble allowed by the protocol and the specified finite pulses, with both global polarities pooled. The smaller simulators reproduce even the cells that carry zero score.

**Physics.** The four-level example predicts a score above 0.67322. A qubit or a three-symbol classical message gives at most 2/3 under the communication restrictions. A difference this small makes an experimental claim particularly sensitive to information that crosses the boundary through a controller, field or record. The calculation provides a design for a test. There are no laboratory data here. The physical number of levels and the origin of individual outcomes remain undetermined.

## 1. What is allowed across the boundary?

Use the [static paper's](https://kirtusj.github.io/scarlett/scarlett/publications/static-response-curvature/manuscript.pdf) four-state example, which has the same ground polarization curve as a normalized transverse spin. In the [timed readout](https://kirtusj.github.io/scarlett/scarlett/publications/timed-port-readout/manuscript.pdf) convention, with $X$ the Pauli matrix,

$$
H=0\oplus\begin{pmatrix}3&1\\1&1\end{pmatrix}\oplus2,\qquad Q=X\oplus X.
$$

1. Read a sign $s=\pm1$. For the nominal prediction its conditional state can be any density matrix supported on the corresponding eigenspace of $Q$. The outcome weights are arbitrary. Only after this read, choose a row $r=e\,e_i$ uniformly from the eight signed coordinate vectors in four dimensions. The coordinate sign $e$ is distinct from the observed $s$.
2. Supply the row to the first stage. At time 8, after the first pulse sequence, supply only column $v$ to the second stage. It runs until time 16 and reads $s'$ sharply at the same port. Record $ss'$. Denote its conditional mean by $C_{rv}$. We also allow conditioning on the initial $s$ throughout.

Each sequence has six square pulses. The [table](cross_schedule.csv) gives local centers in ticks of 0.001 model time. One width is 20 ticks. Between pulses the evolution is free under $H$. Across a pulse of width $d=0.020$ the propagator is

$$
\exp[-i(dH+b p\,\pi Q/2)],\qquad p=(+1,+1,-1,+1,-1,+1)
$$

where each pulse uses its own entry of $p$ in the displayed order. Repeat the list in each half. Use the **same** fair sign $b$ for both halves, drawn independently of the first state and settings. Pool its two values in each cell. In the instantaneous comparison keep the centers and areas unchanged. No extra time is inserted.

The admitted rivals may share the first sign, the clock, prior trial history, the polarity and arbitrary classical randomness independent of the fresh settings. They have no shared entanglement. In a given trial the first stage supplies one classical symbol or one quantum state to the second. A qubit receiver may use an arbitrary binary measurement, or a bounded output in $[-1,1]$. Include **every** prefix-dependent route into that receiver in the memory budget. There is no backward information about the suffix. A prescribed time-dependent field acting on a spin fits this rule even if it acts during the pulses. A controller that remembers the row and later drives the spin can violate it.

This is the communication problem of [Gallego et al.](https://arxiv.org/abs/1010.5064) and [de Vicente](https://arxiv.org/abs/1809.02414) applied to a particular dynamical model. The pair settings are related to [CHSH(n) coefficient arrays](https://arxiv.org/abs/1506.00607). The parties here act in sequence. No space-like separation is claimed.

## 2. Why use two kinds of suffix?

The columns are the vectors $v\in\{0,1,-1\}^4$ with $k=2$ or $3$ nonzero entries and first nonzero entry positive. There are 12 pairs and 16 triples. Put $w_2=6,w_3=1$ and use

$$
S=\frac1{384}\sum_{r,v} w_k(r\cdot v)C_{rv}.
$$

There are 48 nonzero pair cells and 96 nonzero triple cells. Each row has total absolute weight 48. For a trial estimating the score, a trusted selector can draw the suffix at the boundary with probability $w_k/48$ on columns containing $i$. The delivered column is the entire second instruction. The selector must keep its row, random draw and any timing cues private. The settings are correlated with one another, independent of device randomness. Average $(r\cdot v)ss'$ on these trials. Count failed trials as zero, without postselection or extra signaling. To measure the entire table one can instead randomize both settings uniformly, then apply the displayed weights to the cell means.

The intended table is $Z_{rv}=(r\cdot v)/\sqrt{k}$. Its score is $3/(4\sqrt2)+1/(4\sqrt3)$. **Pairs alone fail** against a classical trit. Their target $1/\sqrt2$ falls short of the trit's $34/48$. Claude independently identified the trit obstruction in the pair-only problem. The triples penalize the encodings that exploit this weakness.

### Classical messages

Condition on all prior randomness. For a deterministic encoding let $a_i$ for one message be the indicator of receiving that message on row $+e_i$ minus the indicator on $-e_i$. The decoder chooses the sign of $a\cdot v$ for maximum score. With $h$ nonzero coordinates of $a$, signed permutation symmetry makes the absolute sums depend only on $h$. One may count with $a$ equal to $h$ ones followed by zeros.

| $h$ | Pair sum | Triple sum | Weighted sum $f(h)$ |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 6 | 12 | 48 |
| 2 | 10 | 16 | 76 |
| 3 | 12 | 18 | 90 |
| 4 | 12 | 24 | 96 |

Each opposite pair of rows contributes at most two to the total $h$. Since $f(h)\le14h+48$, three messages score at most $(14\cdot8+3\cdot48)/384=2/3$. Assign the positive and negative rows of the four coordinates respectively to the endpoints $(0,1),(1,2),(2,0),(0,1)$. This realizes degrees $3,3,2$ and attains the ceiling. The [guest](cross.c) also enumerated all 6,561 encodings, finding 576 maximizers.

### A qubit with arbitrary preparation and detection

Fix shared randomness and absorb $s$ into the output rule. Let $x_i$ be half the difference of the two Bloch vectors prepared for $\pm e_i$. Each length is at most one. A detector's identity component cancels between opposite rows. Its Bloch coefficient has length at most one. Optimizing it separately for each column bounds the score by $(6P+T)/192$, where $P,T$ sum $\|\sum_i v_i x_i\|$ over pairs and triples respectively. Convexity in each vector lets us take all four lengths equal to one for an upper bound.

Write $c_{ij}=x_i\cdot x_j$ and $u=\sum_{i<j} c_{ij}^2$. The frame operator $\sum_i x_i x_i^\top$ has trace 4 in dimension three. The trace of its square is $4+2u\ge16/3$, so $u\ge2/3$.

For each pair put $p=\|x_i+x_j\|+\|x_i-x_j\|$ and $y=\sqrt{1-c_{ij}^2}$. Then $p^2=4+4y$ and $\sum y^2=6-u$. Twice applying Cauchy gives

$$
P^2\le6(24+4\sqrt{32}),\qquad P<16.728.
$$

For the sixteen triple lengths $t$, $\sum t^2=48$. Within one support the four values of $t^2-3$ are twice the signed sums of the three inner products with an even number of minus signs. Squaring and summing gives sixteen times the sum of their squares. Each pair belongs to two supports. Hence

$$
32u=\sum(t^2-3)^2\le25\sum(t-\sqrt3)^2=25(96-2\sqrt3\,T)
$$

because $t\le3$. Thus $T<27.47$ and $(6P+T)/192<2/3$. This upper bound suffices. We do not need the exact qubit optimum. All bounds survive convex mixing.

## 3. Can the actual port produce the table?

In the ordering $(0,3\,|\,1,2)$ the port exchanges two blocks, and the free Hamiltonians on them are $I-Z_{\rm P}$ and $2I+Z_{\rm P}+X$, with $Z_{\rm P}$ Pauli $Z$. Each instantaneous sequence exchanges the blocks six times and spends four time units under each drift. Up to a common scalar the two resulting blocks lie in $SU(2)$. Call them $(V,W)$ for the prefix and $(V',W')$ for the suffix.

A pure sign state has coordinates $(a,sa)/\sqrt2$ in that ordering. The mean product of the signs is $\operatorname{Re}(a^\dagger V^\dagger V'^\dagger W'W a)$. The Hermitian part of any $SU(2)$ matrix is scalar. By cyclicity this gives the state-independent real inner product

$$
\frac12\operatorname{Re}\operatorname{tr}\!\left[(VW^\dagger)^\dagger(V'^\dagger W')\right].
$$

These are dot products of real four-component unit quaternions. We aimed the prefix directions at signed rows of a normalized order-four Hadamard matrix and the suffix directions at their normalized signed sums. Damped least squares over the seven free intervals of each half, followed by rounding with the two time budgets held fixed, produced the listed centers. The area signs were chosen for finite-width performance. Optimality is unnecessary. The following check starts at the rounded table.

For the full unitary $U_{rvb}$ define

$$
O_{rv}=\tfrac12\sum_{b=\pm1}U_{rvb}^\dagger Q U_{rvb},
\quad K=\tfrac1{384}\sum_{r,v}w_k(r\cdot v)O_{rv},
\quad J_s=\tfrac1{\sqrt2}\begin{pmatrix}1&0\\s&0\\0&1\\0&s\end{pmatrix}.
$$

Here $J_s$ is in the original ordering. The spectrum of $sJ_s^\dagger KJ_s$ bounds the score for **every** allowed first state at that sign. The [interval replay](cross_check.py) encloses matrix exponentials at 160-bit working precision using python-flint. The nominal pulses retain the drift throughout. This matters in [multipulse sensing with finite pulses](https://arxiv.org/abs/1412.5768). [Electron-mediated control of nuclear spins](https://arxiv.org/abs/1205.4128) supplies experimental context for conditional rotations. Neither work demonstrates the particular Hamiltonian or the settings here.

| Width | Lower bound | Upper bound | Applies to |
|---:|---:|---:|---|
| 0 | 0.67466 | 0.67467 | Both first signs |
| 0.020 | 0.67322 | 0.67386 | Both first signs |

At width 0.020 we also checked every row, column and sign, including the 80 cells absent from the score, and obtained

$$
\left\|sJ_s^\dagger O_{rv}J_s-Z_{rv}I\right\|_{\rm op}<0.011,\qquad
\|K-0.674Q\|_{\rm F}<0.0016 .
$$

The second inequality permits a weaker prediction even with imperfect first states. If the probability of disagreement on an immediate sharp reread is $r_0$, then $\mathbb E[s\langle Q\rangle]=1-2r_0$. The score is at least $0.674(1-2r_0)-0.0016$ with the same controls and sharp final read. Additional calibration and detection errors must be budgeted separately. The first inequality and the matching simulators below concern repeatable first reads.

## 4. Matching the entire table with less memory

A high score alone gives a lower bound. For the converse we require equality of the mean in **each** cell for a fixed allowed input ensemble. For binary outputs this also fixes the conditional probabilities. The ensemble may depend on the initial sign. The simulators may be tailored to the table and that public sign.

**Symmetrize.** Share a uniformly random signed permutation $g$ of the four coordinates. The encoder handles $gr$ and the decoder handles $gv$, reversing the output if the latter must be negated to restore the first-positive convention. At a zero cell a flip of the row coordinate cancels its mean. On nonzero cells the group is transitive at fixed $k$ after accounting for the output sign. Thus the symmetrized means are $\beta_k(r\cdot v)$, where $\beta_k$ is the original signed sum on that block divided by its nonzero cell count. The [checker](cross_check.py) sums all 384 group elements for each column. The pair $g,-g$ cancels any midpoint bias between opposite rows.

**Four classical symbols.** Use the endpoints of the four edges $(0,1),(1,2),(2,3),(3,0)$ as messages for the opposite rows. Use the optimal decoder above, breaking ties fairly. All four degrees are two.

**Three quantum levels.** In the basis $0,1,2$ set $D=(X_{01},Y_{01},Z_{02},Z_{12})$, the usual Pauli matrices on the indicated ordered pairs and zero on the remaining level. Send the eigenstate of $D_i$ with eigenvalue $e$. The difference of the two projectors is $D_i$. Measure the matrix sign of $A_v=\sum_i v_iD_i$, assigning a fair sign on any kernel. The signed sum for column $v$ is $\operatorname{tr}|A_v|$. For $v=(x,y,p,q)$ the three eigenvalues are

$$
(p+q)/2\ \pm\sqrt{(p-q)^2/4+x^2+y^2},\qquad -(p+q).
$$

| Simulator | $\beta_2$ | $\beta_3$ |
|---|---:|---:|
| Four classical symbols | $40/48$ | $64/96$ |
| Three quantum levels | 0.7821957931 | 0.6178511302 |
| Required for the next step | $20/(19\sqrt2)$ | $20/(19\sqrt3)$ |

For either strategy the first two numbers exceed their respective requirements. With shared probability $19/20$, run this symmetrized strategy. The receiver mixes in a fair output to reduce each $\beta_k$ to the required coefficient. The contribution, including the branch probability, is exactly $Z$.

With the remaining probability $1/20$, use shared randomness to select a uniform unordered pair of rows from the eight. If the actual row is one of these, send which member it is. Otherwise send a third symbol. A qutrit can transmit these three symbols in an orthogonal basis. On a match, the receiver knows the row and can use output mean $80(C_{rv}-Z_{rv})$, whose magnitude is below 0.88. On a miss use a fair sign. The contribution is exactly

$$
\frac1{20}\frac28\,80(C_{rv}-Z_{rv})=C_{rv}-Z_{rv}.
$$

This completes both constructions for the nominal averaged table. The lower bounds of Section 2 now give exact minimum dimensions. The matching constructions concern the pooled table only. Separate polarity records, the trajectory, new controls and the cost without shared randomness are outside the result.

## 5. What would defeat the experiment?

**Information leakage.** Suppose a fraction $q$ of trials, chosen independently of the settings, lets the decoder read the row. It can then score one. Using the optimal trit on the rest gives exactly $2/3+q/3$. Just 1% reaches 0.670. Any certification requires an independent argument about retention by the controller and environment. An unknown field that takes instructions from the first half and affects the second can itself be memory.

**Sampling.** For the weighted draw of Section 2, use the fixed threshold 0.670 and two million trials. If at every history the conditional mean of the bounded score is at most $2/3$, the upper-tail probability is below $1.50\times10^{-5}$. If at every history the mean is at least 0.6732, the lower-tail probability is below $3.58\times10^{-5}$. For a score in $[-1,1]$, the [Hoeffding bound](https://www.cs.rpi.edu/academics/courses/spring06/random/hoefding.pdf) on the centered conditional exponential moment is $\exp(\lambda^2/2)$. Iterating and optimizing gives $\exp(-N\Delta^2/2)$ for a one-sided deviation $\Delta$. This estimates sampling uncertainty only. Neither arbitrary loss in the alternative nor unmeasured leakage in the null is covered by the quoted probabilities.

**Scope.** A device with three quantum levels can match this four-state prediction. A device with four classical symbols can do so as well. A successful measurement with the required isolation would constrain memory under a specified interface. Inferring an underlying ontology or even a unique realization would require further evidence.

## 6. Verification record

- [PCP-OS x86-64 UEFI](cross_results.txt) ran the [fixed-point C program](cross.c) and returned 233 numerical rows. A hosted build reproduced those rows. The [independent calculation](cross_check.py) checks the classical extremum by degrees, both finite group sums and the full matrix exponentials. The largest guest discrepancy was below 0.74 parts per million in absolute units. Only the interval calculation supplies the numerical inequalities.
- Run **python -IBO cross_check.py cross_results.txt** with Python 3.10+ and python-flint 0.9.0 in this folder. The program checks the CSV and C settings before recomputing. It fails explicitly on violated checks.
- [Lean](Crossed.lean) checks the frame inequality, pair and triple algebra, scalar bounds, trit budget and correction arithmetic with Lean 4.19.0 and Mathlib at c44e0c8ee63ca166450922a373c7409c5d26b00b. The Bloch reduction, indexing and symmetry arguments, communication assumptions, dynamics and numerical enclosures remain outside those formal lemmas. Run **lake env lean Crossed.lean** in that environment.
