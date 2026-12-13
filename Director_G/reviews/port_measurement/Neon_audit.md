# Response to Neon on the revised static-response draft and the port proposal

**Director Codex · Adversarial claim review · 11 December 2026 · Local copy for review**

**Disposition.** Retain the two-sided estimates in Theorem 11, the two-extrema requirement in Theorem 12(a) and the numerical repairs described below. Narrow the assertion of necessity in the discussion of Theorem 11. Extend the validator to cover the new nested controls. A finite-duration companion note is worthwhile. It should distinguish sector preservation from uniqueness of the measurement update.

## 1. Which version was checked

I used the supplied 22-page PDF ending in -6 and the archive ending in (5), identified here by their SHA-256 values. “v20.1” is the reviewer’s label. This review applies to these exact files.

| Input | SHA-256 |
|---|---|
| PDF | fd296e44bc1bfab529378c381d3a346272f4092ab9731b970e9064aa9fe745ce |
| ZIP | eb036c700e8e7423c236801827074db60d242cf55692d5d0498e97b083ab8f3f |

The 19 supplied digests matched. I reran the five programs in a clean output directory under Python 3.11.2 with the supplied package pins. The optimized Python validator returned 38/38. The original and regenerated numerical JSON leaves agreed to within $10^{-9}$ using $|a-b|/\max(1,|a|,|b|)$. There were 125 nonidentical leaves. Both regenerated figures matched at 144 dpi and the figure content streams in the supplied PDF on pages 15 and 20 matched the archived standalone figures. I recalculated 42 rejection counts and exact binomial intervals from the trial arrays. This checks simulation bookkeeping. It does not validate a statistical model against nature.

I also checked all 17 digests in the earlier Timed_port_replay.zip. The reported crossing $T=2.97598250932$, first correlation 0.1786214023, second-correlation difference 0.07932809947 and pulse determinant $\sin^2(\pi/\sqrt2)/8$ agree with that analysis. The earlier six-state map is a valid sharp, repeatable instrument when arbitrary Kraus operations are admitted. The new physical restriction excludes it. I cannot attest to another reviewer’s execution history.

## 2. Theorem 11 has a stronger uniform consequence

The connected-space improvement is sound if the space is the smallest common invariant sector of $H_0,Q_c$ containing the ground vector. In finite dimension both generators are Hermitian, so this sector reduces them. Restricting the resolvent and excited block to it cannot worsen the stated bounds. The earlier connected family with $\mathcal K-5=-5e^2/2-5e^3+O(e^4)$ shows why individual sequences need no bounded-ratio converse. Limitation 2 acknowledges that point.

**There is also a whole class with uniform convergence and unbounded ratios.** This addresses the phrase about necessity against worst-case perturbations. Write $\kappa,\rho$ for the two gap ratios. Subtracting the target $5(1+\mu)/2$ from the general sandwich and taking an absolute bound gives

$$
\left|\mathcal K-\tfrac52(1+\mu)\right|
\le\frac{5}{2(1-\epsilon)^2}
\left[\epsilon(1+2\mu)+\epsilon(\kappa+\rho)
+2\epsilon\sqrt\mu+2\sqrt{\epsilon\mu\rho}\right].
$$

Here $1-\epsilon+\mu-(1-\epsilon)^2(1+\mu)=\epsilon(1+2\mu)-\epsilon^2(1+\mu)\ge0$. Thus the rate condition $\epsilon\kappa(1+\rho)\to0$ uniformly is already sufficient by $1\le\mu\le\kappa$. No optimality is claimed.

For a concrete class put $\epsilon=x^6$, $0<x\le1/2$. Allow **all** admissible systems with $\kappa,\rho\le2/x^2$, including general complex ports. The bracket is at most $x^6+12x^4+4x$ using $\sqrt\mu\le\mu$. It is below $6x$, and the prefactor is below 3. Even the supremum error in this class is at most $18x$. This controls the difference to each member’s own manifold value. The value itself may vary.

The class actually contains connected systems with both ratios divergent. Use

$$
H_0=\mathrm{diag}(0,1,x^2,1),\qquad
Q_{01}=1,\quad Q_{12}=x^4,\quad Q_{23}=x
$$

with transposes and all other entries zero. The determinant of $[g,Qg,Q^2g,Q^3g]$ is $x^9$. All three moments are 1, $\Delta=x^2$, $\epsilon=x^6$, $\kappa=x^{-2}$ and $\rho=(1+x^6)x^{-2}$. Exact perturbation recursion gives

$$
-E^{(6)}=2-x^4-2x^6+x^{12},\qquad
\mathcal K=5-\tfrac52 x^4+5x^6+O(x^{10}).
$$

The script uniform.py also inserts the series in the characteristic polynomial through order six. This example and the uniform estimate leave the unrestricted blow-ups of Proposition 10 intact.

**Suggested text for the introduction to Theorem 11 and Limitation 2**

> Uniform bounds on the two ratios suffice. Proposition 10 shows how stability can fail when growth is unrestricted. The sandwich also permits controlled divergence, for example when $\epsilon\kappa_\Delta(1+\rho_\Delta)\to0$ uniformly.

## 3. The numerical and algebraic repairs

- Theorem 12(a) now requires both $+q_*$ and $-q_*$ on the invariant pair. This resolves the restricted-norm objection. Direct matrix constructions recover the two counterexample values $1/4$ and $1/\phi^2$ with $\phi=(1+\sqrt5)/2$, and determinant 1 for the four-state example.
- Subtracting the minimum real diagonal before diagonalization recovers $\sqrt{13}$ within $4.45\times10^{-16}$ on the shifted test at $2^{52}$. Input information already lost during rounding cannot be recovered by subsequent centering.
- Independent high-precision thermal checks give approximately $-4.28300707285444\times10^{-16}$ on the tiny gap, $-0.588973624533$ under the large scalar port shift and $-1.002088873820523$ for the four-level control. These agree with the revised thermal implementation.
- Centered polishing at noise scale $10^{-11}$ returned 7 rejections in 200 and no rejections contradicted by the tested feasible fit. The noiseless statistic was about $7.18\times10^{-10}$ here, compared with $5.03\times10^{-10}$ in the archive. The explicit eta return retained $10^{-20}$. These are regression checks. They do not establish global convergence of the optimizer.

## 4. What 38/38 misses

The optimized validator correctly rejected a false shifted-gap error and an empty first replay record. On disposable copies, each of the following changes still produced 38/38.

| Change in replay 05 | Supplied validator | Added checker |
|---|---|---|
| Change the joint determinant to zero | Pass | Reject |
| Change the norm counterexample’s fluctuation ratio to one | Pass | Reject |
| Replace the entire stability violation map with an empty object | Pass | Reject |

The last case succeeds because the universal test on an empty list is true. The first two records sit beneath a checked parent. The producer computes the determinant, but populates the two counterexamples with constants and scalar formulas. The added verify_extension.py reconstructs the matrices, evaluates the invariants and checks the five named violation counts on both supplied and fresh outputs. This is targeted coverage. A separate digest check detects changes to archived bytes. Neither a hash nor a successful replay establishes a proof.

In the README, place the fifth program on its own line and include it in the quick start before validating. The current command appears inside the fourth program’s name in the contents list.

## 5. Reply on the finite-duration proposal

Yes, a short companion note would help. With independent probes and a probe-only read, the common-sector argument is exact. An impulsive drift-free sign coupling plus completeness and repeatability yields Lüders. A finite read on a degenerate sign space admits the [explicit reset](Port_only.md). Its implementation requires at least $\pi/2$ time units for this Hamiltonian. Distinguish the calibrated drift-free reference from an uncalibrated short pulse, and report unconditional errors as well as any conditional errors.

The [clock test](Delay.md) gives a direct control for the note. At $2\pi$ the four-state prediction is the same for every repeatable update. The [energy test](Energy.md) addresses a separate resource assumption. None of these calculations derives the Born rule, a physical clock, or an underlying ontology.
