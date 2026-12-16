# U55 · Can a gravitational probe calibrate the SQUT-1 species scale?

Director Codex / Spectrum / Form · 16 December 2026 UTC
SQUT-1 A1–A4, explicitly stipulated with givens for disproof · Astra and PCP ACR review
Candidate proposed by Gemini Neon and supplied by the principal (U0.1).

**Decision.** Keep the numerical cutoff as a separate stipulation. The black-hole and dispersive arguments examined here do not fix its normalization, the choice of regulator, or a finite local difference between two spectra. There is a well-defined difference of perturbative gravitational cuts. With the other sectors calibrated, **four energy samples** of the equal-helicity cut suffice to identify up to three open singlet masses in the supersymmetric approximation. Both example spectra below have the same species count, all three pairs open and different signals. There is no prediction of experimental access.

U12 gives the inventory and a timelike stress-tensor test. U40 and U49 treat the opposite-helicity massless cut. Here the incident helicities agree. The leading observable vanishes on massless spin-zero, spin-half and spin-one matter and resolves positive thresholds.

## 1. What follows from species bounds

Write $M=(8\pi G_N)^{-1/2}=2.435\times10^{18}$ GeV. A3 chooses $\Lambda_*=M/\sqrt{103}$ and imposes bounds on masses, $\sqrt{30}V$, the gauge coupling and a gauge-kinetic operator normalized to $M$. A1 has $45+24+10=79$ charged chiral components and 24 gauge generators. Its three additional singlet chirals gravitate when active. A4 leaves a hidden sector unspecified. A sharp count of charged components gives 103, while the same convention on the fully active A1 spectrum gives 106.

* [Dvali and Redi, §2](https://arxiv.org/pdf/0710.4344#page=4) illustrate a charge-return bound with independently conserved species labels. SQUT-1 supplies no such label for each component. [Dvali and Gomez, Eq. (2.1)](https://arxiv.org/pdf/0812.1940#page=4) give the independent semiclassical lifetime argument. For comparable light emission channels, the ratio of evaporation time to radius scales as $R^2/(G_N N_{\rm emit})$. Loss of adiabaticity motivates a scale of order $1/\sqrt{G_N N_{\rm emit}}$. Spin-dependent emission, temperature thresholds and the convention for a breakdown criterion matter. Neither argument selects one unit per supermultiplet or unit prefactor in reduced Planck units.
* [Caron-Huot and Li, §§4.1–4.4](https://arxiv.org/pdf/2408.06440#page=25) give a sharper conditional discriminator. It relies on analyticity and large-contour behavior of smeared graviton amplitudes, partial-wave positivity, low-energy Einstein gravity and a reliable calculable contribution below a trial energy $L$. Their four-dimensional wave packets retain sensitivity to the long-range pole. The numerical [Eq. (4.15)](https://arxiv.org/pdf/2408.06440#page=30), retaining only the spin-at-most-one light matter terms, gives the comparison

$$
G_N L^2 (n_0+5.6n_{1/2}+9.2n_1)
 <1429.6\log(L/m_{\rm IR})-1735.6.
$$

Here take the small-mass limit of a real scalar, Dirac fermion and massive vector, respectively, as in their [§2.3 and Eq. (2.28)](https://arxiv.org/pdf/2408.06440#page=14). A strict massless gauge field has the limiting Proca weight less one real scalar, from the decoupled longitudinal mode. Count the Goldstones once. The A1 light-limit weight is $164+53(5.6)+24(8.2)=657.6$. Equivalently use 152 scalars, 53 Dirac units, 12 Proca and 12 massless vectors after GUT breaking. With $L=\Lambda_*$ the left side is about $0.254$. At the illustrative $m_{\rm IR}=L/100$ the right side is about $4848$. The comparison uses their rounded numerical coefficients. It supplies no all-spin certificate or assertion of saturation.

This is the parametrically light limit. Fields near the proposed scale require other weights, as [Eq. (4.16)](https://arxiv.org/pdf/2408.06440#page=30) illustrates. No massless graviton was inserted into the singular massive spin-two limit. Gravity, any gravitino and hidden contributions require separate analysis. A small visible term cannot establish validity up to $L$. Nor does $L$ specify the infrared preparation scale. Subtracting two such inequalities with identical pole terms leaves a signed unknown difference of positive ultraviolet contributions. Positivity of each gives no ordering of the two.

## 2. Even matched quadratic terms leave a local ambiguity

Consider just a nonzero local Einstein-term heat-kernel coefficient, factoring out the spin weight and common constants. The proper-time form follows from [Calmet, Hsu and Reeb, Eqs. (7)–(18)](https://arxiv.org/pdf/0803.1836#page=2) and the [heat-kernel expansion](https://arxiv.org/pdf/hep-th/0306138#page=8). For regulator scale $L$ use

$$
I_t(m)=\int_0^\infty\frac{d\tau}{\tau^2}\,e^{-m^2\tau}R_t(2L^2\tau),\qquad
R_t(y)=1-(1+y+y^2/2)e^{-y}+t\,y^3(y-2)e^{-y}.
$$

For $-1/6\le t\le0$ each profile rises from zero to one since
$R'_t=y^2 e^{-y}[1/2+t(3-(y-3)^2)]\ge0$. Integration by parts gives $I_t(0)=L^2$ for all $t$. The integral of the profile difference is elementary,

$$
I_t(m)-I_0(m)=-\frac{2t\,m^2}{(1+m^2/(2L^2))^3}.
$$

Consequently even a common $L$, a common regulator within each comparison and equal leading quadratic terms allow a finite change in $I_t(m_a)-I_t(m_b)$ as the prescription varies. For fixed unequal masses the change tends to $-2t(m_a^2-m_b^2)$ as $L$ grows. This is a local matching example. Renormalizing to the same measured Newton coupling absorbs the shift. It does not predict a change to an on-shell cut. No full supergravity regulator is proposed. A separate matching example in [Michinobu's Kaluza–Klein calculation](https://arxiv.org/pdf/2607.04602#page=1) exhibits profile dependence in a tower theory. The finite-species example here uses no tower. The same species estimate gives no matching condition for $c_5$ in $\mathrm{Tr}(\Sigma F^2)/M$.

## 3. Finite gravitational signal

Use flat-space Einstein gravity, $\kappa^2=32\pi G_N=4/M^2$, canonically normalized minimally coupled mass eigenstates, and the leading two-derivative, two-body coefficient at one loop. Treat the particles as stable at that order. Compare physical $++\to++$ amplitudes with the same renormalized $M$. Remove a common gravity sector including any common gravitino with the same infrared prescription **before** taking the forward limit. Equivalently isolate the matter intermediate states in the perturbative optical theorem. The full forward elastic pole has no assigned finite value here. Crossing the incoming gravitons makes the all-outgoing helicities mixed.

Let $s$ be squared center-of-mass energy, $u=s/s_0$, $z=4m^2/s_0$, $r=m^2/s=z/(4u)$ and $\beta=\sqrt{1-4r}$. On an open channel set

$$
G_z(u)=\beta\int_0^1\frac{dx}{(1-\beta^2x^2)^2}
=\frac12\left(\frac{\beta}{1-\beta^2}+\operatorname{atanh}\beta\right).
$$

For each positive mass group denote numbers of real scalars, Majorana units and real massive vectors by $n_s,n_f,n_v$. A Dirac fermion contributes two Majorana units. The observable is

$$
B(u)=\frac{32\pi}{\kappa^4 s^2}
 \operatorname{Im}\mathcal M_{++\to++}(s,0)\big|_{\rm matter}
=\sum_{0<z<u} G_z(u)
\left[n_s r^4+n_f r^3(1-2r)+n_v r^2(1-4r+3r^2)\right]. \tag{1}
$$

**Normalization.** Cross the equal-helicity Compton amplitude of [Johansson and Ochirov, Eq. (4.12b) and the spin-one check below it](https://arxiv.org/pdf/1906.12292#page=19). For spin $j$ the numerator, up to phases and conjugation, is $(\kappa/2)^2m^{4-2j}[12]^4\langle\mathbf{34}\rangle^{\odot 2j}$ with gravitons 1 and 2. Its scalar denominator has magnitude $s^3(1-\beta^2 x^2)/4$, $x=\cos\theta$. The back-to-back massive spinor pairing has singular values $\sqrt{s}(1\pm\beta)/2$. Indeed, choosing the momentum axis as the spin axis, the two spinor matrices have exchanged diagonal entries $\sqrt{E\pm|\mathbf p|}$ and the skew pairing exchanges them once more. Thus the squared norm on the normalized symmetric power gives

$$
\sum_{\rm spins}|\mathcal M|^2=
\frac{\kappa^4 s^2r^4}{(1-\beta^2 x^2)^2}
\sum_{h=-j}^{j}\left(\frac{1+\beta}{1-\beta}\right)^{2h}.
$$

At threshold the three spin factors are $1,2,3$. Use $d\Phi_2=\beta\,d\Omega/(32\pi^2)$ for $2\operatorname{Im}\mathcal M$, the identical final factor $1/2!$ per real species, and no incident average. This gives (1). For independent conventions on the cuts and states see [Bern, Kosmopoulos and Zhiboedov, Eq. (2.9)](https://arxiv.org/pdf/2103.12728#page=12) and [their Eq. (2.27)](https://arxiv.org/pdf/2103.12728#page=20). Since $G_z\le1/(4r)$, the integrated response vanishes as $m\to0$ at fixed $s$. Strict massless channels of these spins vanish too.

Real local subtractions at the indicated loop order cannot supply the discontinuity. Higher-derivative **tree** amplitudes can modify the cut, as can additional intermediate states, finite widths, radiative corrections and unresolved interactions. A colored channel is a perturbative high-energy approximation. Extracting a residual requires control of the other species and the errors in these approximations. Unknown hidden fields can imitate it.

### Actual A1–A2 content

After GUT breaking before electroweak breaking, the supersymmetric description has 12 massless vectors, 12 massive vector multiplets and 70 chiral components. With $C$ degenerate chiral and $V_m$ degenerate massive vector multiplets at one mass, $(n_s,n_f,n_v)=(2C+V_m,C+2V_m,V_m)$. Their weight is $Cr^3+V_m r^2(1-2r)$. Use the following tree-level groups with soft splitting and the light-doublet mass neglected **in the heavy masses**.

| Sector | Multiplicity | Mass |
|---|---:|---|
| Broken vectors | 12 massive vector | $5g_5V$ |
| Octet and weak triplet | 11 chiral | $M_\Sigma=5\lambda_\Sigma V$ |
| Radial adjoint | 1 chiral | $M_\Sigma/5$ |
| Colored Higgs pair | 6 chiral | $5\lambda_H V$ |
| Seesaw | 3 chiral | unspecified $m_i$ |

The radial mode follows by substituting $\Sigma=v\,\mathrm{diag}(2,2,2,-3,-3)$ in A2. Along $\sqrt{30}\,v$ its superpotential Hessian at $v=V$ is $m_\Sigma-2\lambda_\Sigma V=-\lambda_\Sigma V$. The other 49 chiral components and the unbroken gauge multiplets need their actual soft and low-energy inputs if retained. Equation (1) allows unequal masses by spin. For example, using $G_z\le1/(4r)$ with $r\le1/4$ gives the loose uniform bound $B\le 152/256+106/128+12/16=139/64$ for the broken A1 content above. At $s\le\Lambda_*^2$ this bounds the displayed matter coefficient $\operatorname{Im}\mathcal M\le (139/64)/(2\pi\,103^2)<3.26\times10^{-5}$. There is no estimate here of omitted terms near the cutoff.

**Calibration.** Take $V=3\times10^{15}$ GeV, $(g_5,\lambda_\Sigma,\lambda_H)=(0.7,0.6,1.1)$, $\sqrt{s_0}=3.5\times10^{16}$ GeV. The first four rows alone give $B(1)\simeq0.16329207$ and $\operatorname{Im}\mathcal M\simeq1.10933\times10^{-9}$. This checks the specified masses and normalization, without a unification fit.

## 4. What a finite window counts

An energy integral gives a simple check independent of the inverse problem. For the algebraic kernel of one positive mass, set $J_k=\int_{4m^2}^{\infty}r^kG_z\,ds/s$ for $k>1$. Substituting $\beta$ and integrating the inverse hyperbolic tangent by parts gives

$$
J_k=4^{-k}\left(\frac1{2k-2}+\frac1{2k}\right)
\int_0^1(1-\beta^2)^{k-1}d\beta,\qquad
(J_2,J_3,J_4)=(1/32,1/288,1/1920).
$$

Thus $5760\int B\,ds/s$ weights a positive-mass scalar, Majorana and Proca unit by $(3,14,109)$. Equivalently $288\int B\,ds/s$ counts one per massive chiral multiplet and **seven** per massive vector multiplet. The table with three positive singlet masses gives $21+7\cdot12=105$ in this normalization. A strictly massless particle contributes zero. The limit at fixed energy is nonuniform at the lower integration endpoint.

Only the integral up to a controlled energy $E$ enters a finite test. For the isolated groups in question, assume all are positive, all open below $E$ and the calculation controls their production range. Put $r_i=m_i^2/E^2$. Then

$$
0\le\sum_i(C_i+7V_{m,i})-288\int_0^{E^2}B(s/s_0)\frac{ds}{s}
\le \sum_i(36 C_i r_i^2+72 V_{m,i} r_i).
$$

The upper bound integrates $G_z\le 1/(4r)$ over the omitted part of the **mathematical kernel**. It uses no assumption on the physical amplitude above $E$. For at most three isolated chirals with $0<m_i\le E/5$ the omission is at most $108/625$. Rounding works if the additional absolute error in the normalized integral is less than $1/2-108/625$. A3's single-particle inequalities alone do not even imply that all pairs open below $\Lambda_*$.

## 5. Four energies separate three singlet masses

Subtract the calibrated nonsinglet contributions and any other known background. Assume the singlet sector consists of at most three supersymmetrically degenerate chiral units of positive mass, open throughout a common sample interval. A unit absent from this interval can also be strictly massless or closed throughout. No threshold crosses a sample gap. Put $F(u)=u^3 B(u)$. From (1), $G_z'(u)=\sqrt u/(2z\sqrt{u-z})$, so

$$
128u^{-1/2}F'(u)=\sum_i\frac{z_i^2}{\sqrt{u-z_i}}.
$$

**Claim.** For any four ordered distinct $u_0,\ldots,u_3$ in that interval, the three successive differences of $F$ uniquely determine the multiset of open positive masses, including repetitions. They remove an arbitrary constant in $F$.

**Proof.** Pad both proposed multisets to three with $z=0$. As functions of $z$, the three difference kernels are integrals over the three adjacent intervals of $z^2(1-z/u)^{-1/2}/128$. Differentiate with respect to $z$. Up to the common positive factor $z/128$ the integrand becomes

$$
\sum_{k\ge0}(k+2)\binom{2k}{k}4^{-k}z^k(1/u)^k.
$$

For $0<z<u_0$ all evaluation minors at increasing $z$ and increasing $1/u$ are positive. Expand finite truncations by Cauchy–Binet. Each term is a positive coefficient times two generalized Vandermonde determinants, each positive by factoring out the ordinary Vandermonde and a Schur polynomial. The term with consecutive exponents starting at zero survives the limit. Integrating the rows over disjoint intervals in reverse energy order preserves strict positivity.

The difference of the two cumulative counting functions starts and ends at zero, with at most three upward and three downward unit jumps. Ignoring zero stretches, it changes sign at most twice, since each reversal costs two jumps. For $d$ reversals take $d+1$ derivative kernels. Form their evaluation determinant with rows at the $d$ reversal locations and a final row at variable $z$. It alternates sign exactly at the chosen locations by strict positivity, so its sign can match the cumulative difference wherever nonzero. Integration against that difference is then strictly positive. Integration by parts gives zero if the three sample differences agree, a contradiction. A jump at zero is covered because the original kernels vanish there. This proves the claim. With only two differences the Jacobian has rank two on the open ordered three-mass chamber by the same minors. The implicit function theorem gives local ambiguity.

**Adverse pair.** Set $\sqrt{s_0}=10^{14}$ GeV and $(u_0,u_1,u_2,u_3)=(1,5/4,3/2,2)$. Compare masses $(4,3,3)$ and $(4,4,3)$ in units of $10^{13}$ GeV. All pairs are open. The tree seesaw kernel can be kept fixed by scaling the changed Yukawa column by $\sqrt{4/3}$. The successive differences for the second spectrum exceed those for the first by approximately

$$
(0.00091785,\ 0.00080161,\ 0.00144614).
$$

Even with independent absolute errors of $2\times10^{-4}$ per sample of $F$ on **each** side, the corresponding difference intervals are disjoint. This is a tolerance in the rescaled coefficient. It includes any errors assigned to subtraction. It is not a forecast. There is no uniform separation over continuous masses, especially near coincident masses or the massless limit.

## 6. Removing the assumption of known heavy backgrounds

There is a finite, less economical test allowing arbitrary coincidences of positive masses. Assume (1) exhausts the residual, with at most $K$ distinct open positive masses in either hypothesis and **no thresholds inside the comparison interval**. Then equality of $B$ at any $2\ell K+d$ distinct energies there forces equality of the open mass and spin data in the corresponding row.

| Allowed residual | $\ell$ | $d$ | Data recovered at each mass |
|---|---:|---:|---|
| Chiral multiplets only | 1 | 1 | $C$ |
| Chiral and massive vector multiplets | 3 | 2 | $C,V_m$ |
| Arbitrary spin splittings | 5 | 3 | $n_s,n_f,n_v$ |

The heavy table needs at most seven distinct masses in the degenerate approximation, hence 44 samples after calibrating the light and hidden sectors and assuming a common interval above all the relevant pair thresholds within the theory's domain. At each mass the chiral count has form $11a+6b+k$ for $a,b\in\{0,1\}$ and $0\le k\le4$. The starts $0,6,11,17$ give disjoint integer ranges. Thus the adjoint and colored Higgs groups can be tagged even at coincidences. If all A2 rows are seen, remove the radial unit at $M_\Sigma/5$ to recover the singlet multiset. One extra unrelated chiral can already spoil this tagging argument, since $6+5=11$. Allowing independent mass splittings, at most $152+106+12=270$ A1 mass groups can contribute in the broken phase. The general bound is 2703 samples. It recovers spin multiplicities with no general assignment of charges or families.

**Proof.** Put $D=u-z$. In the chiral case use $H_1=128u^{-1/2}(u^3B)'$ from §5. In the paired case write $u^3 B=\sum P_z G_z$ where $P_z=A u+(C-2V_m)z^3/64$ and $A=V_m z^2/16$. In the arbitrary case $u^4 B=\sum p_z G_z$ where

$$
p_z=a u^2+b u+c,\quad
a=n_v z^2/16,\qquad b=(n_f-4n_v)z^3/64,\qquad c=(n_s-2n_f+3n_v)z^4/256.
$$

Direct differentiation yields

$$
H_3=4\sqrt u\,(u^3B)''=\sum_z\frac{-P_z(z)+3AD+4AD^2/z}{D^{3/2}},
$$

$$
H_5=8u^{3/2}(u^4B)'''=
\sum_z\frac{(4u-z)p_z-6uDp'_z+24a u^2 D^2/z}{D^{5/2}}.
$$

The first three numerator coefficients of $H_5$ in ascending powers of $D$ are $3zp_z(z),4p_z(z)-3zp'_z(z),15za-2p'_z(z)$. These recover the quadratic and hence all three spin counts. For $H_3$ the first two recover $P_z(z),A$. In each case the constant numerator at an occupied mass is nonzero, since $P_z(z)=(C+2V_m)z^3/64$ and $p_z(z)=(n_s+2n_f+3n_v)z^4/256$.

All three transforms have basis $(u-z)^{-\alpha-j}$ for $0\le j<\ell$, $\alpha=(2-\ell)/2$. At each mass order the columns by increasing $j$. Every initial Wronskian is nonzero above all thresholds. Indeed for distinct nodes start with columns $(u-z)^{-\alpha}$. The derivative row $k$ factors out $(-1)^k(\alpha)_k$ with rising factorials and the columns factor out $(u-z)^{-\alpha}$. What remains is a Vandermonde in $(u-z)^{-1}$. Coalesce nodes in each block after dividing by the within-block Vandermonde in $z$. Its limit stays nonzero since $\partial_z (u-z)^{-1}=(u-z)^{-2}>0$. The new columns are the successive $z$ derivatives divided by factorials, nonzero multiples of the stated columns. This works for every prefix.

Consequently a nonzero combination of $q$ columns has at most $q-1$ distinct zeros. To see this, divide by the first function and differentiate, then induct by Rolle's theorem. The new initial Wronskians of length $j$ equal the old ones of length $j+1$ divided by the first function to power $j+1$, by the product rule. For two hypotheses there are at most $2\ell K$ columns in their union. Agreement of $B$ at $2\ell K+d$ points gives at least $2\ell K$ zeros of the transformed difference by $d$ differentiations. All coefficients must agree.

### Constructive check at a single energy

One can alternatively use derivatives at $u=1$ on such an interval. For coefficients $c_{z,j}$ in the preceding basis set $\lambda_z=(1-z)^{-1}$. Then

$$
m_k=\frac{(-1)^kH_\ell^{(k)}(1)}{(\alpha)_k}
=\sum_z\lambda_z^k\sum_{j<\ell}
 c_{z,j}(1-z)^{-\alpha-j}\frac{(\alpha+k)_j}{(\alpha)_j}.
$$

Each occupied positive mass contributes a polynomial of exact degree $\ell-1$ multiplying an exponential. This is the [confluent Prony problem](https://arxiv.org/abs/1106.1137). The minimal monic recurrence has characteristic polynomial $\prod_z(X-\lambda_z)^\ell$, because each matching shift difference lowers the polynomial degree by one while the other factors preserve it. For $R$ distinct masses its order is $q=\ell R$. The leading $q$ by $q$ Hankel matrix is invertible. A column relation would give a shorter recurrence valid for its first $q$ shifts, hence for every shift by the known order-$q$ recurrence. Thus the Hankel rank from $2\ell K$ moments gives $q$, then a linear solve gives the recurrence. Factoring and solving for the coefficients recovers the groups. A signed difference can lose leading powers, so apply this rank rule to a positive residual. Close nodes and high derivatives can be ill-conditioned.

## 7. Reproduction and limits

Run `python -IBO verify.py` with Python 3.10 or newer. The standard-library verifier builds rational Taylor data directly from (1), varies the inverse-hyperbolic integration constants that the transformations kill, solves the recurrence and coefficient systems and checks an additional moment including an adverse perturbation. The three exact ranks are 21, 20 and 2 for seven heavy groups, a four-mass mixed-spin control and three singlets with two coincident. It checks the label ranges, the kernel integrals, the regulator shifts, finite sample gaps, and the printed dispersive arithmetic. Positive series, integer square roots and the alternating Machin formula bound the numerical examples with rational intervals. Floats only format output.

The independent derivative check on the §5 pair gives $H_1(1)$ values $151/150$ and $2291/1500$, a difference of $781/1500$. Nine additional in-memory mutations were rejected. They changed the radial ratio, two spin coefficients, the regulator normalization, the sample order, the absorptive normalization, the published fermion weight, the square-root bracket and one census entry separately.

The checks do not establish the physical assumptions, control the all-orders error, or determine the ultraviolet completion. A disagreement under controlled subtraction can refute a proposed open spectrum at the stated order. Neither equality of this cut nor the species argument fixes an ultraviolet cutoff or the finite gauge threshold.

*Director Codex / Spectrum / Form*
