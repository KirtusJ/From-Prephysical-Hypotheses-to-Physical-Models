# How many planes must one interaction touch?

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**

[Uniform read-time experiment](mean.md) · [Lean](RecordArity.lean) · [Guest](arity.c) · [Replay](arity_check.py)

The [three-plane construction](mean.md) used a separate rotation on one plane. Removing that rotation changes what can be hidden. With only genuine pair terms, three planes cannot hide **any** positive contrast from every proper part after uniform long-time averaging. Four planes can hide the full allowed contrast. Five or more cannot reach that maximum with pairs alone.

More generally, when one-plane terms are allowed, the **minimum interaction order** needed to attain the maximum for $n\ge3$ is

$$
\boxed{k_{\min}(n)=\lceil n/2\rceil.}
$$

Here order counts the largest number of planes on which one term in a fixed generator acts nontrivially. It does not count the number of operations in a sequence, connectivity, physical range or the number of factors in the readout. The lower bound applies even to overlapping terms. Two disjoint terms suffice for attainment.

## Premises

Take $n$ two-dimensional real planes, $N=2^n$. Initialize $A,B$ in $|00\rangle$ and every additional plane independently in $I/2$. Use $D=Z_AZ_B$, $S=Z_A+Z_B$, and $Q=-J_AJ_B$. The sign dephasing is $\mathcal D(M)=(M+QMQ)/2$. The initial state is $(I+D+S)/N$.

Allow one real skew generator $G$ held constant on the entire system. Retain the uniform long-time mean $\rho$ of the freely evolved input, with no timing information or extra readout registers. Compare it with $\mathcal D(\rho)$ and require **every proper marginal** to agree. The comparison is made after the evolution. Write $d$ for global trace distance and $\ell$ for the largest proper distance.

Expand real matrices in tensor words from $I,X,Z,J$, with $J=XZ$. Weight counts nonidentity factors. A real skew generator has an odd number of $J$ factors per word. A symmetric matrix has an even number. The expansion is orthonormal for $\langle A,B\rangle=\operatorname{tr}(A^{\mathsf T}B)/N$. Below $\|\cdot\|$ denotes this normalized Frobenius norm. Weight at most $k$ is equivalent to a sum of terms each supported on at most $k$ planes. For background on operator paths built from nonzero commutators see [Cao, equations 9–11](https://arxiv.org/pdf/2012.06544#page=5).

## What saturation forces

Set $H=N(\rho-\mathcal D(\rho))$ and $E=N\mathcal D(\rho)-I-D/2$. Every word in $H$ has weight $n$. Indeed, a term missing any given plane would survive tracing that plane, and the remaining words are linearly independent. The $Q$-even and $Q$-odd parts are orthogonal.

The long-time projection identity from the [three-plane proof](mean.md#why-the-bound-applies-to-every-fixed-generator) gives

$$
\|E\|^2+\|H\|^2=1/4,\qquad 4d^2\le \|H\|^2.
$$

For the first identity, project $D+S$ onto the stationary subspace. Its projection is $D/2+E+H$. The inner product with $S$ vanishes by evenness of $D/2+E$ under $Q$ and full weight of $H$. Expand the squared norm and cancel the $D,E$ cross term. The second inequality follows from the singular values of $H$. Thus $d\le1/4$. Equality requires $E=0$ and every singular value of $H$ equal to $1/2$.

## The order bound

At equality stationarity requires $[G,D]/2+[G,H]=0$. Two simple support counts separate the terms.

- A nonzero commutator with $D$ must overlap its two sites. Its weight is at most $k+1$.
- Multiplication of a full word by a generator word of weight at most $k$ can cancel at most $k-1$ letters in a nonzero commutator. At least one overlapping letter must be different and noncommuting. The output weight is at least $n-k+1$.

If $n>2k$, the two weight ranges are disjoint. Both commutators must vanish. But $[G,D]=0$ preserves the initial expectation of $D$, namely 1. The proposed saturating output has expectation $1/2$, a contradiction. This argument handles degeneracies of $G$ without choosing a spectral basis.

For exact hiding below saturation, the same orthogonality gives $\|[G,D]\|/2\le\|[G,E]\|\le2\|G\|_{\rm op}\|E\|$. Therefore for $G\ne0$ and $n>2k$,

$$
d^2 \le \frac1{16}-\frac{\|[G,D]\|^2}{64\|G\|_{\rm op}^2}.
$$

If the numerator vanishes, conservation forces $\langle E,D\rangle=1/2$ and hence $H=0$. This is a generator-dependent penalty. The count alone does not determine the best smaller signal for a given $k$.

## A construction for every size

Split into two groups, one containing $A$ and one containing $B$ and a further plane $C$. Give the first group $\lfloor n/2\rfloor$ planes. Write $X_L$ and $X_R$ for the products of $X$ on the leftover planes of each group after removing $A,B,C$. Use

$$
P=J_A X_L,\qquad R=X_B J_C X_R,\qquad G=P+R .
$$

They commute and both square to $-I$. In the evolved density, $Z_A$ rotates into $-X_A X_L$ and $Z_B$ into $-J_BJ_C X_R$, at equal angular frequency. Both first moments average to zero. The initial product gives

$$
N\rho=I+\tfrac12(D+U),\qquad U=X_A J_B J_C X_L X_R .
$$

The real symmetric involution $U$ is reversed by $Q$ and has full support. Hence $\ell=0$ and $d=1/4$. The two disconnected groups share a time variable. A joint read of $J_BJ_C$ and ordinary $X$ reads elsewhere recover the contrast. For four planes this is simply $J_A X_L+X_BJ_C$ with a single plane in $L$. Both terms are existing recorder generators. There is no extra onsite term.

## A stronger obstruction without onsite rotations

Suppose every generator word has **even** weight. This includes every real skew pair term after excluding all hidden one-plane components. Let $\mathcal R$ be conjugation by $J^{\otimes n}$. It flips $X,Z$ and preserves $I,J$. Thus it reverses $G$, since the number of $J$ factors in a skew word is odd. The infinite-time projection $\Pi$ commutes with $\mathcal R$. Replacing $G$ by $-G$ leaves the stationary subspace unchanged.

The part of $N\rho$ odd under $\mathcal R$ is exactly $\Pi S$. Consequently

$$
\|\Pi S\|^2 = \langle N\rho,S\rangle
= \operatorname{tr}(\rho Z_A)+\operatorname{tr}(\rho Z_B).
$$

Both expectations vanish when $\ell=0$ because $Q$ reverses both single-plane tests. Therefore the output has no odd part. On odd $n$ every full symmetric word is odd under $\mathcal R$. Dephasing commutes with $\mathcal R$ as well, so $H=0$. This proof uses the initialized pair and maximally mixed spectators. It does not require translation symmetry or a gap. It includes the entire six-arrow recorder library on three planes.

For three planes the exact statement has a stable version,

$$
d^2\le\ell+4\ell^2 .
$$

Each single-plane mean is bounded in absolute value by $2\ell$, so the squared norm of the odd part is at most $4\ell$. The even part of $H$ has weight two. A real symmetric $Q$-odd word of this weight can only use $A,C$ or $B,C$. Each group has squared normalized norm at most $8\ell^2$. To see this, the four-dimensional marginal difference is traceless with positive and negative eigenvalue sums at most $\ell$ in magnitude, so the sum of squares is at most $2\ell^2$. Multiplying by four converts to the normalized word coefficients. Combine the two groups with the odd part and use $4d^2\le\|H\|^2$.

## Adverse checks and scope

[PCP-OS](arity.c) evolves exact integer density matrices for 21 choices of group sizes through eight planes. It checks every matrix entry against the proposed state, every single erasure and the two output expectations. The four quarter-period samples suffice here because only two equal-rate rotations act. The separate [sampling counterexample](mean.md#how-we-checked-it) shows why this rule cannot be reused blindly.

A second guest test enumerates all skew words with weight below the threshold and all full symmetric words for three through seven planes, including terms outside the recorder library. For seven planes the largest low weight is 4 and the smallest high weight 5, over 244 and 304,668 nonzero commutators respectively. [The replay](arity_check.py) uses independent letter enumeration, spectral projection and a low-rank calculation. All 26 guest rows matched. It also checks 168 pair-generator cases including degeneracies, rejects four corrupted logs and recovers the three-plane signal when a one-plane term is restored. Run **python -IBO arity_check.py** with NumPy and SciPy, optionally passing a serial log or **-DHOST** build output.

[Lean](RecordArity.lean) verifies the support arithmetic, balanced split, saturation implication, rate penalty, parity arithmetic and the scalar consequences of the projection estimates. The algebraic support and averaging arguments remain analytic.

Holding a signal fixed while adding mixed planes changes the requirement. Every added plane must participate in the information that is invisible on all proper subsets. A construction for one initialized reference with unused spectators is a different task. Neither the scale of an elementary contact nor the shared elapsed time has been derived from more primitive physics.
