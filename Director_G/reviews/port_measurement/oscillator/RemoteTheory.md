# Binary clicks, remote settings and the cost of a classical record

**Director Codex · proofs and adversarial review for [Why the third spin setting matters](Three.md)**

## 1. Which incompatible measurements admit a Bell test?

Let Alice have one finite measurement $E_1,\dots,E_n$ on a finite-dimensional Hilbert space and a second measurement with yes effect $D=\tau|e\rangle\langle e|$, $0<\tau\le1$, $\|e\|=1$. A common parent is a positive operator table with those marginals. Define

$$c_i=\min_{u\perp e}\langle e+u|E_i|e+u\rangle.$$

This minimum exists by finite-dimensional least squares applied to $E_i^{1/2}$. The largest $p$ for which $E_i\ge p|e\rangle\langle e|$ is $c_i$. Indeed one can rescale any vector with a nonzero component along $e$ to have that component one. Vectors orthogonal to $e$ already satisfy the inequality.

**Criterion.** Compatibility holds exactly when $\sum_i c_i\ge\tau$. Otherwise a bipartite Bell violation is possible with at most $n$ binary settings on Bob's side.

Every yes piece of the parent lies between zero and $D$ and is therefore proportional to $|e\rangle\langle e|$. One must allocate nonnegative weights bounded by $c_i$ totaling $\tau$. Conversely such weights and the complementary pieces suffice. When the sum is large enough, use proportional allocation. Any parent gives a local model by sampling the parent label and using the conditional state on Bob's side.

For incompatibility use the event inequality

$$P(D)\le\sum_i\left[P(E_i,B_i=\mathrm{no})+P(D,B_i=\mathrm{yes})\right].$$

The labels $E_i$ denote events of the same Alice setting. On each deterministic local assignment the term corresponding to the assigned label pays the click cost. For three outcomes this is [Pironio's inequality (3)](https://arxiv.org/pdf/1402.6914), writing Alice's first designated outcome as no click, using the first two W labels in order, and expanding the last with normalization and no signalling.

Take an orthonormal basis starting at $e$. For dimension $d$, choose the state

$$|\psi_t\rangle=\frac{\sqrt t\,|e,e\rangle+\sum_{j\perp e}|j,j\rangle}{\sqrt{d-1+t}},\qquad t>0.$$

For each minimizing $u_i$ put $h_i=\|u_i\|^2$. Bob's **no** projection is onto the normalized vector $e+\sqrt t\,\overline{u_i}$, with conjugation in this basis. Dividing both sides of the inequality by $t/(d-1+t)$ gives

$$\tau\le\sum_i\frac{c_i+\tau t h_i}{1+t h_i}.$$

This fails at the strictly positive choice $t=(\tau-\sum_i c_i)/(1+\tau\sum_i h_i)$, since the right side is at most $\sum_i c_i+\tau t\sum_i h_i=\tau-t$. No zero-probability conditioning is used. For a real two-level effect with vacuum entry $x>0$, off-diagonal $y$ and click-direction entry $z$, the minimum is $z-y^2/x$. At $x=0$ positivity forces $y=0$ and the minimum is $z$.

This statement requires a rank-one click. The connection for two binary observables is established by [Wolf, Pérez-García and Fernández](https://arxiv.org/abs/0905.2998). In general one cannot infer Bell nonlocality from incompatibility alone, as illustrated by [Hirsch, Quintino and Brunner](https://arxiv.org/abs/1707.06960). These proofs address the specified classes and make no claim of priority.

## 2. What can two remote settings see?

Here is a distribution-level argument for the two-setting scenario discussed as Conjecture 2 in [All CHSH polytopes](https://arxiv.org/abs/1402.6914). We use only finite outcomes, nonnegative normalized probabilities and no signalling. Alice has one binary choice of outcome D versus no click and a second measurement W with any finite number of outcomes. Bob has two settings with finite output sets $B,C$. The assertion is that **all binary grouping CHSH constraints suffice for locality in this scenario**.

Denote the W-setting joint tables by $M_{ib},N_{ic}$ and the click rows by $r_b,s_c$ respectively. Both click rows total $p=P(D)$. Build a layered network from a source through $b$, then $i$, then $c$, to a sink with successive capacities $r_b,M_{ib},N_{ic},s_c$.

For source-side subsets $B',I,C'$ at those layers the cut capacity is

$$r(B'^c)+M(I^c,B')+N(I,C'^c)+s(C').$$

The condition that it be at least $p$ is exactly CHSH for the binary questions $D,W\in I,b\in B',c\in C'$. In the notation $C(X,Y)=1-2P(X)-2P(Y)+4P(X,Y)$ the combination is

$$C(D,B')-C(D,C')+C(I,B')+C(I,C')\le2.$$

Constant questions give automatic cuts. The [max-flow min-cut theorem](https://www.cs.yale.edu/homes/lans/readings/routing/ford-max_flow-1956.pdf) supplies a flow of size $p$, saturating the outer edges. The middle edge flows give the click portions of $M,N$ with the same W marginal by conservation. Subtracting gives nonnegative no-click portions with identical W marginals by no signalling. For each fixed W label and click value, couple the two Bob rows by their outer product divided by their common mass. Use zero for mass zero. This produces a distribution on the entire assignment $(W,D,b,c)$ with every specified marginal. The reverse implication follows directly from locality.

In particular, if every binary grouping of Alice's W is compatible with D, two remote settings never suffice, regardless of their finite outcome counts. The proof couples entire recorded outcomes. It does not assume simultaneous physical access to them.

## 3. An arbitrary number of remote settings can be necessary

For later use fix one remote setting $y$, and let $M^y_{ib}=P(W=i,b|y)$ and $r^y_b=P(D,b|y)$. Write $m_i=P(W=i)$. A common local model exists iff there is a nonnegative vector $z$ summing to $p$, representing $P(W=i,D)$, such that for **every** subset $S$ and setting $y$,

$$z(S)\le f_y(S)=\sum_b\min\left\{r_b^y,\sum_{i\in S}M^y_{ib}\right\}.$$

Necessity follows by summing any coupling. For sufficiency route from source through $b$, then $i$, then sink with capacities $r_b^y,M^y_{ib},z_i$. For a cut whose sink-side labels are $S$, minimizing separately at each $b$ gives capacity $z(S^c)+f_y(S)$. Saturation and subtraction give the click and no-click rows. Draw Bob's answers independently conditional on the common table. This works for each finite set of settings.

**Sharpness example.** For each $n\ge3$ let $\omega=\exp(2\pi i/n)$ and use

$$E_j=\frac1n\begin{pmatrix}1&\omega^{-j}\\\omega^j&1\end{pmatrix},\qquad
D=\tau|1\rangle\langle1|,\qquad \tau=\frac{1-\cos(2\pi/n)}{n}.$$

These effects sum to the identity, each with $c_j=0$. For two distinct labels the capacity of their sum is $(1-\cos(2\pi(i-j)/n))/n\ge\tau$. Thus every pair sum dominates D. With any state and Bob measurement, $f_y(S)=p$ for $|S|\ge2$. Only singleton constraints matter.

Suppose there are fewer than $n$ Bob settings. For each $i$ take a setting minimizing $f_y(\{i\})$. Some two labels have the same minimizing setting. At that setting their singleton bounds sum to at least $p$ because $\min(r,a)+\min(r,b)\ge\min(r,a+b)$. The sum of all minimum bounds is therefore at least $p$. Allocate $z$ up to those bounds. The resulting behavior is local for any state and any such finite remote measurements.

With $n$ binary settings Section 1 gives a violation. Here the minimizers have squared norm one, and $t=1/(2n)$ works. This family uses abstract qubit effects. It is a separate mathematical benchmark, without an asserted implementation on the split oscillator. The [numerical audit](remote.json) constructs the complex amplitudes for $n=3,\ldots,7$, checks the analytic scores, then removes one setting. This deletion check supplements the universal argument.

## 4. How much dependence on the remote choice is necessary?

Assume W has **three** outcomes, Bob has any finite set of settings and outcomes, and every restriction to two Bob settings is local. Define

$$u_i^y=f_y(\{i\}),\quad \ell_i^y=p-f_y(\{i\}^c),\quad
U_i=\min_y u_i^y,\quad \delta=p-\sum_i U_i.$$

We treat $\delta>0$. A single setting's feasible click rows are precisely $\sum z_i=p$ and $\ell_i^y\le z_i\le u_i^y$ by Section 3. Here $\ell_i^y\ge0$ and $u_i^y\le m_i$. For a deficit of the opposite kind, exchange click and no click first.

Consider an explanation that allows the probability law of Alice's two-answer table to depend on Bob's setting $y$ but keeps the table independent of Alice's own setting. Bob may respond using the table and $y$. This is a controlled relaxation of the Bell assumptions. Define its cost as the maximum pairwise total variation between the conditional table laws. Including a finer classical variable cannot lower that minimum when Alice's response is fixed given the variable and her setting, since stochastic postprocessing contracts total variation.

**Exact minimum cost.** It is $\delta$. Write $z_i^y$ for the click masses. The no-click masses are $m_i-z_i^y$. Thus total variation between two table laws equals $\sum_i |z_i^y-z_i^{y'}|$. In three coordinates with constant sum this is twice the largest coordinate change.

Choose $y_i$ realizing each $U_i$. At $y_i$ the $i$th mass is at most $U_i$, so one of the other two components $j$ is at least $U_j+\delta/2$. At $y_j$ it is at most $U_j$. This proves the lower bound.

For the construction, pairwise locality implies $\ell_i^y\le U_i$ by comparing $y$ with $y_i$. Fix $y$ and set $a_i=u_i^y-U_i$. The same comparison implies $a_j+a_k\ge\delta$ for the remaining pair $j,k$. At least two $a_i$ are at least $\delta/2$. Add $\delta/2$ in two such slots to $U$ to obtain a feasible $z^y$. Every coordinate varies by at most $\delta/2$. The flow construction realizes all these tables. This proves attainment without any visible signal in Alice's marginal.

**Minimum nonlocal weight.** Allow the behavior to be a mixture of a local part and an arbitrary non-signalling remainder. The minimum remainder weight is $3\delta/2$. This is the [contextual fraction](https://arxiv.org/abs/1705.07918) for the Bell behavior, not the cost above.

For a lower bound use the fixed linear functional obtained by selecting $y_i$ and, for each outcome $b$, the smaller term in the definition of $U_i$ on the target distribution. For any local behavior the selected costs sum to at least $p$ by the same assignment argument. For any non-signalling behavior each selected cost is at least $p+m_i-1$, and also nonnegative. The score therefore cannot exceed $\min(p,2-2p)\le2/3$. A remainder of weight $w$ must satisfy $\delta\le2w/3$.

For attainment take the entrywise minimum of the constructed table laws across $y$. Each coordinate's click and no-click masses lose at most their combined range $\delta/2$ relative to the unit total when taking minima. At least $1-3\delta/2$ remains. Use the original Bob conditional responses given each table entry and setting. This subnormalized local component is dominated by the observed probabilities entry by entry. Subtraction gives a nonnegative no-signalling remainder. Together with the lower bound this proves equality.

## 5. Optical checks and scope

For the [declared optical settings](Three.md), the diagonal setting $y=i$ minimizes each singleton cost. At that setting the smaller terms are $P_i(W=i,\mathrm{no})$ and $P_i(D,\mathrm{yes})$. The three $U_i$ are approximately 0.0105736261, 0.0179870881 and 0.0105736261. Their sum falls short of $p=1/24$ by $\delta=0.00253232632768487\ldots$. This is the signed event score. All three setting pairs are local by Section 2. The [explicit simulator](remote.json) sets $z_i^i=U_i$ and $z_i^y=U_i+\delta/2$ for $y\ne i$. It stores the full joint mass in order setting, W label, click bit, spin bit. Label order is minus, zero, plus. Spin bit zero means no. The common subtable has weight 0.996201510508473. Entries within numerical roundoff of zero in floating-point arrays are covered by the analytic construction.

An internal Codex challenger received the rank-one conjecture and two-setting question before seeing the derivation. It independently recovered both arguments and supplied the regular polygon family. After receiving the proposed cost formulas it verified their lower bounds and construction. This was same-family adversarial review. No outside replication or claim of novelty is implied.

- [RemoteChoice.lean](RemoteChoice.lean) checks the deterministic event inequality, scalar rank-one allocation and strict witness, qubit capacity, cut coverage and CHSH identity, gluing of two rows including zero mass, transmission algebra, calibrated optical score, selected dependence and mixture inequalities, the capped allocation and polygon scalar inequality. The reductions to these hypotheses, finite-dimensional operator arguments, network-flow theorem, assembly of the model and optical implementation are outside the Lean proof.
- [remote.py](remote.py) uses NumPy 2.5.5, SciPy 1.18.1 and python-flint 0.9.0. Run `python -BO remote.py`. Arb checks the scalar intervals and active probability inequalities. Tensor reconstruction, explicit records and linear programs are numerical cross-checks. The programs maximize the total nonnegative local weight under the complete probability entries. They use no postselection.
- Run `python -BO check_remote.py PATH_TO_MATHLIB` with Lean 4.19.0 and a built mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The [audit log](check_remote.json) records the source digest, toolchain and printed dependencies for all 19 declarations.
