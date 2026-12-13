# What can a mediator conceal?

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**

[Source comparison](source.md) · [Fixed contacts](fixed.md) · [Lean](Star.lean) · [PCP-OS](star.c) · [Replay](star_check.py)

Can two planes conceal a shared difference in correlations with a third plane if they interact only through that third plane? The answer turns on who knows which operations were applied.

- Under a **single deterministic schedule**, even with arbitrary switching, the largest clue on a proper part obeys a sharp lower bound. At full contrast some proper part sees the whole difference.
- A **discarded fair bit** can remove every proper clue while leaving full contrast. One bit is the minimum Shannon entropy for exact hiding at full contrast in the discrete schedule model.

Consequently, seeing a fully hidden source would exclude a specific mode of mediation. Inferring a direct physical interaction from that observation requires further assumptions.

## Experiment

Use real two-dimensional factors $A,B,T$, the input $|00\rangle\langle00|_{AB}\otimes I_T/2$, and $Q=-J_AJ_B$. Here $X$ swaps the coordinates, $Z=\operatorname{diag}(1,-1)$ and $J=XZ$. For the output $\rho$ compare it to its nonselective sign dephasing. Write

$$
\Delta=(\rho-Q\rho Q)/2,\qquad d=\tfrac12\|\Delta\|_1,\qquad
\ell=\max_i \tfrac12\|\operatorname{Tr}_i\Delta\|_1 .
$$

One schedule uses real linear combinations of the four skew matrices
$X_AJ_T,X_BJ_T,J_AX_T,J_BX_T$ with arbitrary piecewise continuous coefficients. No direct $AB$ operation, extra memory, intervention or outcome selection is included. The precise bound is

$$
\boxed{\quad 4\ell^2\ \ge\ 1-\sqrt{1-4d^2}\quad}
\qquad (0\le d\le 1/2).
$$

In particular $\ell\ge d/\sqrt2$. At $d=0.4$ even the best schedule exposes at least $0.3162$ on some proper part. At $d=1/2$ it exposes $1/2$. The bound is on state distinguishability with unrestricted real measurements of the retained factors.

With the ordering $A,T,B$ these elementary rotations are nearest-neighbor matchgates. Each acts by determinant-one rotations on both two-bit parity blocks. See [Jozsa and Miyake](https://arxiv.org/abs/0804.4050) for the circuit class and the role of geometry. The inequality here uses a particular initial state, a restricted real generator set and a specific comparison. It does not follow from efficient classical simulation alone.

## A relation preserved by switching

Label total bit parity by $\tau=+1,-1$. In either block use coordinates $(00,10,01,11)$ for $AB$, with $T$ fixed by parity. The four generators become

$$
\tau J_AZ_B,\quad \tau Z_AJ_B,\quad J_A,\quad J_B .
$$

Conjugating by the effective $q=-J_AJ_B$ flips the first two and fixes the others. Thus the two propagators have the form $U,qUq$ at every instant, including for time-dependent rates. Put $u=U|00\rangle,\ v=U|11\rangle$. They are orthonormal. Ignoring a vector sign, the two equally weighted output blocks are $u$ and $qv$.

Write $A_u,B_u$ for the two-component $(X,Z)$ means of the effective bits of $u$, and similarly for $v$. Put $s=u^\mathsf T q u,\ t=v^\mathsf T qv,\ w=u^\mathsf T qv$. Then

$$
|A_u|=|B_u|=r_u=\sqrt{1-s^2},\qquad
|A_v|=|B_v|=r_v=\sqrt{1-t^2},\qquad
d=(r_u+r_v)/4 .
$$

The length follows by expansion. The distance follows from the pure-state trace distance to the $q$ image in each block and the extra factor $1/2$ in $\Delta$. The two components of $A_u-A_v$ divided by two are the means of $X_AX_T,Z_A$ in $\rho$. Both observables anticommute with $Q$ and with each other. Their normalized real linear combinations have operator norm one. The analogous statement holds for $B$. Hence

$$
x=|A_u-A_v|^2\le 16\ell^2,\qquad y=|B_u-B_v|^2\le16\ell^2.
$$

## Deriving the sharp bound

Set $a=|s+t|/2,\ b=|s-t|/2$, so $a+b\le1$. Let $l,k$ be nonnegative, with

$$
l^2=(1-a)^2-b^2-w^2,\qquad
k^2=(1+a)^2-b^2-w^2 .
$$

These squares are the two Gram determinants of $I\pm q$ restricted to $u,v$, in increasing order. The key coordinate identities are

$$
x+y=4(1-a^2-b^2+w^2),\qquad |x-y|=4lk .
$$

For an explicit check, take $u=(a_0,b_0,c_0,d_0)$. Then $A_u=(2(a_0b_0+c_0d_0),a_0^2-b_0^2+c_0^2-d_0^2)$ and exchanging $b_0,c_0$ gives $B_u$. The sum of the two cross dot products is $-2w^2$. Their difference is minus twice the product of the oriented areas for the two maps $(a_0\mp d_0,b_0\pm c_0)$ applied to $u,v$. Their absolute areas are $l,k$ in some order. [Star.signs](Star.lean) checks the polynomial identities before imposing orthonormality.

Now $lk\ge l^2$ gives $16\ell^2\ge\max(x,y)\ge4(1-a-b^2)$. Put $r=(r_u+r_v)/2=2d,\ j=|r_u-r_v|/2,\ z=\sqrt{1-r^2}$. We have $rj=ab$ and $r^2+j^2+a^2+b^2=1$, whence

$$
z^2-(a+b^2)^2=j^2(1-r^2)+b^2((1-a)^2-b^2)\ge0 .
$$

Thus $z\ge a+b^2$, proving the bound.

## Two constant contacts suffice for equality

Take $V=\exp[\gamma(X_BJ_T-X_AJ_T)/2]$ with $0\le\gamma\le\pi/2$, $c=\cos\gamma,\ h=\sin\gamma$. In the even block,

$$
u=(1+c,-h,h,1-c)/2,\qquad v=(1-c,h,-h,1+c)/2 .
$$

Both sign means are $-h^2$. Equivalently, conjugating the input gives
$8\Delta=c(Z_A+Z_B)+ch(Z_AJ_BJ_T-J_AZ_BJ_T)$.
All proper traces lose the last two words. The $AB$ distance and the two distances with $T$ are each $c/2$. Thus

$$
\ell=c/2,\qquad d=c\sqrt{2-c^2}/2.
$$

This realizes every point on the lower boundary. The common control $T$ does not by itself force a sign-invariant state. Arbitrarily small positive angles still leave nearly the whole local difference.

## A missing bit defeats the inference

Let $P=X_AJ_T,\ R=X_BJ_T$. Randomly choose one of
$V_0=\exp(\pi P/4)$ and $V_1=\exp(-\pi P/4-\pi R/2)$. Each separately has $d=\ell=1/2$. The two outputs satisfy

$$
8\rho_0'=(I+J_AJ_T)(I+Z_B),\qquad
8\rho_1'=(I-J_AJ_T)(I-Z_B).
$$

With probability $p$ for the first schedule and the choice unavailable to the reader, $d=1/2$ throughout and $\ell=|2p-1|/2$. In fact $J_AZ_BJ_T$ has mean one and anticommutes with $Q$. At $p=1/2$ the sole nonidentity word in the mixture is this three-factor word. All reduced states are maximally mixed. Revealing the choice restores a full clue on $B$.

For **any discrete mixture** attaining $d=1/2$, convexity forces each positive-weight schedule to attain $d=1/2$ individually. Each then has some proper part with distance $1/2$. On that same part, the reverse triangle inequality gives $\ell\ge p_i/2-(1-p_i)/2$ for its weight $p_i$. Thus $\ell=0$ forces every $p_i\le1/2$ and Shannon entropy at least one bit. The example is sharp, including for a specified largest weight at least $1/2$. This is a cost in a model of classical schedule selection. It is not a universal lower bound on the memory of arbitrary physical devices.

## Audit of the fifteen pairs

Neon's independent review identified the correct two successful pairs and recovered the [uniform time ceiling](mean.md) with the roles of $A,B$ exchanged. Its count overlapped on two pairs and omitted the two opposite directions on a single mediator edge. The simultaneous four-contact search was numerical. Here is a disjoint count for one **constant** combination of two distinct arrows with $g_{i\to j}=J_iX_j$ at arbitrary rates.

| Pairs | Count | Outcome with all proper clues absent |
| --- | ---: | --- |
| Any two of the four mediator arrows | 6 | Zero by the bound above |
| Both directions on $AB$ | 1 | $T$ is idle, so $AB$ sees the whole difference |
| One $AB$ arrow and one arrow into $T$ | 4 | Zero by the word argument below |
| One $AB$ arrow and an arrow from $T$ into its control | 2 | Zero by the [fixed chain inequality](fixed.md#keeping-the-two-arrows) |
| One $AB$ arrow and an arrow from $T$ into its target | 2 | Full contrast is attained at both angles $\pi/4$ |

To justify the third row, vanishing proper traces leave only full-support words in $I,X,Z,J$. Symmetry requires an even number of $J$ factors. Anticommutation with $Q$ requires exactly one of the $A,B$ entries to be $X$ or $Z$. The other must therefore be $J$, forcing $J_T$. The available $T$ factors in that row stay in the span of $I_T,X_T$. For the last row the two hidden words $Z_AJ_BJ_T,J_AZ_BJ_T$ commute and multiply to $X_AX_B$. Their coefficients cannot be combined as independent anticommuting axes. The [fixed calculation](fixed.md#changing-one-direction) gives the distance.

## Clock qualification

Adding an initialized cursor and ignoring it changes the system. Apply the [two ordered writes](source.md#two-existing-contacts-prepare-the-hidden-source) on the first two hops of the [cursor construction](cursor.md), then identities. For a path $0,\ldots,m$ with $m\ge2$, the initial and once-written weights $p_0,p_1$ in the infinite time mean give $\ell=p_0/2$ and $d\ge(1-p_0-p_1)/2$. The once-written state is sign definite. The final three-factor witness has mean of magnitude one on all later branches and zero on the first two.

- With equal couplings, $p_0=3/[2(m+2)],\ p_1=1/(m+2)$ by the path sine spectrum.
- With the shaped binomial cursor, averaging the first two binomial probabilities gives $p_0=\binom{2m}{m}/4^m,\ p_1=mp_0/(2m-1)$. Here the residual clue decays only as $m^{-1/2}$.

Thus an inverse-length estimate is attainable but depends on the clock. Neither finite padding example gives an exactly hidden source. Both include the direct $AB$ write.

[Can the same bit serve twice?](history.md) The sharp discrete entropy cost for repeated trials depends on access to the retained planes.

[Can one fixed generator replace the two schedules?](timing.md) A duration bound separates exact exclusion from arbitrarily close two-time imitation.

## Verification boundary

[Lean](Star.lean) checks the coordinate identities, scalar inequalities and equality reduction. The parity decomposition, trace distances, schedule interpretation and entropy argument are analytic. [PCP-OS](star.c) emitted both parity components for all 256 length-four words at angle $\pi/4$ and 17 rational tangent choices on the sharp boundary. All 273 rows matched exactly. [Independent matrix replay](star_check.py) checks those rows, 512 switched schedules, 15 pairs at equal angles, 64 common-target cases, 41 classical mixtures, 20 clock spectra and four damaged logs. Run **python -IBO star_check.py** with NumPy and SciPy, optionally followed by a serial log or output of a **-DHOST** build. Finite samples check the implementation. The proof supplies the all-rate and all-schedule quantifiers.
