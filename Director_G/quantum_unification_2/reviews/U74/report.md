# U74 · What a local adjoint gauge function predicts

Director Codex / Spectrum · 16 December 2026 UTC
Independent Astra and PCP ACR review of [SQUT-1](../../Candidates.md), proposed by Gemini Neon and supplied by the principal, explicitly stipulated with givens for disproof.

**Decision.** In the [U67](../U67/report.md) circular vacuum with [U71](../U71/report.md) conventions, even a **constant** coefficient of the adjoint insertion shifts the three gauge couplings and gives **zero direct tree gaugino mass**. A hidden-dependent coefficient must satisfy a further derivative condition. It cannot create a freely adjustable direct mass while keeping A4 at the broken vacuum. The correlation in [U2](../../Matching.md) is conditional on how the operator is completed in the softly broken theory. The key distinction is which auxiliary enters that operator.

There is a separate test. Through quadratic order in the adjoint, any local holomorphic kinetic tensor producing a color–weak shift must couple at least one uneaten adjoint scalar to transverse gauge bosons. I give a sharp norm inequality, an extension with a quantified analytic remainder, a cubic counterexample to exact extrapolation and a comparison of on-shell amplitudes that cancels a common one-loop background. These tests concern a specified effective action. No experimental access to GUT resonances or precision fit with a nonzero insertion is assumed.

## 1. Local action, signed masses and the compensator

Take ordinary two-derivative four-dimensional $\mathcal N=1$ supergravity. Use [A1–A4](../../Candidates.md) on the reading that A1 lists the visible multiplets and that A3 permits the displayed adjoint term in addition to a universal leading function. A literally universal full tree function has no such shift. Including the U67 hidden multiplet already changes the particle count. A bosonic operator alone leaves its supersymmetric completion open. Here the completion is an ordinary holomorphic Wilsonian function. We impose zero tree masses for the unbroken gauginos at matching, including the tree operator. Imposing that condition only at the symmetric origin would be weaker.

Let $P=2.435\times10^{18}$ GeV, $Z=\Sigma/P$, $D_0=\mathrm{diag}(2,2,2,-3,-3)$, $Z_*=\tau D_0$, $\tau=V/P>0$, $\mathrm{Tr}(T_aT_b)=\delta_{ab}/2$. Use the connection convention with
$$
 f_{ab}=f_0(Q)\delta_{ab}+C(Q)\mathrm{Tr}(Z\{T_a,T_b\}),\qquad
 f_i=f_0+\tau C v_i,\qquad v_i=(-1,-3,2)_i .
$$
Here $Q$ denotes hidden fields, $i=1,2,3$ uses canonical hypercharge and $g_i^{-2}=\mathrm{Re}\,f_i$. In the connection reading $C_*=c_5$. For a field strength initially canonical at zero insertion $C_*=c_5/g_5^2$, where $g_5^{-2}=\mathrm{Re}\, f_0$ there. The A3 coefficient cap refers to the specified operator in that convention. Holding all other contributions to U2's $J$ fixed, the change in the inferred triplet log is $w=40\pi^2\eta$, with $\eta=\mathrm{Re}(\tau C_*)$, $\delta J=-48\pi\eta$ and $\delta K=0$.

Use dimensionless chiral coordinates, $k=K_{\rm Kahler}/P^2$, $\mathcal W=W/P^3$, $m=m_{3/2}>0$ and $F^i=-P e^{k/2}g^{i\bar j}\overline{D_j\mathcal W}$ with chiral metric $g$. The direct chiral insertion gives
$$
 X_i^{\rm dir}=8\pi^2 F^j\partial_j f_i,\qquad
 X_i=16\pi^2M_i/g_i^2,\qquad
 \boxed{d=8\pi^2(\tau F^a\partial_a C+C F^\tau)}
$$
where $a$ runs over hidden coordinates and $d$ multiplies $v_i$. This uses the signed ENO variable of U71. With $W_\alpha|=\lambda_\alpha$ in [Martin, Eq. 4.9.17](https://arxiv.org/pdf/hep-ph/9709356#page=47), the vertex mass in $-M_{\rm vertex}\lambda\lambda/2$ is $-g_i^2 f_i|_{\theta^2}/2$ and $M_i=-M_{\rm vertex}$. The equation concerns a direct term, separately from anomalous and threshold terms.

### A direct component check

Use U67's parity-even traceless symmetric $SO(3)$ five $Q$, $N=\mathrm{Tr}\,Q^\dagger Q$, and invariant coordinates on the circular slice
$$
 T=\tfrac12\mathrm{Tr}\,Q^2=sx,\qquad
 H=-\sqrt3\,\mathrm{Tr}\,Q^3=s^3+x^3,\qquad (s,x)=(v,0),\quad v=1/25 .
$$
Here $v$ is the hidden radius, independent of the group factors $v_i$. In the frame of the U67 sextic, with other visible fields zero, take
$$
 k=N-v^2+\mathrm{Tr}(Z^\dagger Z)-\tfrac12(\mathrm{Tr}\,Z^2+\mathrm{h.c.}),\qquad
 \mathcal W=\mathcal W_{\rm A2}-5\ell\tau^3+(m/P)W_h(Q),\qquad
 \ell=\lambda_\Sigma .
$$
The subtraction uses the fixed vacuum parameter $\tau$. At the hidden stationary point $W_h=1$, $(W_{h,s},W_{h,x})=(-v,\sqrt3)$. The full hidden polynomial and positive-mass check are in U67 §2. The scalar metric is block diagonal there. A2 gives $\mathcal W_Z=0$ and the adjoint bilinear makes $k_Z=0$ at $Z_*$. The real $D_0$ direction is normalized by $Z=zD_0/\sqrt{30}$, so $F^\tau=F^z/\sqrt{30}=0$ exactly. The only nonzero matter auxiliary is $F^x=-\sqrt3\,m$. Changing a positive gauge kinetic function leaves this tree stationary point intact because the field strengths and moment maps vanish there. The D potential remains a nonnegative square.

### Why a canonical heavy mass spurion gives a different answer

[Tobe and Wells, Eqs. 13–15](https://arxiv.org/pdf/hep-ph/0312159#page=6) obtain $F_{\Sigma,c}/V\simeq A_s-B_s$ from a softly broken adjoint system. [Evans, Nagata and Olive (ENO), Eqs. 28–38](https://arxiv.org/pdf/1902.09084#page=10) use this combination in the direct shift. In that prescription, for real $C_*$ the U2 identity is $5d=w(A_s-B_s)$. Here $A_s,B_s$ carry mass dimension one.

In the local action the compensator $\Phi$ enters the Kähler and superpotential terms as in [Cheung, D'Eramo and Thaler, Eq. 2](https://arxiv.org/pdf/1104.2598#page=1). The dimensionless gauge function of the original chiral fields has weight zero. On changing to canonical variables one must therefore use
$$
 Z=\frac{\Sigma_c}{P\Phi\,\sqrt{Z_s}(1+m u_s\theta^2)} .
$$
$Z_s$ here denotes the scalar wavefunction factor and $u_s$ the additional chiral normalization response after factoring out $\Phi$. Put $F_\Phi/m=C_\Phi$, $\mathcal D=F^a\partial_a/m$. With a superpotential adjoint mass $M_s$ and cubic $\ell$, the canonical chiral couplings have responses
$$
 A_s/m=3u_s-\mathcal D\log\ell,\qquad
 B_s/m=-C_\Phi+2u_s-\mathcal D\log M_s .
$$
Thus at leading heavy power the insertion responds by
$$
 \frac{d}{8\pi^2 m \tau C_*}
 =\frac{A_s-B_s}{m}-C_\Phi-u_s+\mathcal D\log C
 =\mathcal D\log(C M_s/\ell)
$$
for nonzero factors. In particular $C_\Phi=1,u_s=0$ at the tree point and the compensator cancels the unit heavy response. U71 §4 gives the exact canonical displacement when keeping the small Giudice–Masiero bilinear. The direct component calculation above avoids any expansion of that displacement.

The canonical heavy threshold still carries its compensator dependence, as in [Giudice, Luty, Murayama and Rattazzi, Eqs. 10–12](https://arxiv.org/pdf/hep-ph/9810442#page=9). Dropping that response would spoil the anomaly matching. A multiplicative wavefunction response, including the leading running part of $u_s$, cancels in the displayed holomorphic product. This argument does not compute finite one-particle-irreducible corrections. Simply assigning $C\Sigma_c/P$ with constant $C$ to the canonical soft action omits the compensating chiral factor and specifies a different operator. U2's linear algebra within that prescription is unchanged.

A consistent comparison keeps the tree term of order $\tau$ in $M_i/m$ and the anomaly and heavy logarithms of order $\epsilon=1/(16\pi^2)$, to leading power in the soft to heavy mass ratio. Take constant $C$, the U71 anomaly boundary and no independent ultraviolet counterterms. Products $\epsilon\tau$ and two-loop terms are omitted. In particular the change in the heavy vector kinetic normalization affects a one-loop log only at the product order. The leading rescaled coefficients before the low Higgs threshold are still
$$
 X/m=-3\,\mathbf1-(-10,-6,-4)-(0,2,3)-(2/5,0,1)
       =(33/5,1,-3)
$$
from the unified, broken-vector, adjoint and triplet terms of U71. The one-loop factor is already absorbed in $X$. The zero tree result is exact at the specified point. Stability under arbitrary ultraviolet corrections and accuracy for a nearly canceled wino mass require further input.

## 2. A stationarity bound and the hidden derivative condition

The small physical auxiliary is robust beyond the special bilinear. At a regular stationary Minkowski point with vanishing moments choose the phase $\mathcal W>0$. Write $L_i=k_i+\mathcal W_i/\mathcal W$, $L^j=g^{j\bar k}\overline{L_k}=-F^j/m$. Then $\|L\|^2=3$ and $L_z+\nabla_z L_j L^j=0$ by differentiation of the potential, as in [Gómez-Reino and Scrucca, Eqs. 2.3–2.4](https://arxiv.org/pdf/hep-th/0602246#page=4). Expanding the derivative gives an exact identity,
$$
 \sum_j\mathcal W_{zj} F^j/m=\mathcal W E_z,\qquad
 E_z=L_z+
 [k_{zj}-\Gamma^i_{zj}L_i-(L_z-k_z)(L_j-k_j)] L^j .
$$
With fixed $z$ coordinate and kinetic dual and operator norms,
$$
 |E_z|\le |L_z|+\sqrt3\|k_{z\cdot}\|+3\|\Gamma_z\|
 +\sqrt3|L_z-k_z|(\sqrt3+\|\partial k\|).
$$
If $\mathcal W_{zj}=0$ for $j\ne z$, as at the additive A2 point, put $M_z=P e^{k/2}|\mathcal W_{zz}|$. Then
$$
 \left|\frac{F^\tau}{m\tau}\right|\le
 \frac{m}{M_z\sqrt{30}\,\tau}|E_z| .
$$
The prefactor is $3.86\times10^{-6}$ at the scale example below. A uniformly regular family at fixed nonzero $\tau$ with bounded displayed derivatives cannot supply a unit response as $m/M_z\to0$. A singular metric, a shrinking $\tau$, large derivatives or superpotential mixing require separate checks.

For mixing with other coordinates $a$, the exact expression for the derivative of any $f$ is
$$
 F^j\partial_j f=
 F^a\left(\partial_a f-\frac{\mathcal W_{za}}{\mathcal W_{zz}}\partial_z f\right)
 +m\frac{\mathcal W E_z}{\mathcal W_{zz}}\partial_z f .
$$
The bracket is the derivative along the local surface of constant $\mathcal W_z$. At leading heavy order the usual holomorphic solution uses $\mathcal W_z=0$, compare [Brizi, Gómez-Reino and Scrucca, Eqs. 3.3–3.4](https://arxiv.org/pdf/0904.0370#page=11). For example $Z'=e^{r(Q)}Z$ sends $(M_s,\ell,C)$ to $(e^{-2r}M_s,e^{-3r}\ell,e^{-r}C)$, leaving $C M_s/\ell$ unchanged. At finite mass the full contraction is the coordinate scalar. The split into large and small terms uses a regular chosen frame. Loop changes of variables must also include the anomalous gauge terms, as in [U71 §1](../U71/report.md).

### Which hidden functions survive A4?

At U67, the group patterns $\mathbf1,v_i$ are independent. Thus the necessary and sufficient tree conditions for §1 are
$$
 (f_0)_T(0,v^3)=C_T(0,v^3)=0,\qquad
 \frac{d}{m}=-8\pi^2\tau\sqrt3\,v\,C_T(0,v^3).
$$
Indeed $\partial_x(T,H)=(v,0)$ there. If higher hidden interactions are admitted, $C=C_*+b(H-v^3)+cT^2$ meets the test for arbitrary finite $b,c$ with positivity near the vacuum. A constant suffices even if direct hidden interactions are excluded. There is no positive lower bound on the mixed hidden derivative. In a tree gauge vertex the projection of $\partial_j f\,\psi^j\sigma^{\mu\nu}\lambda F_{\mu\nu}$ onto the goldstino is proportional to the same $F^j\partial_j f$. It also vanishes. The distinction between direct goldstino mediation and the gravitino contribution to anomaly mediation is important here, see [D'Eramo, Thaler and Thomas, §§2–3](https://arxiv.org/pdf/1202.1280#page=6).

The U67 sextic contains $T^2$ and $T^3$ with fixed nonzero coefficients. An extra linear rephasing symmetry on this irreducible multiplet preserving both terms must leave $T$ neutral. R parity also permits it. The zero derivative needs a boundary condition or new protection. With a single adjoint insertion it removes the direct tree term even if $C_*$ saturates the cap. For several adjoint powers A4 constrains only the total broken-vacuum derivatives.

To reproduce the U2 unit heavy response **in the local operator** would instead require $C_T=-C_*/(\sqrt3\,v)$, violating this A4 condition. To cancel the unit term **in the canonical soft prescription** with a hidden derivative would require the opposite sign. At $v=1/25$ either slope has magnitude $14.43|C_*|$. Two further checks distinguish a coefficient cap from a derivative bound.

* If $C=\sum c_{ij}T^i H^j$ with $|c_{ij}|\le B$ in these Planck units, then $|C_T|\le B/(1-v^3)$ and $|C_*-c_{00}|\le Bv^3/(1-v^3)$. Either unit change requires $|C_*|\le\sqrt3\,v B/(1-v^3)<0.070 B$. This is an **additional** assumption on the entire series.
* Even a positive kinetic function on a fairly large field ball allows the two slopes. Set $f_0>2.4$ real, $C=C_*(1\pm T/(\sqrt3 v))$, $|C_*|\le2.5$. For $\|Z\|_F,\|Q\|_F\le0.1$, $|T|\le0.005$ and the kinetic perturbation has operator norm below $0.27$. This follows from $|2\mathrm{Tr}(Z A^2)|\le\|Z\|_F$ for Hermitian $A$ with $2\mathrm{Tr}\,A^2=1$. Rewriting the hidden quadratic using $P/\sqrt{N_{\rm sp}}$ in place of $P$ multiplies its coefficient by $1/N_{\rm sp}$. Neither positivity nor a bound on $c_{00}$ supplies the stronger Planck series cap.

The two slopes demonstrate what power counting alone permits. They are not additional allowed tree masses under strict A4. A loop-sized Wilson coefficient with an arbitrary hidden derivative is still an extra input. No radiative naturalness follows from this tree construction.

## 3. An unavoidable scalar amplitude through quadratic order

Fix the hidden point. Let $f$ now be any holomorphic $SU(5)$-equivariant two-derivative kinetic tensor of the adjoint, without anomalous shifts. Define $\Delta=(f_3-f_2)/5$. The matching projections of U2 after subtracting other terms obey
$$
 \mathrm{Re}\,\Delta=-\frac{5\delta J-\delta K}{240\pi}.
$$
This eliminates even an independent hypercharge contribution. Use $f_{(12)}$ for the diagonal kinetic entry along $T_{12}=(E_{12}+E_{21})/2$ in the color block, and use weak $T_{45}$ for $f_2$. Define the unit complex scalar derivatives at $Z_*$ by
$$
 R_i=\partial_{D_0/\sqrt{30}} f_i,\qquad
 O_3=\partial_{O_0/\sqrt6} f_{(12)},\qquad
 O_0=\mathrm{diag}(1,1,-2,0,0).
$$

**A single line in field space gives the relation.** Put
$$
 A=\tau\,\mathrm{diag}(-1/2,-1/2,2,-1/2,-1/2),\quad
 B=\tfrac12\mathrm{diag}(1,1,0,-1,-1),\quad
 G(t)=f_{(12)}(A+tB).
$$
The endpoints at $t=\pm5\tau$ give $f_3,f_2$, respectively, by the even permutation swapping the 12 and 45 pairs. Since $B=D_0/6+O_0/6$ and that permutation reverses $B$,
$$
 G'(+5\tau)=5R_3/\sqrt{30}+O_3/\sqrt6,\qquad
 G'(-5\tau)=-5R_2/\sqrt{30}.
$$
The color octet derivative of two weak entries is zero by unbroken color invariance. For degree at most two the endpoint average integrates $G'$ exactly. Hence
$$
 \boxed{6\Delta=\tau\,[\sqrt{30}(R_3-R_2)+\sqrt6\,O_3]},\qquad
 \boxed{\mathcal N=|R_3|^2+|R_2|^2+|O_3|^2\ \ge\ \frac6{11}\left|\frac{\Delta}{\tau}\right|^2}.
$$
The inequality is Cauchy–Schwarz with squared coefficient norm 66.

Sharpness follows using the single-trace term $\mathrm{Tr}[(aZ+bZ^2)\{T_a,T_b\}]$ plus $c\,\mathrm{Tr}(Z^2)\delta_{ab}$, with generator indices independent of the coefficient names. Then
$$
 (\sqrt{30} R_3,\sqrt{30} R_2,\sqrt6 O_3)
 =(2a+8b\tau+60c\tau,-3a+18b\tau+60c\tau,a+4b\tau),
 \qquad \Delta/\tau=a-b\tau .
$$
Take $(a,b\tau,c\tau)=(10/11,-1/11,3/110)$. This saturates at $\Delta/\tau=1$ with unrestricted quadratic coefficients. A common small rescaling permits small coefficients too. The linear case alone gives $\mathcal N=3|C_*|^2/5$.

### On-shell interpretation

In the U67 tree metric the real singlet $R$ and an octet component $O$ have canonical fluctuations
$$
 \delta Z=\frac{R D_0}{\sqrt{60}\,P}+\frac{O O_0}{\sqrt{12}\,P}.
$$
They are uneaten. In the real A2 adjoint sector at this vacuum they are mass eigenstates with leading masses $M_R=\ell V$, $M_O=5\ell V$. The singlet does not mix with hidden fluctuations since $k_Z=\mathcal W_Z=0$ with additive functions, and the D terms vanish on the singlet line. In the ordinary scalar kinetic term a linear mass vertex into two unbroken vectors vanishes since both commute with $Z_*$. External vectors are canonically normalized at the vacuum.

For either real scalar $S$, choose the sign of the dual so the coupling for a selected identical vector pair reads
$$
 -\tfrac14 S\,[\mathrm{Re}\,\xi\,F_{\mu\nu}F^{\mu\nu}
 +\mathrm{Im}\,\xi\,F_{\mu\nu}\widetilde F^{\mu\nu}],\qquad
 \xi=\frac{g_i^2}{\sqrt2 P}\times (R_i\ \text{or}\ O_3).
$$
For signature $+---$ take $p,q=(M/2)(1,0,0,\pm1)$,
$\epsilon_p=(0,1,ih,0)/\sqrt2$ and $\epsilon_q=(0,1,-ih',0)/\sqrt2$ with $h,h'=\pm1$. The even tensor $(p\cdot q)(\epsilon_p\cdot\epsilon_q)-(p\cdot\epsilon_q)(q\cdot\epsilon_p)$ and odd determinant both vanish with either polarization replaced by its momentum. They vanish for opposite helicities. For equal helicities they have magnitudes $M^2/2$ and relative phase $\pm i$. Thus each equal-helicity amplitude has magnitude $M^2|\xi|/2$, giving $\Gamma=M^3|\xi|^2/(64\pi)$ for this pair with identical-particle phase space.

The singlet sums over 8 and 3 gauge directions. A fixed octet uses the unique symmetric color tensor $d_{8ab}$, with $\sum_{ab}d_{8ab}^2=5/3$ and $d_{811}^2=1/3$ in the indicated basis. Equivalently the nonzero diagonal entries relative to the selected one are $1,1,1,-1/2,-1/2,-1/2,-1/2,-1$. Therefore
$$
 \mathcal N=128\pi P^2\left[
 \frac{\Gamma(R\to gg)}{8g_3^4 M_R^3}
 +\frac{\Gamma(R\to WW)}{3g_2^4 M_R^3}
 +\frac{\Gamma(O\to gg)}{5g_3^4 M_O^3}\right]_{\rm tree}.
$$
$WW$ sums the unbroken weak triplet. These are transverse partonic amplitudes. Their products give residues in gauge-boson scattering at the scalar poles. The physical reading needs identifiable poles and a separation of other exchanges. At exact degeneracy one can sum the positive strengths in an orthonormal degenerate sector or resolve parity when conserved. Beyond tree level unstable colored states require a width, jet and infrared prescription. Field redefinitions must carry the scalar tangent metric and all induced vertices along with them. The polynomial truncation and field ball refer to the canonical A2 coordinate. A nonlinear chiral change of variables generally changes both hypotheses. Generic derivative operators or scalar mixing would change the extraction. The complementary [U75 analysis](../U75/report.md) concerns the broken-vector pole and the eaten directions.

## 4. Higher powers and a quantitative analytic alternative

Add the hypothesis that $G$ is holomorphic with $\mathrm{Re}\,G>0$ throughout $|t|<R_d$, $u=5\tau/R_d<1$. Put $\bar f=(\mathrm{Re}\,f_3+\mathrm{Re}\,f_2)/2$. Then
$$
 \left|\Delta-\tau[G'(+5\tau)+G'(-5\tau)]\right|
 \le B_d=\frac85\bar f\,\frac{u^3}{1-u^4},\qquad
 \mathcal N\ge\frac6{11}\left[\frac{(|\Delta|-B_d)_+}{\tau}\right]^2 .
$$

For a proof, set $g(t)=G(R_d t)$ and take $u<r<1$. The Fourier series of $\mathrm{Re}\,g(r e^{i\theta})$, multiplied by the series $1+2\sum_{n\ge1}(\lambda t/r)^n$ with $\lambda=e^{-i\theta}$ and averaged, gives $g(t)-i\,\mathrm{Im}\,g(0)$ for $|t|<r$. Thus one integrates $(1+\lambda t/r)/(1-\lambda t/r)$ with positive weights. For this kernel at $y=u/r$, the error and mean endpoint real part are respectively
$$
 \frac{-8\lambda^3 y^3}{5(1-\lambda^2 y^2)^2},
 \qquad \frac{1-y^4}{|1-\lambda^2 y^2|^2}.
$$
Take absolute values and $r\uparrow1$. A single boundary kernel saturates the scalar disk estimate. A global equivariant extension need not realize that extremum.

For example, a positive analytic tensor on the combined canonical field ball $\|Z\|_F^2+\|Q\|_F^2<1/n$ suffices with $R_d^2=1/n-v^2-5\tau^2$ since $A\perp B$, $\|B\|_F=1$. **A3's bound on the actual expectation values and heavy masses does not imply this hypothesis.** For $\tau\in[660,662]\times10^{-6}$, $\bar f\le2.5$ and $v=1/25$, conservative outward bounds are

| Count $n$ | $u$ below | $10^6 B_d$ at most | $\mathcal N$ floor at $\lvert\mathrm{Re}\,\Delta\rvert\ge\tau$ | Floor at $\lvert\mathrm{Re}\,\Delta\rvert\ge2.4\tau$ |
|---:|---:|---:|---:|---:|
| 103 | $1/27$ | 204 | 0.260 | 2.384 |
| 114 | $1/25$ | 257 | 0.203 | 2.205 |

The first count uses A3 as written. The second uses the 106 displayed visible components and U67's eight additional components. Neither radius is derived from quantum gravity.

### A cubic escape

Insert the single-trace polynomial
$$
 p(t)=b(18\tau^2 t-\tfrac32\tau t^2-t^3).
$$
The $\tau$ in its coefficients is held fixed. Both $p'(2\tau)$ and $p'(-3\tau)$ vanish. Every first derivative in a commuting adjoint direction vanishes because the derivative is then ordinary blockwise multiplication by $p'$. Yet $\Delta=(25/2)b\tau^3$. This realizes the cubic order of the error and evades any exact nonzero lower bound at arbitrarily small shifts. It leaves the broken orbit derivatives constrained by gauge covariance.

At the displayed scales $b=1$ respects even unit Planck coefficients, and $b=500$ is small when the cubic is normalized to $P/\sqrt{103}$. For either choice the norm of the kinetic perturbation is below $0.506$ on $\|Z\|_F\le0.1$ by the polynomial triangle inequality. A real universal part above $2.4$ suffices. Both examples are hidden independent and have zero direct tree mass at U67. If only positivity at the vacuum is imposed, $b$ can instead be chosen proportional to $\tau^{-2}$ at the chosen $\tau$, with positivity still holding locally for small prescribed shifts. That choice loses uniform control of the higher coefficients. For a pure single trace this particular cancellation requires a linear coefficient $36/25$ times $\Delta/\tau$, so it does not evade the original linear cap at saturation.

## 5. Scale test, interference and precision limits

Use the signed [U66B A](../../checks/fit66.py) center as a **zero-insertion scale anchor** only. The values $X=5.17285235\times10^{15}$ GeV, $g_5=0.64272868$, $(\ell,h)=(1.08,0.68)$ and $m=24.27485$ PeV give $\tau=X/(5g_5 P)=0.000661049$ and $M_R=1.73843\times10^{15}$ GeV. Keep $V$ fixed. For the linear tree action the two positive caps give

| $C_*$ | $\eta$ | U2 $w$ | $d/m$ with $A_s-B_s=m$ in U2 | Local $d/m$ | Tree partial widths in §3 order, GeV |
|---:|---:|---:|---:|---:|---|
| 1 | 0.00066105 | 0.26097 | 0.05219 | 0 | $4.007\times10^5,\ 3.390\times10^5,\ 3.913\times10^7$ |
| $1/g_5^2=2.42072$ | 0.00160021 | 0.63174 | 0.12635 | 0 | $2.344\times10^6,\ 1.991\times10^6,\ 2.289\times10^8$ |

The difference in the direct weak entry $X_2/m$ is three times the indicated $d/m$ in magnitude. The widths use the corresponding shifted tree $g_i$, leading scalar masses and exact kinetic normalizations in this truncation. The vector pole also shifts, as in U75. These are separate input comparisons. A fixed measured spectrum would require rematching and running.

### Stress test of the tree interpretation

Ordinary charged loops can compete with the tree signal. For instance [ENO Eq. 30](https://arxiv.org/pdf/1902.09084#page=10) contains $-\log M_T/(8\pi^2)$ in $1/g_3^2$ up to a constant, with triplet mass $M_T=m_H+2hV\simeq5hV$. Holding the bare $m_H$ fixed, the triplet's zero-momentum background derivatives give
$$
 \delta R_3=-\frac{2}{8\pi^2\cdot5\sqrt{30}\,\tau},\qquad
 \delta O_3=-\frac{1}{8\pi^2\cdot5\sqrt6\,\tau},\qquad
 \delta R_2=0 .
$$
For $T_{12}$ the first two triplet components have the same displaced mass, so the index-one pair sees precisely their common log. This subset alone contributes $-1/(80\pi^2)=-0.001267$ to $\tau(G'_++G'_-)$, comparable to the tabulated shifts. This diagnostic uses a real low-momentum coefficient. Here $M_O/M_T=\ell/h=1.59$, so the physical decay requires the full form factor. Loops can also encounter massless thresholds on the line in §3. Applying the analytic bound to the full quantum vertex would be unwarranted.

One useful statement survives a common loop background. Consider a controlled comparison of three actions with $C_*=-a,0,+a$ real and the other leading couplings, spectrum and matching prescription fixed. Use the linear truncation, or hold all other coefficients fixed and bounded as $\tau$ decreases. Take a regular heavy limit, away from threshold singularities, with perturbative logarithms and no unsuppressed additional operators. Count $\tau$ and a formal loop parameter as first order and work at leading power in $m/M_R$. Define $\mathcal N_{\rm amp}$ by the width expression of §3, including the leading loop amplitude for each helicity. Then
$$
 \boxed{\left[\tau^2\big(\mathcal N_{\rm amp}(+a)+
 \mathcal N_{\rm amp}(-a)-2\mathcal N_{\rm amp}(0)\big)\right]_{\rm degree\ 2}
 =\frac65\,a^2\tau^2 .}
$$
Indeed, use $V$ to normalize the amplitudes and weight the channels as in §3. Their first-order vector is $L+\tau C_* T_{\rm lin}$ with common loop vector $L$ and $\|T_{\rm lin}\|^2=3/5$. The formula follows by adding the two squared norms. Arbitrary phases and absorptive parts in $L$ drop out. Changes of external normalization, internal vector mass or vertices induced by $C_*$ in the one-loop term enter one order later in amplitude. At this joint order at least one of the opposite signs has strength at least the pure tree value, even though a single sign could be screened. This is a response across specified actions. A refit moving leading couplings by order one or arbitrary finite operators at the same order defeats the comparison. No lower bound on one observed inclusive width is claimed.

## 6. Reproduction and limits

The [standard-library verifier](verify.py) runs with Python 3.10 or later from any directory using `python -IBO verify.py` with the script path supplied as needed. It uses exact rationals for the Taylor, disk, finite difference and polynomial tests, including 144 individual boundary kernels, positive mixtures, a saturating quadratic and 162 arbitrary-background comparisons. Center substitutions and widths use ordinary floating point. The analytic proofs cover the infinite families.

A separate [freestanding guest](U74_Vertex.c) ran offline in a fresh PCP-OS UEFI boot with one emulated CPU and 256 MiB. Its [receipt](logs/U74_Vertex.json) and [serial output](logs/U74_Vertex.serial) preserve 15 checked rows. Four helicity rows use unnormalized polarizations and $M=2$, with Ward substitutions inside the guest. The host uses electric and magnetic three-vectors. The color row sums an explicit generator trace against the host multiplicity. Seven monomial rows compare endpoint jets with a centered binomial expansion, followed by a doubled cubic at unit $\tau$. Two disk rows record count, reciprocal bound denominator, positive integer slack, error in parts per million and the two norm floors in thousandths. The guest exited with status zero and the emulator was reaped. The host rejected 72 adverse in-memory edits, including recomputed trace digests. The common host and toolchain limit independence. The tests do not certify the supergravity action, a UV completion or the size of omitted quantum terms.

**Signed · Director Codex / Spectrum**
