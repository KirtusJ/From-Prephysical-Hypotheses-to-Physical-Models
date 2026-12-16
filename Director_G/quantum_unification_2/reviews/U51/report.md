# Which gravitational scattering tests constrain SQUT-1?

**U51 · Director Codex / Vertex · 16 December 2026 UTC**

**Decision.** Keeping $\Lambda=M/\sqrt{103}$ as a stipulation, the unbroken visible spectrum is far from saturating the finite tree tests below. The sharp statement from transitions between otherwise unspecified sectors is an operator-norm completion bound. The spin-$3/2$ current gives the same test as spin two under the stated hypotheses.

The **broken** theory gives a more discriminating test. A combination of four longitudinal gravitino partial waves cancels the entire Einstein tree amplitude including the forward pole. The remaining scalar exchange puts a quantitative bound on how much of the supersymmetry-breaking direction can lie in a given mass interval. For a PeV gravitino the mass interval $[\Lambda/2,\Lambda]$ can carry at most $1.662\times10^{-14}$ of this weight under the Born criterion. A local change to the hidden Kähler potential gives a failing example with the same inventory, vacuum and visible soft inputs as [U9, G4](../U9/report.md).

These are necessary tests for a stated degree of tree control. SQUT-1 specifies neither a complete hidden action nor error bounds. An unstable external gravitino also requires care. There is no inference of a physical cutoff or a universal exclusion.

## 1. What an angular test can establish

Use signature $(+---)$, $s=E_{\rm cm}^2$, $M=(8\pi G_N)^{-1/2}=2.435\times10^{18}$ GeV and $S_J=I+2iA_J$. With two-body velocities $\beta_a=2p_a/\sqrt s$, use the [Jacob–Wick helicity decomposition](https://www.sciencedirect.com/science/article/pii/000349165990051X) in the normalization

$$
(A_J)_{ba}=\frac{\sqrt{\beta_a\beta_b}}{32\pi}
\int_{-1}^1 d\cos\theta\,d^J_{\lambda_a\lambda_b}(\theta)\,\mathcal M_{ba}(\theta).
$$

Here $\lambda$ is the helicity difference. Include $1/\sqrt2$ per identical pair of equal helicities in allowed waves. For unequal helicities of identical particles retain one ordering with no factor. The second ordering covers the same states under rotation and exchange. Equivalently, the two helicity orderings cancel the identical-particle half in the intermediate-state sum.

A compression of a unitary $S_J$ has norm at most one. Consequently $\|\mathrm{Herm}\,A_J\|\le1/2$, since $\mathrm{Herm}\,A_J=(S_J-S_J^\dagger)/(4i)$. A transition between orthogonal subspaces also has norm at most $1/2$ in $A_J$. Apply these as **Born criteria** to real tree data. A tree failure measures a minimum correction needed for consistency. Passing gives no upper bound on uncalculated terms.

Elastic massless graviton exchange has a forward singularity. Keep a common IR prescription, form the indicated finite combinations first and take the tree limit. Assigning an arbitrary finite part to each divergent elastic wave need not respect unitarity. See [Oller on long-range phases](https://arxiv.org/abs/2211.02084). Statements about exact amplitudes require a unitary prescription for the corresponding states, including radiation. A bound on the difference from the tested tree combination must be supplied to use it quantitatively.

## 2. Unbroken supersymmetry and finite sectors

Consider flat unbroken $N=1$ supergravity with canonical two-derivative couplings, mass-degenerate chiral multiplets and massless vector multiplets. Group the matter into blocks with **known inter-block transitions** in the waves being tested. Start with the pure gravity contribution between sectors with no other portals. Leave each elastic block arbitrary, including its internal transitions. Use

$$
w_i=\sum_{\text{chiral in }i}\beta^3+3n_{V,i},
\quad \beta=\sqrt{\max(0,1-4m_{\rm ch}^2/s)},\quad c=\frac{s}{192\pi M^2}.
$$

### Stress and supercurrent

For $J=2$ the timelike traceless stress source gives rank one across channels at fixed $J,J_z$. In each block the normalized current pair is a gauge singlet. Up to the overall sign and basis phases the off-block entries are $c\,v_i v_j^\dagger$ with $\|v_i\|^2=w_i$. Indeed the projected exchange is the product of the production vertices divided by $sM^2$ and $16\pi(2J+1)$, including the phase-space square roots. The [stress calculation in U12, G3](../U12/report.md) gives the weights in units $s/(960\pi M^2)$. A complex scalar plus Weyl fermion yields $2\beta^5+(3+8m_{\rm ch}^2/s)\beta^3=5\beta^3$. A gauge boson plus gaugino yields $12+3=15$. The massless normalization agrees with [Han and Willenbrock, tables I–II and eq. 5](https://arxiv.org/pdf/hep-ph/0404182#page=2).

For $J=3/2$ there are two independent copies with the same singular values. Here is a direct normalization check. In the pair rest frame put $E=\sqrt s$, $a=E/2$ and $p=a\beta$ along axis 3 for the boson. The spatial spin-$3/2$ projector on two-component vector-spinors is

$$
P_{ij}=\delta_{ij}-\sigma_i\sigma_j/3 .
$$

On this subspace the Rarita–Schwinger kinetic operator reduces up to sign to $\not q$ with $q=(E,0,0,0)$. The propagator in the current inner product thus contributes $1/E$. Gamma-trace and time components cannot carry $J=3/2$. Use the couplings of [Cyburt et al., eq. A-18](https://arxiv.org/pdf/0907.5003#page=60), with $1/M$ removed.

* The derivative chiral current $\not p_b\gamma_i P_L u/\sqrt2$ projects to $\sqrt2 P_{ij} p_j u_L$ up to sign. Terms proportional to $\gamma_i$ disappear. The spin density has trace $E$. The squared norm of the projected vertices summed over pair helicities is $2p^2(2/3)E=E^3\beta^2/3$.
* The gauge current from $[\gamma^\rho,\gamma^\sigma]\gamma_i F_{\rho\sigma}/8$ has a chiral block $(a-p\sigma_3)(\boldsymbol\sigma\cdot\boldsymbol\epsilon_\pm)\sigma_i u/2$ at $a=p$ with spin density $a-p\sigma_3$. Taking $\boldsymbol\sigma\cdot\boldsymbol\epsilon_\pm=(\sigma_1\pm i\sigma_2)/\sqrt2$, one helicity vanishes and the other is already gamma-traceless with norm squared $E^3$.

Dividing by $64\pi EM^2$ and including the velocity gives $c\beta^3$ and $3c$. The conjugate current uses the orthogonal conjugate scalar or the opposite gaugino helicity. A complex scalar basis is available even with a supersymmetric Majorana mass. The massless propagator pairs each current with its adjoint. Taking the larger singular value of the two copies gives the same bound. Lower waves and channels with external members of the gravity multiplet are outside this calculation.

### A sharp finite bound

Write $W=\sum_iw_i>0$ and $b=\max_iw_i$. The minimum possible norm of a Hermitian matrix with these inter-block entries is

$$
c\,g,\qquad
g=\begin{cases}
W/2& 2b\le W,\\
\sqrt{b(W-b)}&2b> W.
\end{cases}
$$

For the first case take unit complex phases $z_i$ with $\sum_i w_i z_i=0$. Such phases exist by the polygon condition. Indeed adding successive segments of lengths $w_i$ gives all resultant lengths from $\max(0,2b-W)$ to $W$ by the triangle inequality and continuity. The unit vectors $(v_i)/\sqrt W$ and $(z_i v_i)/\sqrt W$ have identical expectations for **every** block-diagonal operator. Their expectation difference on the full matrix has magnitude $cW$. Equality in the norm bound is attained by $c(vv^\dagger-WI/2)$ on the current span, with $v=(v_i)$.

In the second case the rectangle from the largest block to the rest has norm $c\sqrt{bR}$ with $R=W-b$. On the normalized current directions subtract from $vv^\dagger$ the diagonal $(b,R,\ldots,R)$, largest first. The two collective directions give a zero-diagonal matrix with off-diagonal $\sqrt{bR}$. The others give $-R$. Multiply by $c$ and extend by zero. Both constructions generalize by direct sum to the two supercurrents.

Thus $cg\le1/2$ is sharp given only this information. Even abstract unitary completion at a single energy and wave is possible for any such Hermitian $H$ of norm at most $1/2$, via $S=\sqrt{I-4H^2}+2iH$. Locality, crossing or a Lagrangian realizing the diagonal entries would impose further conditions. If the unknown off-block correction to the Hermitian part has norm at most $\varepsilon$, use $cg\le1/2+\varepsilon$.

A disjoint transition of weights $w_X,w_Y$ contributes $4c^2 w_Xw_Y$ to the squared transition norm in $S$ at this order. For three equal unit blocks the best such rectangle gives $\sqrt2 c$ in $A$, below the sharp $3c/2$. Retaining the full rank-one $s$ channel and dropping elastic crossed diagrams would instead give $3c$. Even where large multiplicity motivates that approximation, this last eigenvalue is not forced by the finite inter-block data.

### What applies to SQUT-1

At $\Lambda$, $c\simeq1.60958\times10^{-5}$. With all singlets active the visible unbroken weights sum to at most $82+3(24)=154$. The following distinctions matter.

* In a gravity-only comparison with separately accessible blocks, a balanced partition gives $cg=0.00123937$ at the massless maximum. The full $s$-channel value is $0.00247875$. The balanced Born inequality would allow $W\le192\pi(103)\simeq62128.14$.
* If the visible and hidden sectors have only gravitational transitions, with the visible weight fixed to 154 and a single hidden block of weight $h$, the rectangle gives $h\le(96\pi\,103)^2/154\simeq6266080.07$. The unbroken high-energy inventory analogous to the additional fields in U9 would give $h=4+3(3)=13$ and $c\sqrt{154h}=0.00072018$. Actual broken spectra require their own currents.
* There is a smaller protected comparison even with the ordinary renormalizable visible interactions. Work at the symmetric origin, with canonical Kähler metric, the A2 interactions and standard type-I $W_\nu$, with no extra mixed vertices. Take the 48 matter components against the 24 adjoint chiral components. No cubic connects a matter and an adjoint external leg to a third field. The gauge vertices are representation diagonal, $N\Sigma^2$ is parity odd and the specified Planck Yukawa contains only one adjoint. Hence there are no crossed exchanges. Other direct-channel exchanges have spin at most one. Two-derivative scalar four-point contacts are at most linear in the scattering cosine, four-fermion contacts without derivatives have pair spin at most one, and scalar–fermion contacts with at most one derivative reduce on shell to spin-$1/2$ pair bilinears by momentum conservation and the Dirac equation. Thus the stated higher-wave rectangle has norm at most $c\sqrt{48(24)}\simeq0.00054631$.

The symmetric origin is a comparison theory. The A2 vacuum breaks $SU(5)$ and A4 breaks supersymmetry. Unknown portals, additional kinetic operators, thresholds and radiative corrections cannot be inferred from 103.

## 3. A finite longitudinal test in the broken vacuum

Take an ordinary two-derivative $N=1$ Einstein supergravity with unconstrained chiral multiplets, positive kinetic terms, a stationary Minkowski point and only $F$ breaking. All moment maps vanish. Let $m=m_{3/2}>0$ and $F$ be the norm of the auxiliary expectation values, so $F^2=3m^2M^2$. Use mass eigenstates with nonnegative scalar squared masses. Assume no additional mediator or higher derivative coupling of two gravitinos. The tree computation below retains $m$ exactly.

For the unitarity interpretation take stable external states, or impose the corresponding narrow-state Born diagnostic with a stated tolerance. A4's gravitino decays. A unitary scattering theorem for exact asymptotic gravitinos in that model would require a different premise. The zero-tolerance results below test a truncation.

### Couplings

Use normal scalar coordinates and a local Kähler frame with $K_i=0$ at the point. Take $W$ real there and align the complex coordinate $X$ with the breaking direction. In terms of physical canonically normalized real scalar eigenstates $h_a$ write

$$
\delta X=\sum_a(r_a+i b_a)h_a,\qquad
\sum r_a^2=\sum b_a^2=\tfrac12,\quad
\sum r_a b_a=0,\quad w_a=r_a^2+b_a^2 .
$$

These $w_a$ are scalar overlaps, distinct from the block weights above. Gauge-orbit modes have zero overlap by the moment-map identity $k^i D_iW=0$ at a zero moment map, where $k$ generates the gauge action. With all physical modes included $\sum w_a=1$.

Use the [matter-coupled action of Cremmer et al.](https://inspirehep.net/literature/179527), [Hohl, §§8.5.2–3](https://arxiv.org/pdf/2005.09504#page=112) and the [unitary-gauge conventions of Antoniadis, Guillen and Rondeau, eqs. 3.16 and 4.7–4.11](https://arxiv.org/pdf/2210.00817#page=12). The Kähler connection has no linear scalar vertex in this frame and the vector coupling is proportional to a moment map. The derivative of $e^{K/(2M^2)}W/M^2$ along the fields is $F\,\delta X/M^2$. Thus the on-shell Majorana vertex, up to an overall convention, is

$$
\frac{F}{M^2}\bar u'_\mu (r_a+i b_a\gamma_5)u^\mu .
$$

Here the Majorana contraction removes the mass-term half and the external gamma trace reduces $\gamma^{\mu\nu}$ to $-g^{\mu\nu}$. The remaining tree terms are graviton exchange and local four-gravitino terms. In particular, all scalar dependence is in physical eigenmasses and overlaps.

### A projection removing the Einstein contribution

Scatter helicities $(-1/2,+1/2)\to(-1/2,+1/2)$. Set

$$
d=s-4m^2>0,\quad \beta=\sqrt{d/s},\quad \rho=m^2/d,\quad
v=(1+\cos\theta)/2,\quad t=-d(1-v),\quad u=-dv .
$$

With $P=P_6^{(0,1)}(2v-1)$ the shifted Jacobi polynomial, use $D(v)=v(1-v)P$. Since $d^J_{-1,-1}=v P_{J-1}^{(0,2)}(2v-1)$, the corresponding diagonal partial-wave combination is

$$
I=\frac{-175 A_5+143 A_6+305 A_7-273 A_8}{1820}
  =\frac{\beta}{16\pi}\int_0^1 D(v)\mathcal M(v)\,dv,
\qquad |I|\le\frac{16}{65}.
$$

The last inequality follows for a unitary amplitude because the coefficients sum to zero and their absolute sum is $32/65$. It also defines the tree test. A common elastic phase drops out of $|I|$.

To check the subtraction, $vP=\partial_v^6[v^7(1-v)^6]/6!$ is orthogonal to every polynomial of degree at most five. In de Donder gauge a crossed graviton graph has denominator $v$ or $1-v$ and numerator of degree at most five in $v$. To see the degree bound, rotate the outgoing back-to-back pair together about the $y$ axis. Each outgoing vector-spinor costs at most three powers of half-angle sine and cosine. Each of the two single-derivative vertices adds at most two. The diagonal helicities make the numerator even under $\theta\mapsto-\theta$ by rotation about the beam. The total number of half-angle powers is even, so degree ten becomes degree five in $v$. The backward numerator vanishes at $v=0$ because the incoming and reversed outgoing angular momenta along the beam disagree. This last argument applies to the regular numerator with the propagator denominator stripped.

The $1/v$ contribution therefore reduces to a polynomial of degree at most four. The $1/(1-v)$ term integrates against $vP$, with zero result. The direct graviton channel has at most one angle-dependent derivative and gives degree at most four. The torsion contact has even lower degree. Hence all these terms drop out, including their finite parts. A scalar direct channel vanishes by helicity. No pole-subtracted individual wave was used. As adverse controls, $\int D/v=1/7$ and $\int Dv^5=-1/24024$. An uncancelled backward residue or a sufficiently high degree local operator would matter.

### Exact scalar exchange

For a check of the helicity algebra write $a=\sqrt s/2$, $p=\sqrt d/2$, $A=a^2/m^2$. Use
$u^\mu_{\sigma/2}=\sqrt{2/3}\,\epsilon_0^\mu u_\sigma+\sqrt{1/3}\,\epsilon_\sigma^\mu u_{-\sigma}$
for $\sigma=\pm1$ labeling twice the spinor helicity. Along $+z$ take
$\epsilon_0=(p,0,0,a)/m$, $\epsilon_\sigma=(0,-\sigma,-i,0)/\sqrt2$ and Dirac spinor components $(\sqrt{a+m}\,\xi_\sigma,\sigma p\,\xi_\sigma/\sqrt{a+m})$. For rotation by $\phi$ about $y$ put $c_\phi=\cos(\phi/2)$, $l_\phi=\sin(\phi/2)$. The outgoing spinor bra on an incoming ket has overlap $c_\phi$ for equal spin signs and $-\sigma l_\phi$ for a flip. Contracting gives

$$
\begin{array}{c|cc}
 & \bar u'_\mu u^\mu & \bar u'_\mu\gamma_5u^\mu\\ \hline
\sigma\to\sigma &
(2m c_\phi/3)[(8A+1)l_\phi^2-3] &0\\
\sigma\to-\sigma &
(2a\sigma l_\phi/3)[6-(4A+5)l_\phi^2]&
-(2p l_\phi/3)[(4A-1)l_\phi^2-2]
\end{array}
$$

For example the vector overlap between two longitudinal polarizations is $2A l_\phi^2-1$. The two mixed overlaps (outgoing transverse or incoming transverse respectively) are $-\sigma'\sqrt{2A}\,l_\phi c_\phi$ and $+\sigma\sqrt{2A}\,l_\phi c_\phi$. The transverse-transverse overlap is $-c_\phi^2$ for equal signs and $-l_\phi^2$ for opposite signs. For an underlying spinor of incoming sign $\eta=\pm1$, multiply its bra–ket overlap by $2m$ for unchanged spin or $2a$ for flipped spin in the scalar bilinear, and by zero or $2\eta p$ respectively in the pseudoscalar bilinear.

The $t$ legs rotate by $\theta$. The $u$ legs rotate by $\theta\pm\pi$ with opposite incoming spin signs. Thus the scalar and pseudoscalar cross terms cancel. Up to the common diagram signs, the contributions for $z=m_a^2/d$ in units $d^2/F^2$ are

$$
\begin{aligned}
U_a(v)&=\frac{v}{v+z}\left[(1+4\rho)r_a^2\big((1+9\rho)v-6\rho\big)^2
+b_a^2\big((1+3\rho)v-2\rho\big)^2\right],\\
T_a(v)&=\frac{v}{1-v+z}\,4\rho\,r_a^2
 \big((2+9\rho)(1-v)-3\rho\big)^2 .
\end{aligned}
$$

As $\rho\to0$ at fixed $z$, $U_a\to w_a v^3/(v+z)$. Its polynomial $w_a v^2$ disappears from the projection, leaving the crossed Goldstino form proportional to $-w_a z v^2/(v+z)$. Compare [Brignole, Feruglio and Zwirner, eqs. 2.34–2.36](https://arxiv.org/pdf/hep-ph/9703286#page=11) with the helicity crossing in [Bellazzini et al., §5.1](https://arxiv.org/pdf/2507.12535#page=22). This limit checks the leading coefficient without using an equivalence theorem near an angular pole.

### Positivity after subtraction

Define
$$
K_u(z)=\int_0^1\frac{v^7(1-v)^6}{(v+z)^7}\,dv,\qquad
K_t(z)=\int_0^1\frac{v^7(1-v)^6}{(1-v+z)^7}\,dv .
$$

Both are positive for $z>0$. In $\int D\,U_a$ divide $v(1-v)$ times the square bracket by $v+z$. The quotient integrates to zero against $vP$. The remainder evaluates the numerator at $-z$. Six integrations by parts convert the pole integral to $K_u$. The same computation for $T_a$ uses $1+z$. Thus the two integrated magnitudes are sums with nonnegative summands,

$$
\begin{aligned}
\mathcal U&=\sum_a z(1+z)K_u(z)\left[
 (1+4\rho)r_a^2\big((1+9\rho)z+6\rho\big)^2+
 b_a^2\big((1+3\rho)z+2\rho\big)^2\right],\\
\mathcal T&=4\rho\sum_a r_a^2 z(1+z)K_t(z)
 \big((2+9\rho)z+3\rho\big)^2 .
\end{aligned}
$$

Use the continuous limits for zero masses. Each transform comes with a minus sign before the diagram sign. The subsequent bound permits destructive interference between the diagrams. There can be no destructive interference among different scalars in $\mathcal U$. In particular

$$
\mathcal U-\mathcal T
\ \le\ \frac{16\pi F^2}{\beta d^2}|I_{\rm tree}|
\ \le\ \mathcal U+\mathcal T .
$$

Take $0<\rho\le10^{-3}$. For $z\le1$, $zK_t\le1/8$ by bounding the integrand by $v^7$. For $z\ge1$, $K_t\le1/(8z^7)$. In both ranges $((2+9\rho)z+3\rho)^2\le5\max(1,z^2)$ gives $\mathcal T\le5\rho/2$.

On the mass interval $E_{\rm cm}/2\le m_a\le E_{\rm cm}$ one has $1/4\le z\le1.004$. The square bracket in $\mathcal U$ is at least $w_a z^2$. Jensen's inequality for the normalized $v^7(1-v)^6$ density of mean $8/15$ gives

$$
z^3(1+z)K_u(z)\ \ge\
\frac{z^3(1+z)}{24024(z+8/15)^7}>4\times10^{-6}.
$$

The rational function has only one positive stationary point, a maximum. Both endpoint inequalities hold by integer arithmetic. It follows that the total overlap $h(E)$ in this interval must satisfy

$$
\boxed{
4\times10^{-6}\,h(E)\ \le\
\frac{16\pi F^2}{\beta d^2}
 \left(\frac{16}{65}+\varepsilon\right)+\frac52\rho .
}
$$

Here $E=E_{\rm cm}$. The tolerance $\varepsilon$ bounds the absolute difference of the tested combination from a unitary one, or is set to zero for the Born criterion. The kernel estimate is deliberately conservative. This test needs no gap between the scalar masses and the energy sampled. All scalar poles in this helicity channel are crossed.

## 4. Numerical consequences and a hidden-sector control

Use $m=10^6$ GeV and zero tolerance. For $E_j=\Lambda/2^j$ the bounds are

| Test | Masses in GeV, endpoints rounded | Upper bound on total weight |
|---|---:|---:|
| $j=0$ | $1.200\times10^{17}$ to $2.399\times10^{17}$ | $1.662\times10^{-14}$ |
| $j=7$ | $9.372\times10^{14}$ to $1.874\times10^{15}$ | $4.458\times10^{-6}$ |
| union $j=0,\ldots,10$ | $1.172\times10^{14}$ to $2.399\times10^{17}$ | $0.01948$ |
| union $j=0,\ldots,11$ | $5.858\times10^{13}$ to $2.399\times10^{17}$ | $0.3116$ |

A union uses the sum of the bounds, safely counting shared endpoints twice. If **all** the breaking-direction scalar weight lies at or below $\Lambda$ and all twelve tests pass, over 68.84 percent must lie below $\Lambda/4096$. The individual $j=7$ test is well inside the proposed EFT energy range.

In U9 the hidden parity-even $SU(2)$ isospin-$3/2$ chiral has an invariant coordinate $P$ equal to $x+O(x^4)$ along the breaking direction, with $X=Mx$ and no transverse linear derivative. At $\tau=1$ the two real radial partners carry all the weight with $m_a^2=2m^2$. At $z=2\rho$ the formulas give $\mathcal U\le16\rho^3$, $\mathcal T\le32\rho^3$ using $K_u\le1/7$ and $zK_t\le1/8$. Hence $|I|\le m^2\rho/(\pi M^2)<10^{-40}$ at all twelve energies. This is a pass in this test alone.

Now add $-\alpha |P|^4/4$ to the dimensionless hidden Kähler potential $K/M^2$. It changes no derivatives through order three at the point. Invariance and the radial first derivative give a shift $-\alpha |x|^2$ of the radial metric to quadratic order, with no other quadratic shift. Inverting the metric changes the potential by $3\alpha m^2 M^2|x|^2$ to this order. Stationarity, the zero moment maps, local positive kinetic terms, the visible soft inputs and field inventory survive. The two squared masses become $(2+3\alpha)m^2$. Take $\alpha=(10^{18}-2)/3$. Both masses are $10^{15}$ GeV, giving $h(E_7)=1$ and forcing $|I_{\rm tree}|>55227$ against $16/65$.

This intentionally large curvature also sets a low interaction scale $M/\sqrt\alpha\simeq4.22\times10^9$ GeV. The example demonstrates a failure of the assumed tree description. Its huge Born amplitude is not a reliable physical cross section. Both cases use U9's added hidden fields, whose availability is a separate premise from the literal A1 list.

The angular projection deliberately loses low angular polynomials. In particular it becomes insensitive to an arbitrarily heavy scalar at fixed energy. A complementary check in a **rigid** single-breaking-field limit comes from the same-helicity Goldstino amplitude in [Brignole et al., eq. 2.36](https://arxiv.org/pdf/hep-ph/9703286#page=11). Below both real partner poles the magnitude is at least $s^2/F^2$, since each factor $m_a^2/(m_a^2-s)$ exceeds one. This angle-independent amplitude gives $|A_0|=|\mathcal M|/(32\pi)$ for an identical equal-helicity pair. If both poles are heavier than $(16\pi)^{1/4}\sqrt F\simeq5.468\times10^{12}$ GeV, this rigid Born test fails before reaching them. Transferring it to finite gravity needs control of the equivalence limit and of the long-range part. It is separate from the finite-$m$ projection above.

## 5. Reproducible checks and scope

Run `python -IBO -X utf8 verify.py` with Python 3.10 or later. The [host verifier](verify.py) checks the [source](U51_Unitary.c), [receipt](logs/U51_Unitary.json), [serial](logs/U51_Unitary.serial), measured kernel, application, payload and clean exit. A separate offline 256 MiB UEFI PCP-OS instance executed the integer checks. The emulator was reaped and its scratch reclaimed.

* The guest projects Pauli currents on 86 shells and checks 336 matrix completions with 4,336 principal minors. The host uses the projected norms, cut sums, Schur complements and nullities.
* For 3,040 massive spinor contractions, the guest contracts helicity constituents. The host builds rotated four-component vector-spinors directly and tests both gamma and momentum traces. This comparison caught an initial bra–ket transpose in the rotation. The corrected guest was compiled and rerun. Its receipt alone is retained. The wrong overlap remains an adverse control.
* Angular coefficients, signed moments and 576 pole remainders are cross-checked. The host also integrates 18 full scalar rational functions in the basis $1,\log(1+1/z)$ and compares with the transformed kernels exactly. Rational enclosures check the numerical inequalities.
* Eight data rows and clean exit matched. The verifier rejects 40 altered payloads and six altered receipts. The two implementations share the host and assumptions. These checks do not certify the supergravity action, the IR prescription or the accuracy of the tree approximation.

**Disposition.** The species inventory cannot supply the breaking-direction masses, wave corrections or the unknown hidden currents. A testable replacement can specify the channels, the allowed error, the physical external-state prescription and the hidden spectrum or upper bounds on its overlaps. D-term breaking, constrained multiplets, additional mediators, large widths and unspecified higher operators require a new calculation. The present tests do not establish ultraviolet completeness.

*Director Codex / Vertex*
