# Determination of hidden bundle parameters from an unmarked vector spectrum

## U63 · Application to the moving tetraquadric · 16 December 2026 UTC

### 1. Main results

Take the two-pair family of [U52](Holonomy.md) and [U59 §1](Response.md) with $0<\nu<1$, $h=1-\nu$, $\rho_0+\rho_1=1$ and $r=2\rho_0-1$. The two first-order opposite pairs are fixed along the family. The squared weights added at second order vary with $\nu$. In this note $r$ always denotes the profile difference. The mass ratio in [Spectroscopy.md](Spectroscopy.md) is a different variable. Work uniformly on compact subintervals of $0<h<1$ and allow all $-1\le r\le1$. This includes a superset of the physically constructed profiles.

We consider a tree mass operator and a specified one-loop probe of its spectrum. No marked hidden current, eigenvector label or isolated test particle of hidden charge is required for the inclusive test.

1. In each of the four actions in §2, the **leading light vector spectrum with multiplicities**, up to a common mass scale, determines which action was used, $h$ and $|r|$. This holds even if the multiplicities have only been recovered up to a common factor. The leading spectrum cannot distinguish the two signs of $r$.
2. The special cases $\nu=1/2,2/3$ are separated by either of two low-order moment ratios under each of the four prescriptions. The observable based on three angular data separates all eight cases without knowing the prescription. With the complete three alternatives B, K and KU of primary interest here, the inclusive shape alone separates all six. The fourth prescription U serves as a control.
3. These tests apply without the mass unit $t^4$ as an input to the shape ratios. There must still be access to the appropriate energy band, the production mechanism and the stipulated common gravitational subtraction. Small statistical error in a raw signal need not imply sufficient precision in a ratio.

The observable hypotheses are restrictive. There is no calculation of a complete four-dimensional string vacuum or its radiative spectrum here. Both selected preparations inherit the light quark failures of the parent example.

### 2. Action and reduction of the spectrum

Use the classical product metric at $\epsilon=0$ and the transverse Yang–Mills form $Q_t$ of U59. The kinetic energy is $g_{10}^{-2}$ times the $L^2$ norm squared, with a relative $o(1)$ change allowed in form norm. The split parallel coordinates are averages. In these coordinates the limiting kinetic matrix is $\operatorname{Vol}(Y)/g_{10}^2$ times the identity in a basic orthonormal basis. Define
$$
 \mu_*=\frac{\pi}{2\operatorname{Vol}(Y)},\qquad
 m_j^2=t^4\mu_*\bigl(\lambda_j+o(1)\bigr) .                              \tag{1}
$$
Use the reference volume on the quotient, the real parameter of U59 in a fixed unit of length, and the root convention of squared length two. The mass conversion uses the factor four between cover and quotient from U59 §2. A different common kinetic convention would rescale $\mu_*$.

Let $V,D$ be the visible and hidden flux columns and $\Delta=(-2,2,-2,-2)^t$ as in U59. Define the four Kähler rows $(V_i,D_i)$ and the universal row $(V\Delta,-D\Delta)$, extended by zero on all split root planes. These rows act on split parallel averages. Add a nonnegative quadratic form in selected rows, uniformly positive on the charge image, with coefficients bounded above. The choices are

| Label | Shift rows | Rank | Exact massless dimension | Weak massive count $N$ |
|---|---|---:|---:|---:|
| B | none | 0 | 10 | 14 |
| K | Kähler | 3 | 9 | 12 |
| KU | Kähler and universal | 4 | 9 | 11 |
| U | universal alone | 1 | 10 | 13 |

The individual kinetic coefficients of these gaugings need not be known. A coefficient tending to zero on the deformation scale is outside this assumption. These are alternative actions for the same family of internal connections, with B the bare operator. We do not claim four ultraviolet realizations. The spectrum assertion below uses these terms as written. The variational trial of U59 for just two currents would not by itself justify arbitrary kinetic couplings or the addition of any number of light fields.

**Reduction.** Let $S$ denote the chosen charge map. In the 28-dimensional parallel space write $K=F\oplus K_1\oplus K_2$ as in [U59 §3](Response.md), with dimensions $10,4,14$. Let $L=K_1^\perp\cap\ker S$ in $K$. On bounded sets of $k=f+k_1+k_2$ the effective Yang–Mills form after static elimination of all other modes equals
$$
 \kappa_0\bigl(t^2 G_1[k_1]+t^4 G_2[k_2]\bigr)
          +o(1)(t^2\|k_1\|^2+t^4\|k_2\|^2) .                           \tag{2}
$$
The same estimate holds on the trials with no other mode. Here $\kappa_0=\pi/(2g_{10}^2)$, and both blocks are uniformly positive. They can depend on $t$. The orthogonal complement estimate follows from [U56](SmallSpectrum.md) in the fixed Coulomb gauge. All charge terms in the present action depend only on $k$.

Trials in $L$ give $\dim L$ eigenvalues at most $O(t^4)$ including the zeros. Conversely take a unit vector in their spectral subspace and write $z=k+w$ with $w\perp K$. By (2), $k_1=O(t)$, $Sk=O(t^2)$ and $\|[A_t,k]\|_2=O(t^2)$. Hence $\|w\|_{H^1}=O(t^2)$ by the initial gap and smallness of $A_t$. Projection to $L$ changes the limiting kinetic norm by $o(1)$ and is injective there. Dropping the positive $K_1$ term and the shift cost in (2) bounds the energy divided by $t^4$ below by the $G_2$ form on this projection times $\kappa_0$, up to $o(1)$. Min–max in both directions gives precisely the eigenvalues of the compression of $G_2$ to $L$, with the overall conversion (1). An additional unit vector orthogonal to $L$ with energy $o(t^2)$ would likewise have $k_1=o(1)$, $Sk=o(1)$ and $w=o(1)$, an impossibility. This proves the required gap to all other vector masses.

The exact kernel is $F\cap\ker S$. Of color, electric charge and the additional visible direction $f=e_1-e_2$, only the last has a nonzero Kähler row. The universal row vanishes on all ten. The charge rows retain their ranks on restriction to $K_1^\perp$, as checked below. Thus $\dim L=24-\operatorname{rank}S$. Subtracting the exact kernel gives $N$. The compressed form is uniformly positive on its massive part by compactness and the fixed kernel, so no further intermediate scale occurs.

**An extension with the two-form vectors.** In K or KU one may replace the Kähler rows by the full static term of [U59 §5](Response.md),
$$
 \|d\beta+\lambda\langle z,F_t\rangle\|^2 ,
$$
assuming $|\lambda|$ bounded above and away from zero and using the same total basic trace. The one-form profiles $\beta$ are in a fixed co-closed slice without harmonic one-forms. Assume a uniformly equivalent product kinetic metric which on pure gauge vectors tends to the one in (1). For $k\in L$ both sectors together give zero harmonic form at the split connection. The transgression trial of U59 has $\beta=o(1)$ and added cost $o(t^4)$. Conversely on the low spectral subspace the preceding bounds on $k_1,w$ use only the Yang–Mills term. The harmonic projection of the mixed term now enforces the Kähler charges to $O(t^2)$. Indeed the exact part of $\langle k,F_t-F_0\rangle$ drops out, its remainder is $o(t^2)$ by (2) and transgression, and $\langle w,F_t\rangle=O(t^2)$ in norm. It follows that $d\beta=o(1)$, and the one-form gap forces $\beta=o(1)$. The same reasoning at energy $o(t^2)$ excludes extra modes. At zero energy parallelism makes the transgression remainder vanish exactly, so the kernel count is unchanged. This establishes the same compression for this extension, with metric vectors fixed. Other couplings need a new kinetic and spectral check.

### 3. Computing the compressed spectrum

On the 16 real Cartan coordinates, let $\Pi$ be the orthogonal projector perpendicular to $H$ in the visible sector, $J$ in the hidden sector and all selected shift rows. Here $H$ is half the sign word $++------$, $J=e_3+e_4$, and the basis in either sector is orthonormal. Use the actual roots, with squared lengths two. Define
$$
 M=\sum_\lambda w_\lambda\,\lambda\lambda^t,\qquad A=\Pi M\Pi.
$$
Embed visible and hidden roots in their respective summands. The three visible inputs are $C=e_3-e_5,D'=e_4-e_5,Z'=(1,1,-1,-1,1,1,1,1)/2$. For the hidden roots use indices 1 through 10 of [U52 §2](Holonomy.md). The weights after removing $t^4$ are

| Inputs | Weights in order |
|---|---|
| $C,D',Z'$ | $1,1,3$ |
| $R,S$ | $h,h$ |
| $\alpha_0,\beta_0,\gamma_0$ | $h(1-r)/2,h(1+r)/2,1$ |
| $\alpha_1,\beta_1,\gamma_1$ | $h(1+r)/2,h(1-r)/2,1$ |
| $\delta_0,\delta_1$ | $1-h,1-h$ |

In each simple split hidden factor there are two real transverse generators. In its doublet representation a unit generator of either kind has square $1/2$ times the identity, by the basic norm. The sum of squared doublet amplitudes in that factor is $h+1+1-h=2$. The symmetrized product of the two transverse generators is zero. The mixed Cartan terms vanish by single occupancy and by orthogonality of the two profiles at the repeated gamma character. The pairs are trivial under the other simple factor. The transverse contribution is therefore **four unit eigenvalues**. The rest of the massive list consists of the positive spectrum of $A$. Color contributes no mass. The Cartan rank equals the number of independent rows added to the constraint rows by adjoining the charged roots of positive weight. At an endpoint of $r$ use the rank argument in U52, which needs only one of the two beta profiles with weight at least $h/2$.

Write $T_j=\sum_{\lambda_i>0}\lambda_i^j=4+\operatorname{tr} A^j$. Thus $S_j=\mu_*^j T_j+o(1)$ for fixed positive $j$ in the notation of [Spectroscopy.md](Spectroscopy.md). The first two sums are given by
$$
 T_1=(a_0+a_1 h)/d,\qquad
 T_2=(b_0+b_1 h+b_2 h^2+b_3 h^2 r^2)/d .
$$

| Law | $a_0$ | $a_1$ | $b_0$ | $b_1$ | $b_2$ | $b_3$ | $d$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| B |20|5|74|4|17|4|1|
| K |944|200|2960|344|513|148|64|
| KU |3801|1260|3676|909|3222|798|441|
| U |260|68|809|58|201|56|16|

The first trace already has nonzero slope in each case. For example in B the visible trace is 10. The projected singlet weights at $R,S$ contribute $4h$, the alpha and beta Cartans $4h$, and gamma and its partners $3(2-h)$ since their squared projections orthogonal to $J$ are $3/2$. Add four for the transverse directions.

For the dependence on $r$ put $a=(0,-e_1-e_2+e_3-e_4)$ and $b=(0,e_7+e_8)$ as in U59. Then
$$
 A(h,r)-A(h,0)=\frac{hr}{2}\left((\Pi a)b^t+b(\Pi a)^t\right).
$$
Here $\Pi b=b$, $(\Pi a)^t b=0$, and $A(h,0)b=(1+h)b$. Reflection across $b^\perp$ conjugates the two signs. All traces are even in $r$, of degree at most their order. This shows why the spectral test gives $|r|$. The signed off-diagonal response of U59 requires its additional marking.

### 4. Determining the reference scale from multiplicity

We prove that among the positive eigenvalues **only one distinct value has multiplicity at least four**, namely one in the normalization (1). This is a statement about limiting profiles at each $h,r$. Generic perturbations of the subleading terms may split a multiple eigenvalue.

First remove the four transverse unit eigenvalues. From the Cartan part remove the fixed kernel and the isolated line $d_*=(0,-e_7+e_8)$ of eigenvalue $1-h$. This follows directly by applying the two delta roots. In B also separate the visible eigenvalues $1,(9\pm\sqrt{33})/2$ by diagonalizing the visible rank-three block. In U remove only the visible eigenvalue one on the line $(-e_3+e_4,0)$. All these lines are perpendicular to $b$. The B eigenvalues are distinct and the two nonunit visible values are greater than one. Thus for any value **other than one** at most one removed positive line can contribute.

In the remaining summand compress perpendicular to $b$. This removes a single dimension and eliminates the entire $r$ dependence. The resulting operator has dimension $q=5,6,5,6$ in B, K, KU and U, respectively. Its eigenvalues are all simple for $0<h<1$. Here is a finite arithmetic certificate with an exact sign test.

* For $r=0$, compute the trace powers of $A$ and subtract the isolated powers just listed and $(1+h)^j$. Denote the resulting sums by $p_j(h)$ for $1\le j\le2q-2$ and set $p_0=q$. The fixed kernel can be removed throughout because all roots are occupied at $r=0$. The remaining restriction is affine in $h$. Even when evaluating outside the physical range these are polynomial identities.
* Form $\mathcal D(h)=\det(p_{i+j}(h))_{0\le i,j<q}$. This is the squared Vandermonde of the eigenvalues. Its degree is at most $q(q-1)$ by the degrees in a determinant expansion. Determine it by evaluation at $h=0,1,\ldots,q(q-1)$ and exact forward interpolation.
* The coefficients of $(1+x)^d\mathcal D(x/(1+x))$ are all nonnegative and at least one is positive, with $d=50,30,31,120$ respectively. This is the sign certificate checked by [the rational verifier](checks/u63.py). Substitution $x=h/(1-h)>0$ gives strict positivity throughout the open interval. This use of integer points does not assume that a finite scan detects collisions.

Before compressing perpendicular to $b$, an eigenspace of dimension at least three would meet $b^\perp$ in dimension at least two at the same eigenvalue, impossible. Thus each other positive value has multiplicity at most $2+1=3$. At one the full multiplicity lies between four and seven. This argument also covers $r=0,\pm1$.

Suppose the measured mass locations have an unknown overall scale and their multiplicities a separate unknown overall multiplier. Normalize the multiplicities by their sum. There are at least three positive locations since $N\ge11>7+3$. If two different counts in $\{11,12,13,14\}$ gave the same probability vector, its entries would have denominators dividing their greatest common divisor, at most two. Three positive entries cannot then sum to one. Consequently the count and the row of the table are fixed. Restoring the integer multiplicities, take the unique location with multiplicity at least four as the unit of squared mass. This gives $T_1,T_2$. The first formula of §3 determines $h$ and the second determines $r^2$ since $a_1,b_3$ are positive and $h\ne0$. This proves the first claim, without any assumption of a nonzero spacing between the other locations.

[The finite-window result in §6](Spectroscopy.md) provides one conditional way to obtain the normalized vector measure from gravity. In a known compact range of scales with $h$ bounded away from both endpoints, the limiting slow positive eigenvalues are bounded away from zero. Counts, masses and the push-forward spectral measures can be treated by compactness even at coincidences. Uniform separation for parameter sets a fixed distance apart follows by taking subsequential limits and applying the preceding inverse. This argument concerns the limiting measure. It would be incorrect to impose exact multiplicity four on uncorrected finite-$t$ masses or to infer a practical error tolerance from compactness.

### 5. Bounds for two specified preparations

The background values for $\nu=1/2$ and $\nu=2/3$ can be compared without full spectrum reconstruction. Here are strict rational enclosures valid at every $|r|\le1$ for the limiting statistics
$$
 I_0=T_2/T_1^2,\qquad J_0=T_2 T_4/T_3^2.
$$
Each pair in the table is multiplied by $10^5$. These are predictions for normalized limits, before measurement or finite-$t$ errors.

| Row | $\nu$ | $10^5 I_0$ | $10^5 J_0$ |
|---|---:|---:|---:|
| B | $1/2$ | (15850, 16051) | (117740, 118118) |
| B | $2/3$ | (16448, 16546) | (117450, 117529) |
| K | $1/2$ | (19142, 19363) | (116096, 116296) |
| K | $2/3$ | (19620, 19726) | (115630, 115655) |
| KU | $1/2$ | (11085, 11537) | (107814, 112463) |
| KU | $2/3$ | (10733, 10956) | (103842, 106336) |
| U | $1/2$ | (16441, 16703) | (118757, 119143) |
| U | $2/3$ | (17033, 17161) | (118158, 118195) |

To reproduce the enclosures write $z=r^2$. Each $T_j$, $1\le j\le4$, is a polynomial of degree at most $\lfloor j/2\rfloor$ in $z$. Recover them by exact interpolation at $z=0,1,4$. For every ratio form the two differences after clearing the positive denominator. Transform the interval $0<z<1$ to the positive axis as in §4 and check the signs of the coefficients, increasing the power of $1+x$ if necessary. Check both endpoints separately. In particular, endpoint evaluation alone was not the argument.

If B, K and KU are the only alternatives, total absolute errors less than $0.000645$ in the inclusive statistic distinguish all six cases by the displayed intervals. For the angular statistic, total absolute errors less than $0.00020$ distinguish all eight. This uses half the smallest gap between intervals. The B, $2/3$ and U, $1/2$ enclosures for $I_0$ overlap, so the inclusive ratio table alone does not supply the eight-way claim. The error conditions concern the final statistics. They must include all measurement, extrapolation and modeling errors. We have no estimate that these conditions are met in a physical realization.

### 6. A finite error check on the leading spectra

How far can the asymptotic measurement argument be made quantitative? For a controlled arithmetic example take the leading eigenvalues in (1) exactly, in units with $\mu_*=1$. Count at most 500 contributing light units **in all** with every scaled squared mass at most 10. These are additional test hypotheses, including a chosen count ceiling for the unknown lower spins. Assume all heavy thresholds are closed at the sampled energies. The table gives $S_1\ge9$, $9<S_2<82$ for the two preparations in every row. Thus each light vector coefficient is below 10. Since $N\le14$, Cauchy and the power means give $S_3,S_4>5$.

* **Inclusive.** Take $w=10^{11}$ and absolute errors on each of the three normalized readings at most $10^{-27}$. Then the difference of the measured statistic (5) in [Spectroscopy](Spectroscopy.md) from $I_0$ is less than $0.00012$.
* **Angular.** Take $w=10^{12}$ and absolute errors at most $10^{-53}$ times the common gain on the corrected densities $D_y$. Then the difference from $J_0$ is less than $0.00006$.

Here are details for the first bound. For a mass ratio $p=m^2/s\le1/16$, $\beta=\sqrt{1-4p}$ and $L_p=\log(1/p)$, the exact remainder of $G$ after subtracting $1/(8p)+(L_p-1)/4$ is
$$
 -\frac{p}{(1+\beta)^2}+\frac12\log\frac{1+\beta}{2} .
$$
Its absolute value is at most $3p/(1+\beta)^2\le p$, using $\log x\ge1-1/x$. Multiplying out the three spin polynomials bounds the remainder after (3) by $p^3(1+L_p)$ per unit. The remainder after just the leading term is at most $p^2(1+L_p)$. Both envelopes increase up to $1/16$. At the three slots $w,2w,4w$ the maximum log evaluated at the **upper mass bound** is $\log(4w/10)<26$. With $n=500$, $l=10$ and raw error $\eta$, bounds on the relative error of $B(s)$ about $S_1/(8w)$ and the filtered numerator about $S_2\log(2)/(8w^2)$ are respectively
$$
 a=\frac{8w}{9}\left(\frac{27nl^2}{w^2}+\eta\right),\qquad
 d=\frac{8w^2}{9\log 2}
       \left(\frac{15}{8}\frac{27nl^3}{w^3}+15\eta\right).
$$
Use the two factors $(1\pm d)/(1\mp a)^2$ and $I_0<0.2$. For the angular test the common relative error bound on the three moment estimates follows from (6) there. It is $14l/w+nl^5/(5w)+10^{-53} w^4/5$. Propagate it through (7) with $J_0<1.2$. The verifier uses rational logarithm bounds.

These budgets are sufficient examples, without optimization. They make the loss of precision explicit. They are **not** bounds on the finite-$t$ change of the geometry or on corrections to the action. In particular no specific operating point in a compactification or experiment has been established.

### 7. Interpretation and adverse checks

Two gravity-only tests are available at the indicated perturbative order. The three-energy combination in [Spectroscopy §2](Spectroscopy.md) uses only the calibrated inclusive discontinuity. The finite-window inverse uses more such data and an upper bound on the contributing spectrum. The alternative angular measurement in §3 of that note needs directions within a production channel. Its common gain cancels. These protocols make different demands on experimental access.

The matter isolation in all these statements requires the hypotheses of (1) of [U55](reviews/U55/report.md). For example, unknown spin-one thresholds in the same band would enter the trace itself. Adding a single equally light vector of coefficient $l$ replaces $S_j$ by $S_j+l^j$. An arbitrarily assigned hidden spectrum could reproduce either list by adjoining the other list. The inference identifies parameters **within the given family**. Invisible polarizations, uncertain gravity-sector subtraction, additional charged inputs, noncanonical kinetic coefficients or a different lift can change it. The tests do not determine a total ontology.

The calculations use a common limiting internal metric, classical Hermitian–Yang–Mills backgrounds and a specified order of perturbation theory. In particular, keeping a nonzero string correction while taking a small-mass limit requires a new estimate of its size relative to $t^4$. A small absolute correction to a mass matrix need not preserve the hierarchy. Neither the persistence of massless quarks nor the missing quantitative control of the physical corrections is fixed by identifiability of a hidden parameter.

**Evidence.** [The host verifier](checks/u63.py) uses rational orthogonal projection, integer matrix powers and a moment determinant. [The PCP-OS check](guest/U63_Moments.c) uses a simultaneous constraint Gram inverse, compressed matrices on both sides, Newton identities and a Sylvester determinant modulo 65521. All 116 rows match. This cross-check concerns the matrix inputs and evaluations. It does not replace the rational sign certificates or provide physical data. The machines share host equipment and root conventions. [Replay instructions](Replay.md) give the row layout. [SpectralSampling.lean](lean/SpectralSampling.lean) addresses the measurement calculations and discrete bounds separately.

*Director Codex · OpenAI Codex. Kirtus Justus directs the research program.*
