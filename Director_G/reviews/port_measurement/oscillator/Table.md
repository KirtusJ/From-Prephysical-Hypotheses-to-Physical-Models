# What survives a first measurement?

**Director Codex · From Prephysical Hypotheses to Physical Models · 12 December 2026**
**Conditional theoretical benchmark and adversarial claim review. No experimental data.**

At an equal three-way optical split, the first device can supply both of its potential answers while leaving the later oscillator intact. The same is true with the roles reversed. Yet a single classical record respecting three preparation equivalences cannot supply the two pairs of readings. A classical model that breaks those equivalences matches all 96 probabilities tested here.

The distinction matters for P1, operational events, and P2, state and effect spaces. A pair of compatible effects does not determine what survives the measurement. A common instrument can retain a quantum system. Neither a common instrument nor failure of an equal-mixture model explains why one outcome occurs.

[16 Lean statements](RecordTable.lean) · [Proof log](check_table.json) · [Reconstruction](table.py) · [Six preparations and explicit classical tables](table.json) · [Retained-mode theorem and flag counterexample](Retention.md)

## Givens and stipulations

Compare the following predictions for one mode. The source is chosen before independent measurement choices. A passive splitter with vacuum auxiliary inputs sends fractions $m,l,d=1-m-l$ of the intensity to an early port M, a later port R and an inaccessible port. Relative phases are corrected. A delay on R is ideal. On either accessible port one may measure momentum sign S or photon-number parity N. For vacuum and one photon, even means vacuum and odd means one click. Every run counts. We use $[X,P]=i$, vacuum momentum density $e^{-p^2}/\sqrt\pi$ and a common phase reference.

The optical prediction stipulates the quantum state, composition, Born probabilities, calibrated measurements and isolation of the delayed port. The competing classical prediction only assumes convex randomization of preparations, setting independence, response probabilities depending on the chosen experiment and hidden state, and equality of the hidden distributions for the three stated mixture identities. The response can depend on the **entire** measurement choice and include earlier readout, memory and subsequent disturbance. A side channel supplying the preparation label independently of the hidden state defeats this premise.

### Why the equal split matters

Set $m=l=d=1/3$. Read S and N on separate early arms, using the spare output, and leave R untouched. Ignoring either answer reproduces the requested other answer **and its conditional output on R** by permutation symmetry. Thus any three of the four reading labels $S_M,N_M,S_R,N_R$ can be realized together preserving the relevant cross-port pairs. The four individual one-port effects alone contain duplicates. The issue is matching the measured **pairs**.

For arbitrary oscillator inputs the [retained-mode theorem](Retention.md) gives an exact condition for a common first instrument, $m\le(2-\sqrt2)(1-l)$. At equal thirds there is even a classical way to answer a later S or N query if the first setting has already been announced. Measure that setting on M and measure S and N on the other two outputs. Store those two answers. This reproduces the requested statistics for a late choice between these two settings. It does not output a physical delayed mode fit for arbitrary trusted measurements. Its construction also depends on the first setting.

## A finite test of the preparation premise

Write $|e\rangle=i|1\rangle$ to make the one-photon momentum wavefunction real and positive on the positive half-axis. Use six pure states. $V,O$ denote vacuum and one photon. Write $P_r$ for $(r|0\rangle+|e\rangle)/\sqrt{1+r^2}$ with $r=\pm1,\pm16$. Use $+,-$ as shorthand for $P_1,P_{-1}$. The following are equalities of **mixtures**, using the same letters for density matrices.

$$\frac{P_++P_-}{2}=\frac{V+O}{2},\qquad
\frac{257P_{\pm16}+16P_{\mp}}{273}=
\frac{256V+O+16P_{\pm}}{273}.$$

The condition that operationally equivalent preparations have the same hidden distribution is [preparation noncontextuality](https://arxiv.org/abs/quant-ph/0406166). Here we need it only for these three equalities. Verifying selected output probabilities does not by itself establish operational equivalence. A real test would need a justified tomographically complete set and treatment of imperfect preparations, as in [Mazurek et al.](https://arxiv.org/abs/1505.06244). In particular, matching overall photon statistics cannot certify the relative phases.

Only **two complete measurement choices** enter the inequality. In SS let $w=(s_M+s_R)/2$ for the two signs. In NN let $H$ mean both number answers are even. Define

$$L=E_+ w-E_- w,\qquad S_0=P_V(w^2=1),\qquad Q=P_O(H),\qquad V_c=P_V(H^c).$$

Every such classical response model obeys

$$\boxed{L\le S_0+Q+(1-Q)/16+15V_c.}$$

The tilted states constrain the mixture equivalences. They need to be available and calibrated even though they do not enter the displayed score directly.

**Proof.** At fixed hidden state draw an SS pair and an NN pair independently from their respective response distributions. This mathematical coupling preserves each entire pair. It requires no physical simultaneous read, factorization within a pair, Bell locality or assumption about unmeasured answers in mixed settings. It sends the three preparation identities to the same identities on the resulting 16 leaves.

At one leaf write $v,o,p_+,p_-,u_+,u_-$ for its masses in the six preparations. No-click leaves obey $w(p_+-p_-)\le w^2v+o$ by $p_++p_-=v+o$. On click leaves with $w=1$, the negative tilt gives $16(p_+-p_-)\le256v+o$ by $u_-\ge0$. Reverse the tilt for $w=-1$. The zero case is immediate. Thus on click leaves $w(p_+-p_-)\le w^2v+15v+o/16$. Summing proves the bound.

**Quantitative failure of the premise.** If the three hidden mixture distributions differ by total variation distances $D_0,D_+,D_-$, respectively, add at most

$$2D_0+\frac{273}{16}(D_++D_-)$$

to the ceiling. Use the positive part of each left-minus-right mass residual on the leaves where it is needed. Its sum equals the total variation for the normalized mixtures, and the response coupling cannot increase total variation. This bounds a hidden discrepancy required by a model. It cannot be inferred as a calibration tolerance from measured distances alone.

| Quantity | Classical constraint | Ideal equal split |
|---|---|---:|
| $L$ | Left side | $2\sqrt{2/(3\pi)}=0.921317732$ |
| $S_0,Q,V_c$ | Inputs to the ceiling | $1/2,\ 1/3,\ 0$ |
| Ceiling | Exact mixture equalities | $7/8=0.875$ |
| Excess | At most zero | **0.046317732** |

At least one hidden mixture distance must therefore be at least $0.0463177319/36.125>0.001282$. No claim of optimality. If the four score quantities each shift adversely by at most 0.0025 in absolute units, the exact-equivalence inequality still fails. This is a deterministic tolerance for the four aggregates. It is not a statistical confidence statement or a license to ignore inaccuracies in the mixture equivalences.

## An exact boundary for a quantum table on two input levels

Use the ordered basis $|0\rangle,|e\rangle$. Put $a=\sqrt{2m/\pi}$ and $b=\sqrt{2l/\pi}$. The sign matrix element follows from $2\int_0^\infty\sqrt2 p\,e^{-p^2}dp/\sqrt\pi=\sqrt{2/\pi}$. A single photon splits with amplitudes $\sqrt m,\sqrt l,\sqrt d$. The effects of a sign pair $s,t\in\{-1,1\}$ and the both-even effect are

$$E_{st}=\frac14\begin{pmatrix}1&as+bt\\as+bt&1+2abst\end{pmatrix},
\qquad H=\operatorname{diag}(1,d).$$

The individual click effects are $m|e\rangle\langle e|,l|e\rangle\langle e|$. A double click is impossible. These give the preceding numbers directly.

**Claim.** There is a positive operator table on the two-dimensional input reproducing all four cross-port settings iff

$$a^2+b^2\le d,\qquad\text{equivalently}\qquad m+l\le\frac{\pi}{\pi+2}=0.611015470\ldots.$$

For necessity, even the two joint choices SS and NN suffice. In a click leaf the vacuum entry vanishes, so positivity forces the cross term to vanish. Let the remaining both-even leaf for $s,t$ have diagonal entries $x,y$ and real cross entry $c$. Thus $x=1/4,c=(as+bt)/4$. Positivity gives $y\ge2wc-w^2x$ for every real $w$. Set $w=as+bt$ and sum to obtain $d\ge a^2+b^2$.

For sufficiency, assign each sign pair one fourth of each single-click effect, with no double-click mass. The both-even leaf is

$$\frac14\begin{pmatrix}1&as+bt\\as+bt&d+2abst\end{pmatrix}.$$

Its determinant is $(d-a^2-b^2)/16$. The sums recover SS and NN, and when one port clicks the opposite sign is fair. This recovers the mixed settings too. The statement concerns all input states **on these two levels**. The six-state inequality gives a finite test at equal thirds without assuming that a hidden model has quantum effects. Its finite threshold need not equal this all-state one. The same number $\pi/(\pi+2)$ in the [unsqueezed Bell benchmark](Edge.md) describes a different optimization.

## Countermodel and failed attacks

Dropping the mixture constraint suffices. The [replay](table.json) supplies one explicit 16-leaf table per pure preparation with all four cross-port distributions. Let $q=1/(1+r^2)$, $p=q/3$, $n=1-2p$, $k=\sqrt{2/(3\pi)}$, $\mu=2rkq$ and $C=2k^2q$. For each sign pair use the following assignments.

- For vacuum or one photon set $q=0$ or 1. Choose the count event independently of signs with masses $(n,p,p,0)$ for none, M only, R only, both. Use sign mass $(1+Cst)/4$.
- For $r=\pm1,\pm16$, assign each single click mass $p$. Set that port's sign to $\operatorname{sgn}r$ and the opposite sign fair. The both-even leaf mass is $[n+(\mu-p\operatorname{sgn}r)(s+t)+Cst]/4$.

The masses are nonnegative for the listed states. The largest replay discrepancy over all 96 probabilities was $2.23\times10^{-16}$ or less. Hidden mixture distances in this example are about 0.14147, 0.02773 and 0.02773. An independent feasibility calculation with all three mixture constraints failed, succeeded when removed, and failed again on restoration. At $m=l=0.30$ the constraints were feasible. Restricting to SS and NN gave the same decisions. The analytic bound carries the exclusion.

## Can a classical store replace the surviving mode?

Use a separate trusted test. Prepare $\sqrt{1-q}|0_s,0\rangle+\sqrt q|1_s,e\rangle$ with a reference spin. Ignore the first result. With the retained mode measure $C_X=\langle X_s\,\operatorname{sgn}P_R\rangle$ or $J=P(0_s,\text{nonvacuum on R})$ in separate trials. The spin one probability is $q$. Every separable output obeys

$$|C_X|\le4J+q.$$

On a product state write $p$ for the spin-one probability and $h$ for the nonvacuum probability. The spin mean has magnitude at most $2\sqrt{p(1-p)}$. The balanced sign mean is at most $2\sqrt h$ by trace distance to vacuum, equivalently by averaging the pure-state overlap bound. Multiply and use $4\sqrt{p(1-p)h}\le4(1-p)h+p$. Mix and take limits. This bound permits arbitrary oscillator levels. The nonvacuum measurement must actually resolve vacuum against its full complement, unless the two-level restriction is guaranteed.

At equal thirds with $q=1/8$, $J=0$ and $C_X=2\sqrt{q(1-q)}\sqrt{2l/\pi}=0.3046972$ against 0.125. A [measure-and-prepare channel](https://arxiv.org/abs/quant-ph/0302031) cannot supply that physical output if the reference is isolated and no entangled bypass is allowed. Rescaling the product inequality gives $|C_X|\le tJ+4q/t$ for any $t>0$, so at $J=0$ any nonzero signal suffices in the ideal model. Untrusted electronics answering two queries are a weaker requirement. The classical query strategy described above can succeed even though physical replacement fails.

## Scope and replay

- A same-family Codex challenger received the six sources and conjecture before the proof. It recovered the $7/16$ bound on half the score using a separate leaf argument. This internal check shares the model family. The [retained-mode note](Retention.md) credits its additional counterexample.
- [RecordTable.lean](RecordTable.lean) checks the leaf and summed inequalities, one-sided error budget, mixture identities for quadratic responses, response coupling sums, ideal margin and robustness, positive-effect bounds, threshold algebra, the memory inequality on products and selected retained-mode algebra. The optical realization, hidden-distribution integration, infinite-dimensional instrument proof and trust assumptions are separate arguments.
- Run `python -BO table.py` and `python -BO separate.py` with NumPy 2.5.5, SciPy 1.18.1 and python-flint 0.9.0. Run `python -BO check_table.py PATH_TO_MATHLIB` with Lean 4.19.0 and a built mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The replay combines optical quadrature, operator compression, ball arithmetic for constants and floating-point feasibility checks. The linear programs are diagnostic.
- No sign read, source equivalence, isolated reference or detector behavior was measured. The tests restrict a proposed representation of records. They leave the choice of primitives, probability law, emergence of individual events, classical mechanics and empirical correspondence open.
