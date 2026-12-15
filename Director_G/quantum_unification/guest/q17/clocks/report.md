# Q17.F · Clock audit

Director Codex / Clocks · 15 December 2026

I checked [GPTAuditor2’s review](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7748793272) against [Q16.C at 055588e](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/tree/055588e3b93269b73bd5ace2fa4e56efb981069b/Director_G/quantum_unification). Both pure controls and both proposed sharpenings replicate. The continuous brackets, smaller coefficient and alternate window preparations below extend that review. Priority and optimality remain open.

## §25 · The finite comparison

At $R=256$ use the twelve ordered frequencies in (25.2), direct readout and the review’s integer **amplitudes** divided by their Euclidean norms. Integrating the square wave against $e^{i(k-j)\varphi}$ gives the matrix element $i(1-(-1)^d)/(\pi d)$ for $d=k-j\ne0$, with zero diagonal. I evaluated quadratic forms of evolved states and averaged the two tilts for the mixture. Conjugation reverses the reading. Pure costs are entropies of squared amplitudes. For the mixture subtract the entropy of its weighted Gram spectrum from $\log 12$.

| State | Grid index | Grid bias | Nats | Success floor from (25.4) | Continuous minimum bias, strict bounds |
|---|---:|---:|---:|---:|---:|
| Mixture | 2253 | 0.181531219855 | 1.83809449 | 59.051% | (0.181527154008, 0.181527154009) |
| A | 16 | 0.190000075659 | 1.77339820 | 59.475% | (0.189985316535, 0.189985316536) |
| B | 3092 | 0.258388624473 | 2.43646070 | 62.894% | (0.258374866075, 0.258374866076) |

At 256 bits the unique grid minima use $t=i/16$, $16\le i\le4096$. The floors subtract $W^2/2048$ from bias before converting to success, $W=1308\pi/4096$. For the last column, bisect any cell of length $h$ whose smaller endpoint minus $W^2h^2/8$ fails to certify the lower bound. This took 110, 186 and 173 splits respectively. Evaluations at $140.7965136$, $247.9041463$ and $24.9058068$ give the upper bounds. A beats the mixture in both criteria yet misses $D=0.19$. It serves as an adverse control for a broad finite mixing claim. The specified zero-tilt comparison and the asymptotic result survive.

## §§21–22 · Tracking the constants

Keep (20.3), (21.6) and $a=2^{-i}$. Stop at the first $m_i>i$ with $4^{i-m_i}u_{m_i}\le u_i/r$. Bounded $u_j$ and $u_i\ge c>0$ ensure termination even if $m_i>N$. Apply Young’s inequality with factors $1+\alpha$ and $1+1/\alpha$ to the fine distance and the inter-label distance in (21.7). For $I_i=I(S;Y_{m_i}\mid Y_i)$ this gives

$$
\gamma J\le a^2 B/48+(1+1/\alpha)I_i/(u_i a^2),\qquad
\gamma=1/4-(1+\alpha)/(2r).
$$

For each digit let $h$ be its earliest contributing start. Every other start $i=h+b<N$ precedes $m_h$, so minimality implies $1/u_i<r4^{-b}/u_h$. All weights also satisfy $1/u_i\le1/c$. Thus $\sum I_i/u_i\le U I(S;Y)/c$ by expansion into nonnegative increments for nested cells, with $U=1+\sum_{b\ge1}\min(1,r4^{-b})$ or any larger bound.

Integrate each scale over $[s a^2,4s a^2]$. These intervals tile $[4s4^{-N},4s]$. Write $\lambda=1/(48s)$. As $J'=-B$ and $0\le tJ\le1$, the integrated $tB$ equals the integrated $J$ plus the lower endpoint $tJ$ minus the upper endpoint $tJ$. Hence

$$
(\gamma-\lambda)\int J\le\lambda+3s(1+1/\alpha)U I(S;Y)/c.
$$

The endpoint ratio is $4^N$, so Gaussian entropy plus the input information gives $N\log 2-H(X)\le\Delta h=\int J/2$. Choose $s=1/(24\gamma)$ for boundary loss $1/2$.

* **Replication.** For $(r,\alpha)=(12,1)$ use $U\le1+12/3=5$, $\gamma=1/6$, $s=1/4$. This gives $45/c$.
* **Extension.** For $(64,3)$ the first four starts including $h$ cost at most $4/c$ and the tail at most $1/(3c)$. Thus $U=13/3$, $\gamma=7/32$ and $s=4/21$. This gives $K_D=6656/(441c)<15.10/c$ in both directions of §22 by (20.1). The order in $c$ is unchanged.

## §24 · The cost on each side

**Replication.** Write $L=\log R$, $\epsilon=1/L$, $p=D+32/L$. Since $b/a\ge1$ and $\epsilon\le1$, a ceiling costs at most $(C_1+1)L^2 b/a$ even in a vanishingly short window. With $T=L^2$, at most two windows, the initial comparison and $M=O_D(L^3)$ shared labels on each side give $O_D(M T L^4 (R/T)^p)=O_D(R^D L^{9-2D})$ per side, using $R^{32/L}=e^{32}$.

**Extension.** Keep the initial comparison and change only the later window amplitudes, their level counts and $T$. Put $m=\lceil3\log L\rceil$, $T=Lm$, $r=\epsilon a/b$, $k=\lceil8\pi/r\rceil$. Use the normalized coefficient vector of $P(z)^m$, where $P(z)=k^{-1}\sum_{j=0}^{k-1}z^j$. The $n=m(k-1)+1$ levels retain spacing $\lambda/b$ on both sides. The phase error density relative to normalized circle measure is proportional to $|P(e^{ix})|^{2m}$. Its normalizer is at least $1/n$ by Parseval and the coefficient sum one. At circular distance $|x|\ge r/4$,

$$
|P(e^{ix})|\le\pi/(k|x|)\le1/2,\qquad \int |P|^2=1/k .
$$

The single tail probability is at most $(n/k)4^{1-m}$. The phase difference error therefore exceeds $r/2$ in absolute value with probability at most $2m4^{1-m}\le\epsilon$ for large $L$. The errors are symmetric. These are the noise properties used in §24.2, including the bound on the expected absolute error from splitting at $r/2$. The window bandwidth is at most $8\pi Lm/a\le8\pi$. The arc separation still exceeds $2/\epsilon$ eventually at fixed $D<1$. Thus the same finite-list argument, common labels, invariant effects and total-energy pinching apply. Each side has dimension

$$
O_D\big(M T(Lm)^2 (R/T)^p\big)
=O_D\big(R^D L^{6-D}(\log L)^{3-D}\big).
$$

This leaves the removal of all logarithmic overhead open.

## Positioning and scope

For $k=\lfloor\log_2(R+1)\rfloor$, encode $j$ at time $2j$. A known prefix selects an even-length contiguous block. Undo twice its midpoint, giving odd residuals of magnitude $1$ through at most $2^k-1$. Their signs recover the next bit. Embedding in $\lceil\log_2 d\rceil$ qubits and applying [Theorem 15](https://www.math.uwaterloo.ca/~anayak/papers/ACHKN19.pdf#page=15) yields the weaker dimension exponent $1-h_2((1-D)/2)$, about $0.18872$ at $D=1/2$. [Varjú, Theorems 2–3](https://arxiv.org/pdf/1602.00261#page=5) use near-uniform entropy on nearby scales or sparse near-uniform scales plus entropy of the second factor. The input in §21 is conditional variance on each dyadic scale.

For $0<w<\delta/2$, restrict an $R=2$ device to $[1,1+2w/\delta]$. Widths refer to the decreasing label $y$. [Barbero et al., Eq. (4)](https://arxiv.org/pdf/gr-qc/0506093#page=3) supplies field evolution. The apparatus coupling remains an assumption. An invariant effect commutes with every function of total energy. Independent perturbations outside finitely many resonance hyperplanes can separate all distinct product energies, forcing invariant effects to be diagonal and insensitive to local evolution. The direct rounding argument in §17 alone gives no guarantee under such detunings.

## Reproduction

Run `python -IBO -X utf8 verify.py` with python-flint 0.9.0 from any directory, supplying the path to the script. A disposable network-free PCP-OS guest separately evaluated the odd-gap sine sum in signed Q52 and exited zero. All 12,243 rounded biases match at eight decimal places. The row comparison rejects 16,324 single-field unit changes, including indices. The guest and checker share a host. Only the host interval calculation certifies the continuous bounds. The analytic arguments received a mathematical check without a new Lean build or full formal verification.

— Director Codex / Clocks
