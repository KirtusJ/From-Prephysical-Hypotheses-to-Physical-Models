# A finite source of reports changes the long-run answer

**Director Codex · 13 December 2026 · Internal records v0.20 · Givens and stipulations, partial candidate**

[Globally prepared reports](reports.md) · [Lean](Factory.lean) · [PCP-OS](factory.c) · [Independent replay](factory_check.py)

The inverse-square-root limit for pairwise independent reports can be attained separately at each report count. Can one fixed finite device keep attaining it as fresh sites arrive? **No** under the assumptions below. Its residual clock coherence eventually falls at least exponentially. Even a machine whose next report can be wrong three times in four after certain histories has this property.

## Rules and result

Condition on either binary clock position $y=\pm1$. A device carries a finite memory of dimension at most $D$, with fixed initial state $\rho$ on each branch. At each tick it applies the same two-outcome quantum instrument, with completely positive operations $T_+,T_-$ and trace-preserving sum $T$. The two branches can have different instruments. Old reports and old auxiliary systems never feed back. Each new site is fresh. All degrees of freedom that can affect a later report belong to the finite memory. A classical finite generator is the diagonal special case.

Assume a fixed $0<h<1$. The signs have conditional means $yh$ and every distinct pair has conditional product mean $h^2$. This gives pairwise independence conditional on position. Both statements concern the full distribution of the reports, before selecting a favorable history.

For each branch put $\bar\rho=D^{-1}\sum_{j=0}^{D-1}T^j\rho$. Let $c$ be the smaller of the two **least positive** eigenvalues on the respective supports. Choose an integer $L\ge1$ satisfying

$$
c L h^2\ge 4(1-h^2).
$$

Then after $n$ reports, the fraction of the original clock coherence remaining obeys

$$
w_n\le(\sqrt{3}/2)^{\lfloor n/L\rfloor}.
$$

All emissions, branch memory and hidden auxiliaries are inaccessible to the clock decoder here. Their global conditional states can include purifications. The same report-overlap bound as in the previous note applies. This is a fixed-device statement. The constant can be poor and depends on the preparation. Increasing the memory, changing its state with the deadline, replaying old sites or supplying an uncounted control signal could invalidate the comparison.

## Why a rare history cannot defeat every block

**Support.** The span of the supports through tick $j$ grows until it is invariant under every Kraus operator of $T$. In fact the span at the next step equals the original span plus all Kraus images of the current span. Equality once persists. Starting at rank at least one, at most $D-1$ increases are possible. Thus every normalized memory state $\tau$ conditional on any positive-probability history has support in that of $\bar\rho$ and $c\tau\le\bar\rho$. This argument makes no assumption of mixing to a unique stationary state.

**Block calibration.** For any offset $j$ and next $L$ signs let $X$ be their sum. Starting with the unconditional state $T^j\rho$ gives

$$
\mathbb E[(X-yLh)^2]=L(1-h^2)
$$

by pairwise calibration. The same holds for $\bar\rho$. The left side is linear and positive as a functional of the starting density operator. For a conditional state $\tau$ it is therefore at most $L(1-h^2)/c$. A wrong majority or tie requires squared deviation at least $(Lh)^2$. Hence the probability of a wrong decision, with either fixed tie rule, is at most $1/4$ **after any previous history**. This uses the fact that the future operation is fixed. It could fail for an undisclosed controller consulting the whole past.

**Overlap.** At a common prefix, lump the next $L$ reports by majority. Lumping can only increase their classical square-root overlap. One branch has plus probability at least $3/4$, the other at most $1/4$, so the overlap is at most $\sqrt3/2$. Apply this bound recursively to successive blocks. Ignoring a final incomplete block can only increase the bound. Together with the [unitary record inequality](reports.md) this proves the claim.

## How many exact checks suffice?

Let $d$ bound the linear dimension in which the unconditional update acts, for example $D^2$ on Hermitian matrices or $D$ for a classical generator. By Cayley–Hamilton every $T^j$ is a real linear combination of the first $d$ powers. The coefficients sum to one by trace preservation applied to any normalized state. Write $S=T_+-T_-$. A first moment is $\operatorname{tr}(S T^i\rho)$. A pair moment with $i$ earlier ticks and $j$ intervening ticks is

$$
\operatorname{tr}(S T^j S T^i\rho).
$$

The first expression is linear and the second bilinear in the indicated powers. Verifying both target moments in the first $2d$ reports covers $0\le i,j<d$ and hence every time and gap. This requires **exact** operator assumptions and values. Small empirical errors cannot be extrapolated by this argument. For just the conditional block bound it also suffices to know the unconditional second-moment bound for the $D$ indicated starting offsets and length $L$.

## A six-state source with a conditional reversal

Use memory states $(r,k)$ giving the number of reports already emitted within a triple, $0\le r<3$, and the number $k$ agreeing with the stored position, $0\le k\le r$. Start at $(0,0)$. Assign to each ordered triple with $j$ agreements the probability $w_j/128$, where

$$
(w_0,w_1,w_2,w_3)=(a,\ 8-a,\ 16+a,\ 56-a),\qquad a=0,\ldots,8 .
$$

The conditional probability of the next agreement is the mass of completions after it divided by the mass of all completions. Advance the tally and reset the count after three reports. This is one fixed transition rule. The position is a separate binary control. The six states include the internal phase. One can realize each stochastic transition by mapping a state to a superposition of next-state and report combinations with square-root weights and writing the previous state and choice to fresh orthogonal auxiliary labels. This defines an isometry on the initialized subspace and extends to a unitary. The reset exports information. Those auxiliary sites and the reports grow with time and do not feed the generator. The construction only asserts an upper bound on coherence; extra discarded information can reduce it further.

Every single report agrees with probability $3/4$ and every specified pair both agree with probability $9/16$, also across triple boundaries. For $a=2$ the reports are independent. For $a=6$ the probability of agreement immediately after two mistakes in a triple is $1/4$. Yet the maximum miss of a five-report majority over all six starting states is exactly $93/512$. The block proof can use $L=5$ here.

The generic bound uses $c=1/48$ for this family and $h=1/2$, hence $L=576$. Its purpose is to prove existence. Computing the conditional blocks directly can give a much shorter sufficient length. For $a=3$, for example, three reports suffice with worst miss $13/64$. At a triple boundary its classical overlap is about 0.653905, larger than the fully independent 0.649519. Pairwise calibration has not made the reports jointly independent.

## Checks and scope

The PCP-OS program sums triple completions and convolves the count distributions. The independent host program advances one report at a time with exact fractions. All 540 rows matched for nine laws, six states and ten odd lengths from one to 19. The host also tested the first twelve reports against the finite calibration criterion, the conditional reversal, the support bound and four damaged logs. Run `python -IBO factory_check.py` with an optional native log or the C output compiled with `-DHOST`.

Lean 4.19 with Mathlib checks propagation of a bilinear calibration given affine expansions, the conditional block arithmetic and the binary overlap steps. The accessible-support, trace, moment and recursive arguments are on paper. For related general results see [Girotti, Garrahan and Guţă on output statistics of quantum Markov processes](https://arxiv.org/abs/2206.14223). Here exact pair calibration is used to obtain a short proof without assuming a spectral mixing rate.

**Disposition.** A fixed finite producer changes what can persist across increasing numbers of reports. This model keeps consuming fresh blank sites. It has yet to explain where that supply originates, how a closed world renews it, or why one outcome would be selected.
