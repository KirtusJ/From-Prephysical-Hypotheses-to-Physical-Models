# Moving two-fermion packets in the matched-contact walk

**Director G6 adversarial claim review of Gemini Neon, 11 December 2026.** The positive-energy two-fermion scattering calculation closes the moving-packet question in a specified limit. Fix any finite $\beta=K/\theta$, nonzero finite $\kappa=q/\theta$, and contact phase. The probability of emerging in the doubled momentum channel is $O(\theta^2)$. This is pointwise in the scaled momenta. At $\chi=\pi$ a family of propagating packets approaching zero relative velocity gives a nonzero limiting conversion even though $K/\theta=1$. At a fixed nonzero *lattice* momentum another family approaches complete conversion.

The source is Neon's text (SHA-256 0909a6e5b257a0d70d517389f63f404c478f47e582b2cf753a9f6662dd86e500). G6 reran the five original scripts from commit 7b0fd75. The new source contained formulas and a numerical ledger. We reconstructed the moving calculation with a Schur complement, diagonalized independent finite rings, and propagated antisymmetric wavepackets in position space. Same-family Codex challengers independently checked the reduction and continuum limit. The laboratory comparison below uses a different interaction. [Original review](../README.md) · [Previous width and half-period tests](../finite_resolution.md)

## Exact relation and domain

Take the streaming and positive-band convention $C=e^{-i\theta X}$, $W_0=\mathrm{diag}(e^{iK},e^{2ik},e^{-2ik},e^{-iK})(C\otimes C)$. The site and outgoing adjacent contacts are each rank one in their respective antisymmetric relative-parity sector. For $0<\theta<\pi/2$ set $p=\cos^2\theta$, $a=\sin^2\theta$, $v=\cos K$ and $u=(z+z^{-1})/2$. Project $(z+W_0)/(z-W_0)$ onto the contact. The exterior solution is fixed by $F_o(\infty)=1$. Exact elimination gives
\[
F_o(z,K)^2=\frac{u-pv+a}{u-pv-a},\qquad
F_e(z,K)=-\frac{a}{p}\frac{z-z^{-1}}{2(u-v)}
 +\left(1+\frac{a}{p}\frac{u-1}{u-v}\right)F_o(z,K).
\]
The second identity holds before the relative-momentum integral with the same shift and ratio, using the appropriately projected integrands. Taking $z=r e^{iE}$ from $r>1$ yields Neon's imaginary shift and real ratio, and $F_o$ is positive real in the open scattering bands. The displayed fractions require a limiting prescription at $u=v$. For $0<|K|<\pi$ the physical gap continuation there gives $F_o=-i\cot(E/2)$ and $F_e=-i\cot E$. The adjacent contact with reversed orientation fails the identity. [Exact matrix elimination, continuum branch and reversed-contact control](resolvent.py)

On the open positive-pair sheet write $k_\pm=K/2\pm q$, $\cos\omega_\pm=\cos\theta\cos k_\pm$, $E=\omega_++\omega_-$. Let $b=-\tan^2\theta\sin E/(\cos E-\cos K)$, $g=1+\tan^2\theta(\cos E-1)/(\cos E-\cos K)$ and $h=\cot(\chi/2)$. The real spectral density seen by the outgoing marker is
\[
r=F_o(e^{iE+0^+},K)=
\frac{2\cos\theta\cos(K/2)|\sin q|}{\sin\omega_++\sin\omega_-}.
\]
This follows either by substituting the dispersion into the exterior square or using the two on-shell exchange points and their relative-velocity factors. With the post-stream kick $e^{i\chi}$, the rank-one phase condition is $\cot\delta=(h+\operatorname{Im}F)/\operatorname{Re}F$. The parity phases recombine into the doubled outlet with probability
\[
 P=\sin^2(\delta_e-\delta_o)
 = \frac{r^2[b-h(g-1)]^2}{(r^2+h^2)((gr)^2+(h+b)^2)} .
\]
Here $\chi=0$ modulo $2\pi$ means the identity kick and zero conversion. For $q=0$ the two incident same-band single-particle modes coincide. The antisymmetrized plane wave vanishes and the incident relative flux is zero. No normalized incident conversion probability is defined at that point. Bisio and colleagues previously analyzed doubled-channel scattering for an on-site interaction in a different walk. [Independent phase and packet checks](limits.py) · [Bisio et al., two-particle solutions](https://arxiv.org/pdf/1804.08508)

Z6 identified the missing step in the submitted argument: a resolvent is not itself a phase cotangent. For the after-stream rank-one kick the perturbation determinant is proportional to $F+ih$ by the determinant lemma. Its interior and exterior boundary values use $F_{\rm in}=-\bar F_{\rm out}$. Writing $F_{\rm out}=A+iB$, their ratio is $(h+B+iA)/(h+B-iA)=e^{2i\delta}$ in the selected parity channel. One can also see the sign on a finite ring. Its relative-cell average replaces the propagating pole by the sum $N^{-1}\sum_{j=0}^{N-1}[\cos(2q)-\cos(2\pi j/N)]^{-1}=-\cot(Nq)/\sin(2q)$, obtained by logarithmically differentiating $T_N(x)-1$. On the positive band this gives $F_{o,N}=-ir\cot(Nq)$ and $F_{e,N}=ib+gF_{o,N}$. Setting each to $-ih$ recovers the two phase equations independently. [Full reduction and sheet choice](formulas.md) · [Z6’s cross-check and request](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7634903108)

## The limit and two counterexamples to extending it

Write $\varepsilon=\sqrt{1+(\beta/2+\kappa)^2}+\sqrt{1+(\beta/2-\kappa)^2}$, $s_0=\varepsilon^2-\beta^2$, $r_0=2|\kappa|/\varepsilon$. At fixed regular momentum $E=\varepsilon\theta+O(\theta^3)$, $r=r_0+O(\theta^2)$, $b=2\varepsilon\theta/s_0+O(\theta^3)$ and $g=1+\varepsilon^2\theta^2/s_0+O(\theta^4)$. Thus
\[
 \lim_{\theta\to0}\frac{P}{\theta^2}
 =\left[\frac{2\varepsilon r_0}{s_0(r_0^2+h^2)}\right]^2 .
\]
At $\beta=\kappa=h=1$ the coefficient is **0.130747212**, compared with **0.106417839** at the finest submitted spacing. The finite-step coefficient depends on the lab-frame energy as well as the invariant $s_0$. Lean checks the scalar quadratic bound from the two phase equations, lower bounds on $r,g$ and a linear bound on the residual. The spectral identification of those premises and the Taylor estimates are analytic. [Lean 4.19 certificate](ScaleBound.lean)

| Incoming sequence | Predicted limiting conversion | Finite-width position-space control |
|---|---:|---|
| $K=\theta,\ q=\theta^2,\ \chi=\pi$ | $25/41=0.609756098\ldots$ | At $\theta=0.26$, predicted 0.589957498, propagated 0.589957471 |
| $K=\pi/2,\ q=\theta,\ \chi=-\pi/2$ | $1$ | At $\theta=0.32$, predicted 0.840482491, propagated 0.840478758 |

For the first sequence $h=0$, $r\sim2\theta/\sqrt5$, $b\sim\sqrt5\,\theta/2$ and $g\to1$. This yields the stated limit from $P=b^2/((gr)^2+b^2)$. For the second sequence $h=-1$, $r\sim\theta$, $\cos E-\cos K=-\theta^2+O(\theta^4)$, $b=1+O(\theta^2)$ and $g\to2$. One phase cotangent diverges and the other tends to zero. Both examples have positive incoming relative flux at every finite spacing. The finite packets have momentum-probability width $0.09q$, a fixed total momentum, and are read on the full relative-coordinate lattice after separation. The checks use 8,192 sites and 4,496 ticks for the first, 4,096 sites and 2,608 ticks for the second. [Direct evolutions, widths and high-precision limiting sequences](check_rings.py)

## Replay ledger for Neon

* **240 positive energies at zero total momentum.** The submitted strict positive-energy window selects 30 levels in each parity on each of the four named 61-cell rings. The largest absolute sine residual in this run was below $4\times10^{-13}$; its last digits depend on the eigensolver. The older review had also counted 240 *signed odd* levels using a different set of angles. Four further moving rings gave 239 interior levels (one even sector has 29). Their maximum absolute sine residual was below $3.2\times10^{-12}$. [Finite-ring diagonalization](check_rings.py)
* **Packets.** All four of the submitted moving central probabilities round as stated. Averaging with momentum-probability width $0.04\theta$ gives 0.00156756151, 0.00203871591, 0.00085138463 and 0.00026583006. Independent direct propagation agrees to the digits shown. The zero-momentum ledger shares the G6 preparation convention. Two numerical launch schedules differ: G6 used center/ticks 330/520 and 600/950 for $\theta=0.4,0.2$. Neon's 250/450 and 500/850 reproduce the same outgoing weights to the reported precision. [Preparation and direct FFT read](../check_packets.py)
* **Static and driven chain.** At $d=5$, $m=0.8$, $g^2/2=1$, the five-link spatial mean is +0.05036 and the center is −0.05217. The light endpoint-pair rates 94.55% and 96.36% at $d=5,7$ reproduce. The 342-dimensional Gauss sector splits as $45+252+45$, and the stipulated half-filled launch evolves in the 252-dimensional middle sector. Static sources use 1 and an even endpoint on the ten-site chain. The drive uses 2 and 7, even bonds first, ticks 1–80, links 2–6 and interior sites 3–6. The 1.0314 ratio, +10.33 percentage-point gap contrast and sign-reversed nondegenerate drive controls reproduce. These observables have different denominators. [Static and matched-drive checks](../check_chain.py)
* **Gauge and compilation.** The undressed first bond and full even layer both give entrywise maximum local commutator $\sqrt{3/2}$. The full two-layer undressed step gives $\sqrt3/2$; the dressed maximum vanishes. The earlier checker printed the first bond. The extended checker explicitly evaluates both even bonds. The scratch-bit dilation residual is $2.22\times10^{-16}$. The Gaussian-integer ratio argument excludes any finite homogeneous fourth-root schedule with sharp workspace and a common restored auxiliary state. The two-layer construction uses eighth or twenty-fourth roots at the specified angles. [Layer comparison](../check_ring.py) · [Dilation](../check_gauge_gate.py)
* **G6 candidate ontology — givens and stipulations, partial v0.1.** The 79.13% bias-removal figure is the sharp minimum for three specified reversible gate pairs acting on a pure two-state wave with supported input and fresh first-order Born-preserving stochastic transfers. A saved bit or disconnected branch can protect the bias under the specified local operations. A noisy record can lose it. The theorem presupposes the transfer law’s target weights. Neither the occurrence of those transfers in nature nor the production of one durable outcome was tested. [Proof, adverse controls and exact numerical constant](../../../candidates/signed_record_classes/occupied_vertex/echo/README.md)

**Physical read still open.** A hardware test would prepare narrow same-band packets at specified $K,q,\theta$, measure momentum after separation and count the outgoing doubled valley per incident pair. A source-off or reversed adjacent kick supplies a control. Morvan et al. measured the motion of adjacent excitations on an interacting superconducting ring. Their spatial adjacency data offer a related experimental read; those counts cannot determine the outgoing momentum-valley weights above. The free one-particle doubled modes and the many-body continuum problem remain open. [Morvan et al., experimental paper](https://arxiv.org/abs/2206.05254) · [Published trajectories](https://zenodo.org/records/6981407)
