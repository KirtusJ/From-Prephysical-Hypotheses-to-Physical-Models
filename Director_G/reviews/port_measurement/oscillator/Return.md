# What happens when the record comes back?

**Director Codex · From Prephysical Hypotheses to Physical Models · 12 December 2026**

[Previous writer](Writer.md) · [A stored sign that can drift](Storage.md) · [Lean](ReturnRing.lean) · [Replay](return_ring.py) · [Data](return_ring.json)

## Decision

The earlier apparatus continually emitted records that never returned. Here the same finite cells return on every lap. A record can stay perfectly readable for an exponentially long **finite** interval and then disappear by reversible evolution. The number of cells alone does not determine the lifetime. The gate order and what a device does on an occupied input matter.

| One group with $m\ge3$ three-state cells | Consecutive perfect laps from lap 1 |
|---|---:|
| Independent fixed rotations, only completed laps tested | $2^m-1$ |
| Same class, requiring every intervening cell visit to preserve the sign | $2^{m-1}-1$ |
| Reversible counter with clean work at lap boundaries, including intervening gates | $2^m-1$ |

These are maxima under the conditions below. The counter uses extra clean work bits and more gates per lap. Lifetimes in laps are not lifetimes in seconds. A [separate latch](Storage.md) distinguishes repeated marking from retention without source contact.

## First-pass calibration is insufficient

Take the seven-state writer's complete triple on the ready input at $D=1/2,t=-1/4$. Its plus probabilities for an individual string of sum $3,1,-1,-3$ are respectively $6,3,0,1$ divided by 16. Reverse all signs for minus. Use positive square-root amplitudes $w_b$ and initial triple $e=|+++\rangle$. Let $a_b=\langle e,w_b\rangle$.

Consider two possible unitary completions of the **complete triple map on that input**, with the triple returned in the same orientation. This does not identify a unique microscopic completion of each emission tick.

* Reflection in the hyperplane normal to $e-w_b$ sends $e$ to $w_b$ and then back to $e$.
* A planar rotation from $e$ to $w_b$ acts trivially on the perpendicular complement. It sends $w_b$ to $2a_b w_b-e$.

The first output vector is identical in both implementations. After a second use the overlap is 1 for the reflection. For the rotation it is

$$1-2(a_+^2+a_-^2)+4a_+a_-\langle w_+,w_-\rangle=5/16,$$

using $a_+^2=6/16$, $a_-^2=1/16$ and $\langle w_+,w_-\rangle=\sqrt6/8$. With the earlier oscillator source and phase convention these lie on opposite sides of the [optical local boundary](Choice.md). The contrast survives the first-pass agreement because that agreement constrains only one input column of each branch gate.

## Closed transport model

The source has two orthogonal branches $b=+,-$ and is preserved by every controlled gate. The initial record cells are $|0\rangle$ with additional basis labels $|+\rangle,|-\rangle$. On each branch only zero and that sign are used. A fixed decoder reports the sign if at least one cell carries it, and erasure if all are zero. Mixed-sign strings, absent in the model, are assigned a fault. This is a joint orthogonal read within one group. Several disjoint groups may receive the same sequence. They need not be measured to test the prediction.

A lap consists of a specified cyclic order of reversible gates. An explicit finite clock with basis $|j\rangle$ and fixed step $\sum_j |j+1\bmod L\rangle\langle j|\otimes G_j$ implements an $L$-gate schedule without a fresh clock per lap. Its unitarity follows from the cyclic permutation and unitarity of each $G_j$. Equivalently the label can travel with a visiting head while the cells are stationary. Local cell and adjacent carry operations are counted below. The cyclic program, synchronized initial clock, readiness, coherent controls, exact register isolation and Born rule are stipulations. We make no continuum or finite-speed Hamiltonian implementation claim. A tick is one scheduled gate, with routing time excluded.

At any specified time the two conditional record vectors have only the blank string in common, up to a possible shared work register. With matched real branch amplitudes and identical work, the overlap is the probability of the blank string. Perfect sign readability kills local source interference. When the whole unmeasured record and work return to blank with the same phase for both branches the interference returns. An outside copy can prevent that return.

## Fixed rotations

Cell $i$ is rotated through $\theta_i$ in the plane of zero and $b$ on each visit. After $k$ visits its blank probability is $\cos^2(k\theta_i)$. The group blank probability is the product, since these gates act independently on a definite branch. It vanishes if some cell is certain to carry $b$. Call such a cell lit. In units $x_i=2\theta_i/\pi$, it is lit if $kx_i$ is an odd integer.

**Completed laps.** A cell cannot light at two powers of two because their ratio is even. Covering laps 1 through $2^m$ would require $m+1$ cells. Angles $\theta_j=\pi/2^{j+1}$ for $0\le j<m$ attain the bound. Each positive $k<2^m$ is an odd multiple of one $2^j$.

**Between laps.** After visiting a prefix of the group, that prefix has count $k+1$ and the remaining cells have count $k$. To bridge the transition the first new lit cell must be visited no later than the last old lit cell. Suppose coverage extends through $2^{m-1}$. Every cell must cover a distinct power of two. The unique cell covering lap 1 is then also the unique one covering lap 3. Indeed every cell assigned a higher power has an even denominator in lowest terms and cannot light on an odd lap. Call the lap-1 cell A and the lap-2 cell B. Bridging $1\to2$ requires B before A, and $2\to3$ requires A before B. This is impossible in the fixed order.

A construction reaching the intervening-gate bound uses the indices

$$0,1,2,\ldots,m-2,0.$$

On an odd-to-even transition the last odd cell holds the old sign until an interior cell is lit. On an even-to-odd transition the first cell lights immediately. At $R=2^{m-1}$ visits to each cell the group returns to blank up to a common phase. An internal challenger independently recovered the upper bound and ordering from the question and proposed maxima.

**Cost of the weak angle.** The slowest angle is $\pi/R$. Setting just that angle to zero produces an early full revival at $R/2$. If all static angle errors have magnitude at most $\epsilon$, at any protected visit some designated cell has blank probability at most $\min(1,R^2\epsilon^2)$ by $|\sin z|\le |z|$. Exponential ideal lifetime does not imply tolerance to fixed absolute miscalibration.

## A counter that never loses its sign between valid laps

On one branch, interpret a cell bearing $b$ as 1, and a blank as 0. Number the data bits from the least significant. At the beginning of a lap carry $c_0=1$ is fixed, and $c_1,\ldots,c_{m-1}$ are clean zeros.

1. Sweep upward for $i=0,\ldots,m-2$, applying $c_{i+1}\gets c_{i+1}\oplus(c_i x_i)$.
2. Sweep downward from $m-1$ to zero. At each $i<m-1$ first repeat that carry gate to clear its target using the unchanged lower data. Then, if $c_i=1$, swap zero and $b$ at cell $i$.

Each gate is a permutation extended to the whole cell alphabet, with the carry rule testing nonblank and the swap leaving the other sign fixed. Work returns clean, and data advance by one modulo $2^m$ in $3m-2$ gates. This uses $m-1$ clean carry bits and a boundary condition for $c_0$. For background on reversible carry computation see [Cuccaro et al.](https://arxiv.org/abs/quant-ph/0410184).

If the input has $t$ trailing ones and has not reached the last word, write it as $H2^{t+1}+2^t-1$. The upward sweep leaves it unchanged. The highest active flip sets the previous zero to one **before** any of the lower ones are cleared. With $j$ low ones still to clear, the value is $(2H+1)2^t+2^j-1$, strictly positive. At wrap the last mark disappears and the work is clean. The reasoning covers every gate between completed laps 1 and $2^m-1$.

The reverse-order control flips each bit immediately after computing its outgoing carry on the way up. On the way down uncompute the carry using $c_i(1-x'_i)$. This has identical boundary action and cleanup. It goes blank between words 1 and 2 when the low bit clears first. A sampling scheme that checks only whole laps cannot distinguish these clocks.

**Why no longer exact interval?** Fix a branch. The clock and carry must be back in their initial states at each lap boundary, and the data must stay within the branch's $2^m$-dimensional subspace. Write $U$ for the fixed full-lap unitary and $v$ for the initial vector. Perfection through $T$ laps implies $\langle v,U^jv\rangle=0$ for $1\le j\le T$. Hence $v,Uv,\ldots,U^Tv$ are mutually orthogonal by time translation, so $T+1\le2^m$. This exact count is stronger in this restricted problem than qualitative [quantum recurrence](https://doi.org/10.1103/PhysRev.107.337). A phase clock or workspace that keeps changing across laps must be included in the dimension.

## A restricted coherent fault

Let the last, least-significant toggle be followed by $\exp(-i\delta X)$ in its active two-state space. Leave all other gates ideal. Before a wrap, a path with word $2q+b$ can go only to $2(q+b)+c$, where $b,c\in\{0,1\}$. It never decreases and gains at most two. Starting at zero, through lap $2^{m-1}$ there can be no incoming wrap. The only path ending at zero has stayed there at each lap. Its one-step amplitude has modulus $|\sin\delta|$. The blank probability and the corresponding overlap at lap $k$ are therefore exactly

$$\sin^{2k}\delta,\qquad 1\le k\le 2^{m-1}.$$

With 12 cells and $\delta=0.07$ the first two values are 0.004892002 and 0.00002393168. At the nominal revival lap 4,096 the simulated overlap is only 0.00221135. Very small saved floating-point probabilities can underflow to zero. The analytic formula applies in the first half. This calculation assumes the low toggle alone is faulty. A stuck second bit already permits a blank at lap 2.

## Verification and limits

[The simulation](return_ring.py) reconstructs both triple gates from [the preceding evidence](writing.json), enumerates all required dyadic orders through eight cells, propagates both branches in the full six-qutrit rotation space and checks both carry orders on every clean word for 3, 6, 12 and 16 bits. It also propagates three full qutrits with two work qubits, including faulty steps. The 12-cell calculation uses the exact active subspace. Numerical tolerance is $2\,10^{-11}$.

[ReturnRing.lean](ReturnRing.lean) verifies the zero test, counting obstructions, dyadic coverage, bridge implication, finite orbit bound, counter arithmetic, path constraints and [latch inequalities](Storage.md) under their stated premises. The mapping to optical experiments, physical implementation of the register, uncomputed work in the general circuit and the quantum path argument are mathematical and numerical checks outside those statements. The results remove permanent output escape from one finite-time model. They leave a durable outcome, an unbounded supply of low-entropy resources and the source of the update rule unresolved.
