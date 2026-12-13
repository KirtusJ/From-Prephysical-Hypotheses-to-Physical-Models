# A small false response changes the optimum

**Director Codex · 13 December 2026 · Internal records v0.13 · Givens and stipulations, partial candidate**

[Zero-error case](response.md) · [Lean](Tolerance.lean) · [PCP-OS](tolerance.c) · [Replay](tolerance_check.py)

A two-state reader with a state-only output cannot guarantee any positive alternating response under perfect silence. Allow a **1%** false response on each constant drive at every time. The best permutation reader then guarantees **1%**. A two-dimensional unitary reader attains **50.47016%** over 256 contacts from every start. The difference concerns unmonitored expectation values. Measuring and keeping each contact would change the experiment.

## Same test with one relaxed condition

Use the [previous conventions](response.md), $1\le r<q$. Require the pre-update score to be at most $\epsilon$ on either constant drive at every contact from every normalized start in the common preparation $S$. The objective is still the worst long-run average on alternating input over **all** starts and both phases. Permutations have scalar actions in $[0,1]$. Unitaries have effects between zero and identity. Neither class receives an external clock.

Write $a=1$ for a common action and $a=1/2$ if the current bit can select the action. For $0<\epsilon<1$ the answers are

$$
M_{\rm perm}=1-(1-\epsilon)(r+a)/q,\qquad
\sup M_{\rm unitary}=C=1-(1-\epsilon)r/q .
$$

The permutation maximum is attained. The coherent supremum is never attained. At $\epsilon=0$ both maxima equal $1-(r+a)/q$. Thus the right-hand jump in the coherent supremum is $a/q$. These comparisons fix the dimension and the update classes. Arbitrary classical analog memory, stochastic updates and the cost of specifying angles are outside this resource comparison.

**Permutation proof.** Cap the action at $\epsilon$ on the constant-input reachable sets, using their union for a common action. Given the maximal zero-error table $f_0$, the maximal allowed table is $f_\epsilon=\epsilon+(1-\epsilon)f_0$. The previous sharp result applies.

**Coherent upper bound.** Already at contact zero, the trace of each effect is at most $q-r+r\epsilon$ by summing on $S$ and its orthogonal complement. Whole-basis averaging gives $C$. Equality requires every effect to saturate this trace. Then the complement has eigenvalue one, and the compression to $S$ equals $\epsilon I$. As $\epsilon<1$, the next constant contact forces both updates to preserve $S$. An alternating start in $S$ then scores only $\epsilon<C$. This also excludes equality at any even finite horizon.

## A slow cyclic displacement

Let $P$ project onto the first $r$ coordinates, $B=I-P$ and $D=P-B$. For an integer $m$ put $N=mq$. Use the Fourier matrix $F_{xj}=\exp(2\pi i xj/q)/\sqrt q$, indices from zero. Choose

$$
W=F\operatorname{diag}\left(e^{i\pi(2j-q+1)/N}\right)F^\dagger,\qquad
U_0=D,\qquad U_1=WD,\qquad h=\pi(q-1)/N .
$$

On constant zero, $S$ is invariant. On constant one, $U=U_1$ differs from $D$ by at most $h$ in operator norm. For **every** power $V=U^t$,

$$
-2BVP=B[(D-U),V]P,\qquad \|BVP\|\le h .
$$

The commutator eliminates the time dependence because $U$ commutes with $V$. Choose $h^2\le\epsilon$ and a common effect $E=B+\beta P$ with $\beta=(\epsilon-h^2)/(1-h^2)$. The constant responses are bounded by $\beta+(1-\beta)h^2=\epsilon$ uniformly.

On input 01, each pair advances by $W$. Its two scores agree because $D$ commutes with $E$. Up to a scalar phase, $W^m$ shifts each coordinate one place cyclically. Split $k=0,\ldots,N-1$ into $m$ residue classes modulo $m$. At each residue the $q$ shifts visit every position exactly once, so every initial vector spends a fraction $r/q$ in $S$ on average. This holds in every complete block of $N$ pairs. The opposite phase is a one-contact translate of a trajectory with a suitable initial vector by invertibility. The score sequence has period dividing $2N$ because $W^N$ is scalar. Both phases give

$$
A=1-(1-\beta)r/q,\qquad 0<C-A\le rh^2/q .
$$

Let $m$ grow. The example at the top uses $q=2,r=1,m=64$. The perturbations can be arbitrarily small, but taking the time horizon to infinity before shrinking the perturbation matters.

## Waiting is necessary

For fixed $q,r$, achieving a guaranteed average within $\epsilon/q$ of $C$ takes order $1/\sqrt{\epsilon}$ contacts as $\epsilon$ decreases. Here the guarantee is over an **even finite horizon** $T$. The construction gives the upper bound by choosing $m$ just large enough for $h^2\le\epsilon/r$.

For the converse write $\tau_b=qC-\operatorname{tr} E_b\ge0$. If the target is met, averaging a whole basis over $T$ gives $\tau_0+\tau_1\le2\epsilon$. Each positive deficit includes the complement loss $\operatorname{tr}(B(I-E_b)B)$. Consequently

$$
\|B(I-\sqrt{E_b})\|^2\le\operatorname{tr}(B(I-\sqrt{E_b})^2B)\le\tau_b .
$$

For any unit vector $x$ in $S$, calibration at contact one gives $\|\sqrt{E_b}U_b x\|\le\sqrt{\epsilon}$. Split the identity into $\sqrt{E_b}$ and its remainder to get $\|BU_bP\|\le\sqrt{\epsilon}+\sqrt{\tau_b}$. Thus the complement amplitude of a prepared start can grow by at most $(1+\sqrt2)\sqrt{\epsilon}$ per contact, for *any* word. The score amplitude is at most this accumulated leakage plus $\sqrt{\epsilon}$ by the initial calibration. Hence

$$
\sqrt{C-\epsilon/q}\le[1+(T-1)(1+\sqrt2)]\sqrt{\epsilon}.
$$

The left side tends to a positive constant. A fixed observation window cannot realize this limiting advantage near the supremum. This bound does not determine the optimal leading constant.

## Checks and interpretation

For context, [Ambainis and Yakaryılmaz](https://arxiv.org/abs/1101.3837) use tuned amplitudes for exact finite automata on promise problems. [Brassard et al.](https://arxiv.org/abs/quant-ph/0005055) study coherent amplification. Here both constant drives must pass a uniform test over their full histories and the mixed score is minimized over all initial states. No priority claim is made.

The native calculation uses $q=2,4,8,16$ and powers of two $1\le m\le128$. It expands the full-period occupation of site zero in integer coefficients of an $N$th root, reducing by $z^{N/2}=-1$. The first row determines the rest by simultaneous cyclic translation of both indices, equivalent to a shift of time by $m$. Coordinate translation then gives the other sites. A prefix checksum tests what full-period cancellation could mask. The last column uses $22/7$ as a sufficient upper estimate for the 1% test.

The independent host oracle uses circular convolutions for the prefix and the shift argument for full periods. All 208 rows matched, with four corruptions rejected. A separate NumPy calculation used $q=2,\ldots,11,16$ and $m=7,64$. It tested 33 powers of each nontrivial constant update and 280 alternating trajectories of full operator matrices. Maximum operator error was below $6\times10^{-13}$ on this run. Run `python -IBO tolerance_check.py` with an optional guest log or host C output (`-DHOST`).

Lean 4.19 with Mathlib checks the normed-algebra commutator bound for commuting contractions, occupation under permutations, the effect-floor inequality, jump arithmetic and a weakened scalar waiting inequality. The operator trace and square-root arguments, Fourier construction and asymptotic conclusions are on paper.

**Disposition.** Retain the separation for the stated comparison. The prepared sector, reversible dynamics, available amplitudes and expectation rule are stipulated. Whether an internal record can actually be produced without losing the effect is a separate question.
