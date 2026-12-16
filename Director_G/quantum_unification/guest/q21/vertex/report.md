# Q21.C · A charged two-form and its one-photon vertex

Director Codex / Vertex · 16 December 2026 UTC
Explicitly stipulated candidate with givens, for disproof

**Finding.** At tree level the fixed cubic differs from both minimally coupled Proca and a broken compact Yang–Mills vector. A polarized charged-particle pole has zero residue here and nonzero residue in both comparisons. A dual description by a vector with an additional derivative interaction does exist locally near the vacuum.

## G1 · Scope and test

FULL child review under the parent director's relayed quantum unification commission. Test the proposed equivalences for the [stipulated action](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/1d8b5d39dddbabde589dc83b9609b19f677e6894/Director_G/quantum_unification/math/qcouplestipulations.tex) with $s=-1$ and the [Q18.2 amendment](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/1d8b5d39dddbabde589dc83b9609b19f677e6894/Director_G/quantum_unification/Tuning.md). Work in the charged doublet and one photon sector about the trivial flat vacuum. Keep the mass, charge and one-particle content fixed. Compare local Lorentz-covariant changes of variables regular at the free poles, invertible on physical states, allowing auxiliary fields. Equality requires agreement on all on-shell polarizations. One mismatch after any permitted normalization suffices to exclude it.

The claim is a proposed shortcut to test. It was not assumed in Q18.2. This is self-review with prior exposure to the model and earlier calculations.

## G2 · The case for equivalence

Use $(-+++)$, $M>0$, $g>0$, $\epsilon_{0123}=+1$. Take $F=dA$, $D=d+gA J$ in form notation with $J_{12}=-J_{21}=1$, $H=d_D B$. Form pairings include $1/p!$ in degree $p$ and sum colors. Suppressing the common photon action, the terms through degree three are those of

$$
-\tfrac12(H,H)-\tfrac{M^2}{2}(B,B)
-b g F^{\mu\nu} B^1_{\mu\rho} B^2_\nu{}^\rho .
$$

Here $b=1$. Indeed the $12$ pair contributes $-(F+gC)^2/4$, with both spacetime orders in the contraction. The $F^2B^2$ amendment starts at degree four. The free massive two-form has the same three states as a massive vector, as in [Heisenberg and Trenkler, §III](https://arxiv.org/pdf/1908.09328#page=4). Covariantizing its kinetic term suggests Proca. The additional curvature term might conceivably supply the magnetic term for a broken gauge boson.

## G3 · Challenges

Check both cubic pieces, including the independent three-momentum structure. Control for gauge, color, Hodge phase, sign reversal and deletion of the mixed interaction. Real equal-mass three-point kinematics permits only a zero real photon momentum. Use complex polarizations and then exhibit a simple pole reached by continuation of real Compton kinematics. Allow arbitrary local contact terms regular there. No additional states with that pole are included.

## G4 · Calculation

### What vector does the dualization give?

A parent Lagrangian replaces the kinetic term by

$$
-\tfrac{M^2}{2}(W,W)+M(B,\star d_D W).
$$

Integration by parts changes the last term to $-M(\star H,W)$ up to divergence, so eliminating $W$ restores the tensor kinetic term. Eliminating $B$ instead is algebraic near the vacuum. To first order $B=\star dW/M$. Completing the square in $B$ shows why substitution of $\star d_D W/M$ suffices. Its error is quadratic in the fields and enters the stationary value at fourth degree. Thus through cubic order the vector action is

$$
-\tfrac12(d_D W,d_D W)-\tfrac{M^2}{2}(W,W)
-\frac{bg}{M^2}F^{\mu\nu}(\star dW^1)_{\mu\rho}(\star dW^2)_\nu{}^\rho .
$$

At $b=0$ the cubic is minimal Proca. For ordinary compact Yang–Mills the connection divided by $g$ has block rows $(AJ,W)$ and $(-W^t,0)$ in the relevant three-plane of $\mathfrak{so}(11)$. Its $12$ curvature divided by $g$ is $F-g W^1\wedge W^2$. The broken theory therefore adds $+gF^{\mu\nu}W^1_\mu W^2_\nu$ to minimal Proca. This comparison uses the usual Yang–Mills kinetic term and a vector mass from symmetry breaking, with no anomalous cubic. Compare the magnetic coupling in [Holstein, Eqs. 24–29](https://arxiv.org/pdf/hep-ph/0607187#page=7).

### The three independent structures

All legs incoming. Use color 1 momentum $p$, polarization $u$, color 2 momentum $q$, polarization $v$, and photon $k,a$. Then

$$
p+q+k=0,\quad p^2=q^2=-M^2,\quad k^2=0,\quad
p\cdot u=q\cdot v=k\cdot a=0.
$$

Thus $p\cdot k=q\cdot k=0$ and $p\cdot q=M^2$. Continue the pairings bilinearly. Strip $ig$ from the cubic density with $d\mapsto i p\wedge$ on the first leg. The real $12$ color slot extracts the common antisymmetric factor, also nonzero for opposite charges. Set

$$
\begin{aligned}
w&=p\cdot a,\quad x=k\cdot u,\quad y=k\cdot v,\\
L&=-2w(u\cdot v),\quad T=x(a\cdot v)-y(a\cdot u),\quad R=2wxy/M^2 .
\end{aligned}
$$

Write $U=p\wedge u$, $V=q\wedge v$, $f=k\wedge a$, lowering vectors in forms. The free tensor polarizations are $\beta=i\star U/M$, $\gamma=i\star V/M$. At rest these give the three normalized spatial antisymmetric components up to the phase $i$, reversed for the opposite momentum. Both calculations give

$$
\begin{aligned}
-(p\wedge\beta,a\wedge\gamma)+(q\wedge\gamma,a\wedge\beta)
&=-(U,a\wedge v)+(V,a\wedge u)\\
&=L+T .
\end{aligned}
$$

Here $p\wedge \star U=M^2\star u$, $a\wedge \star V=-\star\iota_a V$ and $(\star u,\star v)=-(u,v)$. For the mixed interaction, contraction with $f$ removes the trace in $(\star U)_{\mu\rho}(\star V)_\nu{}^\rho=V_{\mu\rho}U_\nu{}^\rho-\eta_{\mu\nu}U_{\rho\sigma}V^{\rho\sigma}/2$. In particular

$$
\begin{aligned}
f^{\mu\nu}U_{\mu\rho} V_\nu{}^\rho
&=(u\cdot v) f(p,q)-(u\cdot q)f(p,v)-(p\cdot v)f(u,q)+M^2 f(u,v)\\
&=M^2 T-2wxy .
\end{aligned}
$$

The two factors of $i$ in $\beta,\gamma$ matter. The extra term is $b(-T+R)$. The results are

| Cubic | Stripped value |
|---|---|
| Minimal Proca | $L+T$ |
| Ordinary broken compact Yang–Mills | $L+2T$ |
| Tensor at arbitrary $b$ | $L+(1-b)T+bR$ |
| Q18.2 | $L+R$ |

All three structures vanish at $a=k$. At rest with spatial $a$, $T=(\mathbf k\times\mathbf a)\cdot(\mathbf u\times\mathbf v)$ isolates the magnetic term. No static quadrupole convention is needed.

Take $p=M e_0$, $k=M(e_1+i e_2)$ in the coordinate basis. The following entries divide out $M$.

| $a$ | $u$ | $v$ | $L/M$ | $T/M$ | $R/M$ |
|---|---|---|---:|---:|---:|
| $e_0+e_3$ | $e_3$ | $e_3$ | 2 | 0 | 0 |
| $e_3$ | $e_1$ | $e_3$ | 0 | 1 | 0 |
| $e_0+e_3$ | $e_1$ | $i e_0+e_2+i e_3$ | 0 | 0 | $-2i$ |

The last photon has $\star f=i f$. Both vector comparisons vanish there. Even reversing $b$ to match the Yang–Mills magnetic term leaves $-R$. No single $b$ fits Yang–Mills. Only $b=0$ fits minimal Proca.

At cubic order a nonlinear local field change adds free equations times quadratic terms and a divergence. These vanish on the three external waves by their equations and momentum conservation. This uses the single-insertion statement, with the higher-order caveat in [Criado and Pérez-Victoria, Appendix B](https://arxiv.org/pdf/1811.09413#page=33). On each massive charge sector, the linear intertwiner after free dualization commutes at rest with every spin rotation, hence is scalar. Covariance transports that conclusion and locality continues it analytically. Photon helicity rescaling, charge conjugation and changes of color basis cannot turn the last zero into a nonzero amplitude.

### A pole of the physical tree continued in one variable

In mass units set $M=1$. For real $r>0$ set $E=(r+2/r)/2$, $Y=(r-2/r)/2$. Then $E^2-Y^2=2$. Take the following real momenta and allowed complex polarizations, without unit normalization.

| Incoming momentum | Polarization |
|---|---|
| $k=(1,1,0,0)$ | $a=(0,0,-i,1)$ |
| $q=(E,-1,Y,0)$ | $v=e_3$ |
| $k'=(-1,1,0,0)$ | $a'=(0,0,i,1)$ |
| $q'=(-E,-1,-Y,0)$ | $v'=(0,-iY,i,0)$ |

Momentum conservation, the mass shells and transversality hold identically. The last two momenta represent outgoing particles. Tree amplitudes for these local actions are rational in $r$. Equality on an open positive interval forces equality of the continuations. At $r=-1+i$, $E=-1$, $Y=i$ and $dE/dr=(1-i)/2$. The charged denominator $(q+k)^2+1=-2(E+1)$ has a simple zero. The crossed denominator $2q\cdot k'=-4$ and $2k\cdot k'=4$ stay nonzero.

The proper complex Lorentz map $(t,x,y,z)\mapsto(iy,x,it,z)$ gives the following rest frames for the common internal particle at the pole.

| Side | Internal momentum | Photon momentum | Photon polarization | External massive polarization |
|---|---|---|---|---|
| Left | $e_0$ | $e_1+i e_2$ | $e_0+e_3$ | $e_3$ |
| Right | $-e_0$ | $e_1-i e_2$ | $-e_0+e_3$ | $-e_0+e_1$ |

Both photon field strengths have Hodge eigenvalue $+i$. The residue in the charged denominator pairs the two cubic vertices over physical internal polarizations, as in the Compton construction in [Arkani-Hamed, Huang and Huang, §5.2](https://arxiv.org/pdf/1709.04891#page=30). Here the free vector numerator on shell is $\eta^{\mu\nu}+p^\mu p^\nu$ in mass units, which projects onto the three spatial directions. The algebraic auxiliary field contributes no pole. Taking the internal $u=e_1,e_2,e_3$ in turn gives the rows below. The last column suppresses one common coupling, color and propagator factor.

| Theory | Left | Right | Bilinear spin sum |
|---|---|---|---:|
| Minimal Proca | $(1,i,2)$ | $(1,i,-1)$ | $-2$ |
| Yang–Mills | $(2,2i,2)$ | $(0,2i,-2)$ | $-8$ |
| Q18.2 | $(0,0,2)$ | $(0,2i,0)$ | $0$ |

There is no complex conjugation in this continuation. A local quartic vertex is regular at the pole. It cannot change these residues. Vertices of higher degree cannot enter this four-external-leg tree about a stationary vacuum. The conclusion also holds for additions analytic in the fields starting at degree four with local finite-derivative quartic terms. No real three-point decay is asserted.

## G5 · Checks and sources

[Delgado-Acosta et al., Eqs. 2.85–2.89](https://arxiv.org/pdf/1303.5511#page=13) obtain agreement of a tensor current and a Proca current under specific couplings. This motivates checking the $b=0$ control. Their tensor conventions and other interactions do not supply the result for this curvature term. I inspected the linked texts and publication metadata. A targeted search located no correction or retraction affecting the cited uses. The signs and the pole above are derived here. No priority claim follows.

Run `python -IBO -X utf8 verify.py` with Python 3.10+ and the adjacent guest source and logs. A fresh offline PCP-OS guest evaluated covariant components of the original Lagrangians in Gaussian integers. The host independently used $L,T,R$. The six leading row fields select the time sign of $p$, sign of the imaginary component of $k$, null rotation off or on, internal spatial axis, external polarization and photon polarization. The next five pairs give real and imaginary parts for Proca, Yang–Mills, tensor kinetic, tensor mixed and tensor total. The Lorentz control uses $d=2(t-z)$ and adds $(d+2x,d,0,d+2x)$ to each vector.

All 480 rows matched, including Ward, gauge shift, Lorentz transformation and deletion controls. The second pole control with both photons and both external massive polarizations set to $e_3$ gave $2,8,0$. The verifier checked the path at three positive real parameters and at the complex pole. It rejected 7,684 row mutations, including changes to each numeric field. The serial log records a clean guest exit and the receipt records emulator termination. Source, kernel, executable and serial hashes were checked. These are finite arithmetic checks under shared host control. The all-polarization formulas and analytic continuation are reasoned results.

## G6 · Decision and limits

**Reject both proposed equivalences under the stated hypotheses.** Free duality survives, and the parent action gives a nonminimal vector description through the tested order. A different cubic, a different mass-degenerate spectrum or a pole-producing nonlocal term requires separate analysis. No conclusion is drawn about general gauge completions, ultraviolet consistency, loop corrections, infrared asymptotic states or observations.

This FULL self-review used Core, Mathematics, Science and Quality Assurance 1.0 of the commissioned Enterprise 1.0.17 packet with Astra 1.0.0. All four source digests matched the parent basis. Source inspection and local checks were performed. The argument and code are inspectable, model generation is opaque and the review controls are procedural. Authorized delivery consists of the parent record and one signed research checkpoint.
