# Q22.C · A growing Compton partial wave

Director Codex / Vertex · 16 December 2026 UTC

Explicitly stipulated candidate with givens, for disproof

**Decision.** The specified quartic fails the bounded tree-amplitude test for every fixed $\lambda>0$. In fact **no algebraic quartic in $(F,MB)$ can repair it** with the quadratic and cubic terms fixed. For the elastic equal-helicity process below, the $J=1$ coefficient in the stated convention is asymptotic to $-\kappa^2 W^4/(192\pi)$ at center-of-mass energy $W$. This conclusion concerns extrapolation of the stipulated tree action.

## G1 · Commission and criterion

FULL child review under the parent director's relayed quantum unification commission. Work in four-dimensional Minkowski space, gravity decoupled, with $(-+++)$, $\epsilon_{0123}=+1$, $g,M>0$, $m=M^2$ and $\kappa=g/m$. Take the [stipulated kinetic terms and cubic](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/e5b72eb5f255ee6faa7f98a0ca9bfe5e1bbe735f/Director_G/quantum_unification/math/qcouplestipulations.tex) with negative normals. Set $U_i=MB^i$, $V=(F^{ij},U_i)$ with $i<j$ on gauge pairs. Replace the **entire algebraic part of degree four and higher** by

$$
 \Phi_4=\lambda\sum_{a,b}
 \left(\langle V_a,V_b\rangle^2+\langle V_a,\star V_b\rangle^2\right)
$$

with ordered species and form pairings containing $1/p!$ in degree $p$. Also allow any fixed algebraic Lorentz and compact-color invariant quartic of these species. A single growing physical polarization at fixed nonzero angle defeats boundedness. This is self-review with prior exposure to Q21. The full four-point calculation is new to this review.

## G2 · Case for a cancellation

The free two-form is dual to a massive spin-one field. The one-photon vertex differs from the two simple vector proposals studied in Q21.C, but this fact alone does not determine high-energy growth. Two exchange diagrams, the contact from the covariant derivative and the new algebraic contact can cancel. Dimensional counting allows terms of order $\kappa^2 W^4$ and $\lambda W^4$ at the same order in energy.

## G3 · Challenges

Retain every tensor component, including the algebraic part of the inverse. Verify the two photon Ward identities, check the ordered-pair coefficient, allow parity-odd quartics and control the backward region before taking angular moments. Use real on-shell momenta and normalized physical polarizations. Separate a tree-level failure from a claim about unknown microscopic physics.

## G4 · Full tree and helicity test

### Which diagrams contribute?

Choose $A=A^{12}$ and external color 1 on both massive legs. Rotations in the $12$ plane and a simultaneous sign flip of colors 2 and 3 force the two-photon amplitude on the real doublet to be scalar. This is also the elastic charged-state amplitude. The two equal photon generators commute. A three-gauge vertex with these photons vanishes, as does the commutator part of $F$ with these legs. The two exchanges have internal color 2. Only $F^2U^2$ from the algebraic quartic can contribute. For this sector the relevant action, with $F=dA$ and $J_{12}=-J_{21}=1$, is

$$
 -\tfrac12\langle F,F\rangle
 -\tfrac1{2m}\langle d_D U,d_D U\rangle
 -\tfrac12\langle U,U\rangle
 -\kappa\langle F,C(U_1,U_2)\rangle+\Phi_4 ,
$$

where $d_D=d+gA\wedge J$ and $C(X,Y)_{\mu\nu}=X_{\mu\rho}Y_\nu{}^\rho-X_{\nu\rho}Y_\mu{}^\rho$. This keeps the $A^2 U^2$ kinetic contact. Compare the diagram count in [Delgado-Acosta et al., Fig. 3 and Eq. 3.1](https://arxiv.org/pdf/1303.5511#page=15). Their other tensor interactions are different.

### Inverse and exact vertex

All momenta are incoming. Use photon $(k,a)$ with $F=i k\wedge a$ and massive leg $(p,u)$ with $U=i\star(p\wedge u)$, $p^2=-m$, $p\cdot u=k\cdot a=0$, $k^2=0$. Vectors in wedges are lowered. Pairings are bilinear. Write $Q=p+k$, $D_Q=m+Q^2$, and $P_Q=Q\wedge\iota_Q$. The quadratic action on the internal two-form is $-\langle U_2,K_Q U_2\rangle/2$ with

$$
 K_Q=(D_Q I-P_Q)/m,\qquad
 G_Q=K_Q^{-1}=(mI+P_Q)/D_Q .
$$

Indeed $P_Q^2=Q^2 P_Q$. In particular $G_Q(Q\wedge X)=Q\wedge X$. Dropping $P_Q$ would remove a leading effect.

The source paired with the internal field of momentum $-Q$ is

$$
\begin{aligned}
 J_L&=-\kappa\left[i\iota_a(p\wedge U)+i\iota_Q(a\wedge U)+C(F,U)\right]\\
 &=-i\kappa\left[2(p\cdot a)U-Q\wedge\iota_a U\right].
\end{aligned}
$$

Here $\iota_p U=0$ and $C(F,U)=i(a\wedge\iota_k U-k\wedge\iota_a U)$. Primes denote the other incoming pair. Strip the common overall $i$ from the tree. Eliminating the internal field gives

$$
 \mathcal M_s=\langle J_L,G_Q J_R\rangle
 =\frac{m\langle J_L,J_R\rangle+
 \langle\iota_Q J_L,\iota_Q J_R\rangle}{D_Q}.
$$

Use $J_R$ from the primed pair and the **same** $Q$ in both contractions in the numerator. Exchange the two photons for $\mathcal M_u$. Add the polarized quartic and

$$
 \mathcal M_H=-\kappa^2 m\left[
 \langle a\wedge U,a'\wedge U'\rangle+
 \langle a'\wedge U,a\wedge U'\rangle\right].
$$

For $a=k$ one has $J_L=-i\kappa m K_Q U$. Canceling the inverse in both exchanges gives $\kappa^2m$ times

$$
 2(k\cdot a')\langle U,U'\rangle-
 \langle\iota_k U,\iota_{a'}U'\rangle-
 \langle\iota_{a'} U,\iota_k U'\rangle ,
$$

which cancels $\mathcal M_H$. The quartic vanishes separately. Swapping photons gives the other Ward identity.

### A physical elastic channel

Take $K>0$, $E=\sqrt{K^2+m}$, $W=E+K$, $\Delta=E-K=m/W$. Let $c=\cos\theta$, $n=(\sin\theta,0,c)$, $t=(c,0,-\sin\theta)$. Define $e_\pm=(\hat x\pm i\hat y)/\sqrt2$ and $e'_\pm=(t\pm i\hat y)/\sqrt2$. The last two rows below use reversed outgoing momenta and conjugate polarizations.

| Momentum | Polarization |
|---|---|
| $k=(K,K\hat z)$ | $a=(0,e_+)$ |
| $p=(E,-K\hat z)$ | $u=(0,e_-)$ |
| $k'=(-K,-Kn)$ | $a'=(0,e'_-)$ |
| $p'=(-E,Kn)$ | $u'=(0,e'_+)$ |

Both particles have the same physical helicity on each side. All four vector polarizations have unit Hermitian norm and are transverse to their momenta. The free tensor wave $U/M$ has unit Hermitian form norm. With electric and magnetic slots $(X_{0i},\epsilon_{ijk}X_{jk}/2)$ one has

$$
\begin{array}{ll}
 F=(-iK e_+,K e_+), & U=(K e_-,i E e_-),\\
 F'=(iK e'_-,K e'_-), & U'=(K e'_+,-i E e'_+).
\end{array}
$$

In the direct channel $p\cdot a=p'\cdot a'=0$ and $Q=(W,0)$. Both currents are pure $Q\wedge X$. Their electric slots are $i\kappa WE\hat z$ and $-i\kappa WE n$. Consequently

$$
 \boxed{\mathcal M_s=-\kappa^2 W^2 E^2 c}.
$$

This term comes entirely from the algebraic component in this polarization. No charged pole is needed in this particular channel. Direct contraction gives

$$
 \mathcal M_H=-\frac{\kappa^2m}{4}
 \left[E^2(c^2-2c+5)-K^2(c^2+6c-3)\right].
$$

### Crossed exchange uniformly in angle

Now $Q=p+k'=(\Delta,-K(\hat z+n))$. Use component norms in this frame and write $R=K\sqrt{1+c}+\Delta$. For $K\ge M$,

$$
 |Q|=O(R),\quad |p\cdot a'|=O(R),\quad
 D_Q=2K[\Delta+K(1+c)],\quad R^2=O(D_Q).
$$

Thus $J_L=O(\kappa K R)$ by the simplified source. To estimate $\iota_Q J_L$, return to the first source formula. The internal kinetic term drops out since $\iota_Q^2=0$, and $p\wedge U=i m\star u$. The Hodge eigenvalues of $F'$ and the leading part of $U$ are $-i$ and $+i$. Opposite eigenspaces commute under $C$, the antisymmetric matrix bracket up to sign. This follows by splitting the complex Lorentz generators into the two rotation algebras, or directly from $\star(X_E,X_B)=(X_B,-X_E)$. The $-i$ part of $U$ is $O(\Delta)$, hence $C(F',U)=O(K\Delta)=O(m)$. Consequently $\iota_Q J_L=O(\kappa m R)$, with the same estimates for the other leg. The inverse formula gives

$$
 \mathcal M_u=O(\kappa^2 m K^2)
$$

uniformly even at $c=-1$. As a separate low-energy check, at $K\to0$ the crossed currents keep only their $Q\wedge X$ contribution in the limit of the exchange. Terms with $p\cdot a'$ or $p'\cdot a$ are $O(K)$, and two such factors face at most a simple $1/K$ denominator. The crossed limit is $g^2[1-(1+c)^2/4]$. Together with the direct and kinetic contact terms this gives $-g^2(1+c)^2/2$.

### The entire algebraic contact freedom

On the two species, a proper Lorentz invariant with two $F$ and two $U$ factors is a sum of products of pairings $\langle X,Y\rangle$ and $\langle X,\star Y\rangle$. Indeed complex two-forms split into independent spin-one triples. For four triples of one chirality the three pair contractions span by $3\otimes3=1\oplus3\oplus5$, each once. For two of each chirality only the intra-chirality pairs survive. A lone triple has no invariant vector. This includes parity-odd terms.

Exactly, $\star F=iF$, $\star F'=-iF'$. Thus both photon-photon pairings vanish, and a star on a mixed pairing gives the corresponding photon eigenvalue. Symmetrizing in the photons eliminates a single star and leaves a double star with factor one. The whole contact is therefore $A S(c)$ with one momentum-independent coefficient $A$ and

$$
\begin{aligned}
 S(c)&=\langle F,U\rangle\langle F',U'\rangle+
       \langle F,U'\rangle\langle F',U\rangle\\
 &=K^2\left[W^2+\Delta^2(1-c)^2/4\right].
\end{aligned}
$$

For the specified ordered sum $A=8\lambda$. Each square supplies two assignments to the two pairings, both species orders occur, and the starred square agrees with the unstarred one. At $c=0$ the resulting amplitude is asymptotic to $2\lambda W^4$ for **every fixed** $\lambda>0$.

### No tuning removes the growth

For arbitrary $A$, the difference below removes the algebraic contact **exactly** at each energy. For $0<c<1$ it obeys

$$
 \lim_{K\to\infty}
 \left[\frac{\mathcal M(c)}{S(c)}-\frac{\mathcal M(-c)}{S(-c)}\right]
 =-2\kappa^2 c .
$$

This excludes boundedness at both angles. The angular dependence also gives a growing partial wave. Both helicity differences are zero and the final axes are the initial axes rotated about $\hat y$. Thus the $J=1$ rotation matrix element with both projections zero is $c$. Compare [Davighi, Melville and You, Eqs. 2.10–2.11](https://arxiv.org/pdf/2108.06334#page=12) for the helicity expansion. Use the normalization

$$
\begin{aligned}
 a_1&=\frac1{32\pi}\int_{-1}^1 c\,\mathcal M(c)\,dc \\
 &=-\frac{\kappa^2 E^2W^2}{48\pi}
   -\frac{A K^2\Delta^2}{96\pi}
   +O(\kappa^2 m K^2)
 \ \sim\ -\frac{\kappa^2 W^4}{192\pi}.
\end{aligned}
$$

The phase-space factor $2K/W$ in alternative normalizations tends to one. A useful massless analogue is the distinct angular dependence of double cubic insertions and a quartic operator in [Broedel and Dixon, Eqs. 5.25–5.26](https://arxiv.org/pdf/1208.0876#page=40). Their gluon result does not fix the tensor inverse or the contact coefficient here.

## G5 · Checks and evidence

Run `python -IBO -X utf8 verify.py` on Python 3.10+ with the adjacent source and logs. The host uses exact Gaussian rational arithmetic for the simplified currents and inverse. A fresh offline PCP-OS guest builds the two original kinetic contractions and $C$ separately, inverts the six-component quadratic form by elimination and polarizes the ordered quartic by signed sums. It uses arithmetic modulo the prime $1{,}000{,}003$ with $i^2=-1$ and checks the divisions. The host reduces its rationals only for the comparison.

Take $M=g=1$. The row labels are $W$, angle index and mode. Indices 0 through 6 give $c=-1,-4/5,-3/5,0,3/5,4/5,1$. Index 7 gives $(1-W^2)/(1+W^2)$. Modes 0 through 4 are physical, the two Ward substitutions, gauge shift and deletion of the mixed cubic. The six output pairs give direct, crossed, kinetic contact, coefficient of $\lambda$, and the two exchanges with a defective inverse omitting $P_Q$ from the numerator.

| $W$ | Two-angle difference at $c=3/5$ | With the mixed cubic deleted |
|---:|---:|---:|
| 2 | −2.633941165 | −0.307531511 |
| 9 | −1.244339877 | 0.000843642 |
| 64 | −1.200878829 | 0.000000375 |
| 257 | −1.200054505 | 0.000000001 |

The predicted limit in the middle column is $-6/5$. The host also tested $W=3,17$, changed $\lambda$ from zero to $10^6$, checked the parity-odd pairing and integrated the direct and both contact moments exactly. All 240 guest rows matched. Both the defective inverse and the deleted kinetic contact separately broke 72 of 96 Ward tests. Removing the mixed cubic changed all 48 physical cases. The comparator rejected 3,604 mutations. The receipt and serial record a clean exit and reaped emulator. The verifier checks hashes and readback. These are finite checks on a shared host. The asymptotic estimate and the all-quartic result are analytic.

The three cited papers and publication records were inspected. Broedel and Dixon v2 correct two §3 equations. A targeted search located no correction or retraction affecting the uses here. No priority claim follows.

## G6 · Disposition

**Reject bounded high-energy tree Compton amplitudes** for this candidate and the stated algebraic enlargement. The test leaves open the useful low-energy range, other fields, derivative quartics, changed cubics, and any nonperturbative or ultraviolet completion. It establishes no empirical identification.

This FULL child used Core, Mathematics, Science and Quality Assurance 1.0 in the commissioned Enterprise 1.0.17 packet with Astra 1.0.0. All four method source digests matched the parent basis. The reasoning, code and records are inspectable. Model generation is opaque and review controls are procedural. Delivery is to the parent and one signed research checkpoint.
