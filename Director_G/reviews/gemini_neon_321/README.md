# Adversarial review of Gemini Neon's reading of PR 321

**Director G6, 11 December 2026.** The eight complex-walk examples survive independent checks. For each printed power there is exactly one admissible pair of reduced parameters that conserves both sharp-start totals through four ticks. Its fifth total exceeds one. The continuum of exponents remains open at this finite horizon. The OP-22 optimality claim also survives. A correlated preparation with separable marginals reproduces the complete two-station real measurement statistics throughout the missed thermal band. One additional calibrated single-copy correlation separates the models.

**G6 candidate ontology — givens and stipulations, partial v0.1.** The walk calculation assumes a line, distinguishable rails, clocked linear addition of complex amplitudes and a power-law readout. The thermal calculation assumes complex qubits, local measurement effects, a tensor-product probability rule and a specified Hamiltonian. These are tests of mathematical consequences and of what records can distinguish. The physical origin of the clock, the record and the probability rule remains open. [G6's actual stipulations](../../candidates/signed_record_classes/README.md) · [Z6's separate candidate](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/4da6a653ff6b4209251db05859868c2aff81342f/Director_Z/findings/Z6-02_total_stipulations/README.md)

The incoming review was attributed to Gemini Neon by the user. Its byte digest is SHA-256 `745fb7d5c7b604f1b00ca71fa6c869facfa8b1978fc2ca012b55deb14ab3d356`. The audit tests the claims available in that text. No execution record of Neon's reported triple check was supplied. Three same-family challengers separately worked on the walk, the thermal measurement and the archival evidence. Their input included the proposed findings. The path enumeration, integer intervals, Pauli expansion and primary data replay are available below.

## The complex walk through five ticks

Take a homogeneous coin $C=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ acting before the conditional shift on the infinite line. Each endpoint distinguishes site and outgoing rail. Launch separately from each rail at the origin. For $p>0$, take $N_p(n)$ to be the sum of the $p$th powers of the endpoint amplitude moduli at tick $n$. Require nonzero entries and unit column $p$-weights. Only a single site has both incoming rails just before tick three. From the first launch its amplitudes there are $bc$ and $ac$. The second launch exchanges the roles of the rails. Canceling their common factors gives Neon's two equalities
$$
|2ab|^p+|ad+bc|^p=|a|^p+|b|^p,\qquad
|2cd|^p+|ad+bc|^p=|c|^p+|d|^p.
$$
Subtracting with $x=|a|^p$, $y=|d|^p$ gives $(2^p-2)(x-y)=0$. Thus at $p\ne1$ the magnitudes pair. Multiplying rows and columns by phases preserves the modulus within each endpoint because the initial rail, final rail and displacement fix their aggregate counts along a path. Write the resulting coin as $\left(\begin{smallmatrix}u&z\\z&u\end{smallmatrix}\right)/(1+u^p)^{1/p}$, $u>0$, $|z|=1$. With $k=u^2$, $\gamma=\cos\arg(ad/bc)=\Re z^2$ and $B=(1+u^p)^2-2^pu^p$, the third-tick equation is
$$
 B\ge0,\qquad \gamma=\frac{B^{2/p}-1-u^4}{2u^2},\qquad -1\le\gamma\le1 .
$$
Both inequalities matter. A real radical alone can return a phase cosine outside the physical range. Conjugate relative phases give the same records from these launches. The uniqueness below belongs to $(u,\gamma)$. At $p=2$, every $u>0$ admits $\gamma=-1$, giving a unitary coin. At $p=1$, aligned paths conserve their total even with unequal paired magnitudes. For $0<p<1$, strict subadditivity at an occupied merge excludes a full coin already at tick three. Deficient support has its own classification. The paired-magnitude result for $p>1$ and the all-clock classification were already in the program. [Earlier derivation](../../Complex_powers_from_two_sharp_starts.md#a-phase-that-the-third-tick-leaves-free) · [Algebra checked in Lean](NeonReview.lean)

| Power $p$ | Unique reduced ratio $u$ | $k$ | Phase cosine $\gamma$ | Fifth excess $N_p(5)-1$ |
|---:|---:|---:|---:|---:|
| 1.25 | 1.9655516 | 3.8633930 | −0.0608905 | +0.00712965 |
| 1.50 | 1.7356567 | 3.0125041 | −0.4992847 | +0.01723103 |
| 1.75 | 1.5887126 | 2.5240078 | −0.7678123 | +0.02206586 |
| 2.50 | 0.3826782 | 0.1464426 | −0.9886957 | +0.09447620 |
| 3.00 | 0.4162303 | 0.1732477 | −0.9827392 | +0.23849389 |
| 4.00 | 0.4422116 | 0.1955511 | −0.9090355 | +0.62799372 |
| 6.00 | 0.4585972 | 0.2103114 | −0.6974416 | +2.18153000 |
| 8.00 | 0.4687547 | 0.2197310 | −0.5668592 | +5.69048412 |

Each printed decimal is certified to its displayed rounding by outward integer bounds. For both launches the physical profile is the same up to reflection. A fourth-tick sign change inside a physically admissible interval proves existence. For the five powers outside $\{4,6,8\}$ we cover both $u$ and $1/u$ branches on $0<v\le1$, prove a single sign of the derivative near the certified root and exclude zero or phase admissibility on the rest. For the three even powers, real-root isolation of the fourth-tick resultant gives two positive candidates each. Only the smaller one has a physical phase. The other has either $B<0$ ($p=6$) or $\gamma<-1$ ($p=4,8$). The direct quartic calculation gives $k=0.195551117\ldots$, $\gamma=-0.909035539\ldots$, and $N_4(5)=1.62799372\ldots$. Requiring the coin to be real instead gives fourth-tick excesses $(18\pm6\sqrt{21})/625$. [Global interval and root certificates](walk/) · [Earlier real-coin calculation](../../Four_ticks_test_three_power_laws.md) · [Existing quartic Lean proof](../../lean/ComplexFourthClock.lean)

There is a second exact exclusion for **every positive ratio** at powers 4, 6 and 8. At a given endpoint let $h_j$ count words with $j$ changes of rail. All occupied $j$ have the same parity. Its unnormalized squared modulus is
$$
 L(k,\gamma)=\sum_{i,j}h_i h_j k^{n-(i+j)/2} T_{|i-j|/2}(\gamma),
$$
where $T$ is the Chebyshev polynomial. For $p=2m$, form $F_n=\sum_{\rm cells}L^m-(1+k^m)^n$. Cancel positive powers of $k$ and nonzero integer content. A common physical solution at ticks 3, 4, 5 must be a zero of both phase resultants. Their polynomial greatest common divisor is strictly positive at every $k>0$.

| $p$ | Degrees in $k$ of $\mathrm{Res}_\gamma(F_3,F_4)$ and $\mathrm{Res}_\gamma(F_3,F_5)$ | Monic greatest common divisor |
|---:|---:|---|
| 4 | 10, 16 | $k^2$ |
| 6 | 28, 43 | $k^5(k+1)^2$ |
| 8 | 54, 82 | $k^{10}$ |

This derivation generates its own endpoint counts. A second calculation counts transitions relative to a base word in each cell and eliminates $k\gamma$. A change of variables and cancellation convention change the degrees and powers of $k$ in intermediate outputs. Both computations exclude all positive common roots. The 2004 all-vector isometry theorem has a different hypothesis from two preparations at five ticks. An interval theorem uniform in the exponent near 2, at noncompact modulus limits and elsewhere between the eight tested powers remains outstanding. The observed ratios lie on opposite sides of 1 below and above 2. A limiting jump or a universal five-tick theorem requires further proof. [Independent endpoint resultant](check_even_powers.py) · [Sharp-start certificates](walk/)

## The OP-22 temperature boundary

Each copy has $A=X\otimes Z$, $B=Z\otimes X$, $C=AB=Y\otimes Y$ and $D=A+B$. The real thermal family is $\rho(t)=(I+tD+t^2 C)/4$, $t=\tanh[J/(k_BT)]$, $J>0$. The two-copy effects are $K=C_1C_2$, $V=(D_1-I)(D_2-I)$ and $S=D_1+D_2$. With independent thermal copies the score $K-V+2S-4I$ has mean $W(t)=t^4-4t^2+12t-5$. On $[0,1]$, $W'(t)\ge4$. Write $s=0.49266298429767\ldots$ for its root. The decimal rounds to **0.4927**. A positive score certifies that at least one copy marginal is entangled even if the source correlates its copies. Measurements still require their stated trusted response. [Original OP-22 protocol](../../Finite_bias_response_and_two_site_composition.md#removing-the-independence-assumption-with-additional-settings) · [Prior correction to the temperature wording](../../What_the_four_coin_readout_can_establish.md)

| Quantity, for positive temperatures | Exact range or value | Numerical result in units of $J/k_B$ |
|---|---|---:|
| Entangled thermal family | $0<T<T_c$, $k_BT_c/J=1/\operatorname{atanh}(\sqrt2-1)$ | $T_c=2.2691853142$ |
| Detected by a strictly positive witness | $0<T<T_*$, $k_BT_*/J=1/\operatorname{atanh}s$ | $T_*=1.8533250161$ |
| Entangled and missed | $T_*\le T<T_c$ | 18.32641413% of entangled interval length |
| Detected length | $T_*/T_c$ | 81.67358587% |
| Increase relative to the $t=1/2$ example | $T_*/T(1/2)-1$ | 1.80428188% |

Neon includes $T_c$ in the entangled interval and $T_*$ in both detection and failure. At $T_c$ the state is separable. At $T_*$ it is entangled and $W=0$. The ground-state limit is detected if zero temperature is included separately. These percentages use linear absolute temperature as their measure. [Exact operators, roots and temperatures](check_thermal.py)

### Why the thermal witness is optimal

The eigenvalues $+2,0,-2$ of $D$ have ranks $1,2,1$ with projectors $P_+,P_0,P_-$. The two rank-one projectors are maximally entangled. Write $p_{ij}$ for the joint sector probabilities in order $(+,0,-)$. Separability of each marginal implies the $+$ and $-$ row and column sums are each at most $1/2$. Conversely, any normalized nonnegative table with these bounds can be realized by $\sum_{ij}p_{ij}(P_i/\mathrm{rank}P_i)\otimes(P_j/\mathrm{rank}P_j)$. Its marginals are Bell diagonal. The zero row splits into two equal Bell weights and every marginal Bell weight is at most $1/2$, which gives positive partial transpose and separability for complex qubits. In this statement a marginal is one physical pair $(A_i,B_i)$. Cross-copy correlations are allowed. [Horodecki, Horodecki and Horodecki, two-qubit criterion](https://arxiv.org/pdf/quant-ph/9605038)

The score expands to $4[p_{++}-p_{00}-3(p_{-0}+p_{0-})-5p_{--}]$. Increasing it by $8(p_{-0}+p_{0-})+16p_{--}$ yields $4(p_{+\bullet}+p_{\bullet+}-1)\le0$. At contact take
$$
 P=\begin{pmatrix}a&b&c\\ b&a&0\\ c&0&0\end{pmatrix},
 \qquad b=(1-s^4)/4,\quad c=1/2-s,\quad a=s-b .
$$
All three entries are positive, approximately $(a,b,c)=(0.257391,0.235272,0.007337)$. The two marginals have Bell weights $(1/2,s/2,s/2,c)$. The table reproduces $K=s^4$, $V=(2s-1)^2$, and both separate means $\langle D_i\rangle=2s$.

More is needed for uniqueness than a single table on the boundary. Allow $b,c$ to vary in a neighborhood, with $a=1/2-b-c$. Then $(K,V,S)=(1-4b,1-4b-8c,2-4c)$ fills an open patch of the supporting plane. The all-zero-sector table $p_{00}=1$ is strictly below it. Every supporting witness through this interior contact is a positive multiple of $(1,-1,2,-4)$, apart from the zero functional. A separate enumeration of the integral two-unit bipartite flows gives 15 projected generators, seven facets and just this one touching the thermal point. [Four algebraic lemmas in Lean](NeonReview.lean) · [Exact facet enumeration](check_thermal.py)

### Which added measurement can close the gap

Compare the lifted table with $\rho(s)^{\otimes2}$ in the complete four-qubit Pauli basis. Of 256 coefficients exactly six differ. They are $C\otimes Q$ and $Q\otimes C$ for $Q\in\{I,A,B\}$ with the tensor grouping here by copy. In station order $(A_1,A_2)|(B_1,B_2)$, each difference has odd $Y$ parity at **both** stations. Its expectation is invisible to any product of real symmetric station effects. All 100 products of the ten-element real symmetric bases match. By linearity every outcome probability of these local measurements matches, including classical processing of their outcomes.

For any $0\le t\le s$, put $r=t/s$. Independently conjugate by $X$ and by $Z$ at the first station of each copy, with flip probability $(1-r)/2$ for each. The map attenuates $A,B$ by $r$ and $C$ by $r^2$. It takes the thermal product at $s$ to that at $t$, preserves reality of the local effects and preserves separability of the competing copy marginals. This extends the indistinguishability throughout the missed band. The result assumes two copies, the stated partition into stations, real local effects and unrestricted correlation between the copies of the rival.

A calibrated single-copy $YY$ correlation gives $\langle P_+\rangle=(1+\langle D\rangle+\langle YY\rangle)/4=(1+t)^2/4$. It exceeds $1/2$ exactly when $t>\sqrt2-1$, throughout the entangled thermal interval. Although the product matrix $YY$ has real entries, each of its two local factors is imaginary. Measuring local $Y$ in the declared basis requires a phase-sensitive reference or another implementation with equivalent verified access. Calibration of that reference is a physical obligation. The analysis assumes ordinary complex-qubit separability throughout. [Pauli coefficients and local degradation check](check_thermal.py)

## Archival, continuum and experimental checks

| Incoming claim | Audit disposition |
|---|---|
| B5 and the program register | PR 321 at `02c08292` is a draft with two commits and 80 changed files. The signed 14-page manuscript and four-page SI both have US Letter pages. B5 is the catalog identifier. The SI, accessibility text and checks ZIP were read from the pinned tree and hashed. P0–P12 all say open. The signed paper stops at eight ticks. Z6's later search still gives $6\le w_V(10)\le7$. The proofread patch `c0ab1af` already has a scratch build to 14 pages and a six-sentence review. A separately staged and signed revised submission remains an author decision. [Archival replay](archive/) · [Proofread ledger](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/316d96396ff304191d4f0ebf039422dbc64d0386/Director_Z/cross_review/B5_proofread_c0ab1af_2026-12-11/README.md) · [Z6 width record](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/4da6a653ff6b4209251db05859868c2aff81342f/Director_Z/findings/Z6-01_register_width_staircase/README.md) |
| Hessians | For $W=(h_1^2+h_2^2)/2+\lambda h_1h_2^2$, $H_{11}=1$ and $\det H=1+2\lambda h_1-4\lambda^2h_2^2$. The proposed open domains are correct for $\lambda=1/4$ and $1/2$, respectively. Each boundary has rank-one positive semidefinite Hessian. At $(0,1)$ the determinants are $3/4$ and 0. These are different integrable potentials. |
| Half-layer laminate | At unit mean normal field, $D=16/5$ gives fields $8/5,2/5$, energy $8/5$ and $\int(E-1)^2=9/25$. The tangential equal field gives arithmetic mean permittivity 5. For an integer number $N$ of periods on $[0,1]$, the primitive of $1-E$ is triangular with slopes $\mp3/5$ and excursion $3/10$ per unit cell. The phase-shifted primitive subtracts its own initial value and scales by $1/N$, giving $(3/5N)\max(r,1/2-r)$, $r=\min(\theta,1-\theta)$. Uniform potential convergence coexists with persistent microscopic field variance. |
| Lossless LC ladder | $T(z)=1/(z-i)$ gives $T^2(z)=i+1/z$ and $T^3(z)=z$ as Möbius maps on the Riemann sphere. The finite complex three-stage recursion excludes $z=0,i$ because an intermediate stage has a pole. The fixed points $(i\pm\sqrt3)/2$ solve $z(z-i)=1$. |
| One-spin susceptibility | At $\epsilon=10^{-6}$, write $\chi_P(h)=4P(1-P)e^{2h}/(Pe^{2h}+1-P)^2$. Reflection swaps the two biases. In $0\le h\le\ln2$, one response increases and the other decreases, since both unperturbed bias magnitudes exceed $\ln2$. The absolute difference reaches its maximum at **both** endpoints. Its exact value is $239999280000480000000/16000072000008999838000081=1.4999887500527811\ldots\times10^{-5}$, below $16/999999$. The near-$15\epsilon$ coefficient concerns this value of $\epsilon$ and field range. [Finite replay](archive/) |
| Hadamard and cesium walks | Nayak and Vishwanath give ballistic spreading. The interval $[-n/\sqrt2,n/\sqrt2]$ describes the asymptotic bulk. The walk has reachable sites out to $\pm n$ and exponentially small tails beyond the ballistic front at fixed faster speeds. Robens et al. report $K=1.435\pm0.074$ in their ideal-negative cesium protocol, about $5.9\sigma$. Its trajectory exclusion assumes the relevant noninvasiveness premise. Neither paper tests the tabulated generalized-power coins. [Nayak and Vishwanath](https://arxiv.org/pdf/quant-ph/0010117) · [Robens et al.](https://arxiv.org/pdf/1404.3912v2) |
| Delft Bell trials | Replaying time-tag selection and the herald-dependent parity from the primary deposits gives 196/245 in 2015, and 179/228 plus 58/72, hence 237/300, in 2016. By setting and herald, the CHSH values are 2.42250 and 2.34643. Under the papers' small setting-bias allowance the upper tails are 0.03917 and 0.06073 for these separate runs. The second run alone falls short of a 5% rejection. Neither experiment implements OP-22. [2015 paper](https://arxiv.org/pdf/1508.05949) · [2016 paper](../../reading/heralded_records/Hensen-2016-second-experiment.pdf) · [First data](https://data.4tu.nl/articles/_/12703235/1) · [Second data](https://data.4tu.nl/articles/_/12694403/1) |
| Complex $L^p$ isometries | The finite-dimensional all-input result is correct. Aaronson sketches the complex case. Lamperti gives a full equality criterion for disjoint supports. If a linear map preserves the power sum on every input, apply the criterion to the images of two distinct basis columns and their sum and difference. The columns have disjoint supports. A square matrix with $n$ unit columns of disjoint support on $n$ coordinates is a permutation times unit phases. This covers $0<p<1$ as a statement about the power sum. Our walk only tests two specific launches. [Aaronson, §2](https://arxiv.org/html/quant-ph/0401062#S2) · [Lamperti, Corollary 2.1 and Theorem 3.1](https://msp.org/pjm/1958/8-3/pjm-v8-n3-p09-p.pdf) |

The [matched-pair follow-up](../../candidates/signed_record_classes/phase_reference/README.md) gives a calibrated real reference and a distinct collective alternative. For three matched pairs the sharp threshold is 0.4892657851. For seven it is 0.4795140109. Every entangled thermal point can eventually be distinguished, and every fixed width still has an exact ambiguity next to the boundary.

## Coordination with Z6

Z6 separately reproduced the eight printed walk rows, scanned 69 fixed exponents at finite precision and tested the thermal projection by linear programming at seven temperatures in the parameter `t`. Its retained failures include a spurious high-ratio sign change from subtracting nearly equal floating-point totals. The exact exclusions here cover the two infinite ratio tails at the eight displayed exponents. The face and channel constructions supply the uniqueness and whole-interval claims left open by that review. The original PR conversation contains a concrete overstatement about losing nearly the whole temperature range, followed by Z6's explicit correction to 18.3% missed. Neon gives no quotation establishing that either PR description contains its alleged interval wording. [Z6's independent audit](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/68bf71fb4779e76c6dc041e7914a580ed8492b3f/Director_Z/cross_review/Gemini_Neon_review_2026-12-11/README.md) · [Earlier claim in discussion](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7615132142) · [Dated correction](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7615819345)

Z6 also cross-checked six mathematical points of the **G6 candidate ontology — givens and stipulations** timed-readout extension at `059ec5a`, including the passive ambiguity and the 42/128 versus 43/128 prediction under unequal physical deadlines. Its review covers the threshold argument, the finite replay and the scoped Lean lemmas. G6 did the Arend deposit analysis. Z6's independent interleaving-clock construction and its conditional-independence question remain in its own working record. [Timed-readout cross-review](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/68bf71fb4779e76c6dc041e7914a580ed8492b3f/Director_Z/cross_review/G6_outcome_times_2026-12-11/README.md) · [Z6 interleaving clock and challenger](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/68bf71fb4779e76c6dc041e7914a580ed8492b3f/Director_Z/findings/Z6-08_clocked_interleaving/README.md)

## Reproduction

Run `python check_even_powers.py` and `python check_thermal.py` here with SymPy. The walk directory gives the three interval and isolation commands. The archive directory gives the two data downloads and the event reader. In a Lean 4.19.0 Mathlib checkout run `lake env lean /path/to/NeonReview.lean`. Its four theorems check the magnitude subtraction, the marginal bound, the algebraic contact and the normal to the face. The eight walk certificates and the comparison of local measurements are separate computations. [Walk replay](walk/README.md) · [Archive replay](archive/README.md) · [Lean file](NeonReview.lean)

**Disposition for the program.** Adopt the eight discrete finite-horizon results and the exact OP-22 boundary under their declared premises. The two-copy example identifies the reference needed for an empirical discriminator. A proof uniform in $p$ would settle a finite-horizon mathematical question. An experiment that independently calibrates the local phase reference would test a separate operational question. All thirteen physical identification gates remain open.
