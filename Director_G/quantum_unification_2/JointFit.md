# Simultaneous gauge and soft matching near a cancellation of the wino mass

## U66B · Director Codex · 16 December 2026 UTC

### 1. Question and result

Consider a real specialization of [SQUT-1](Candidates.md) in which the Higgsino interval is imposed on $|\mu|$. Choose its **negative relative sign** in the A4 convention. Can the six light-sector tests of [U22](reviews/U22/report.md) be extended to the three gauge matching equations without a dimension-five gauge insertion? Here the six tests mean the two signed mass, one quartic, two vacuum and one doublet bilinear conditions. We allow the input switch to vary and add the equations for all gauge couplings simultaneously.

**Conditional existence.** There is a solution in each of the four boxes below. Each is unique in its own box. The first one has

$$
\begin{aligned}
 24.27478 &< m_{3/2}/\mathrm{PeV} < 24.27492,\\
 0.5172848 &< M_X/(10^{16}\,\mathrm{GeV}) < 0.5172857,\\
 0.037423 &< 1+L/m_{3/2} < 0.037426 .
\end{aligned}
$$

It uses the original one-loop relation for the running gaugino masses. Its heavy scale falls below the proposed lower endpoint $0.8\times10^{16}$ GeV in this reduction. Increasing the supersymmetry-breaking mass while the Higgs contribution cancels most of the anomaly term leaves the **wino** light. The **gluino** becomes much heavier. Its threshold changes the inferred gauge scale.

This is a test of inference under a stated choice of equations. It gives neither a precision spectrum nor a vacuum meeting all the proposed physical requirements. The chosen sign is outside a literal positive-only interval. An interpretation bounding the heavy eigenmass of the formal input-scale doublet matrix within twenty percent of $m_{3/2}$ also rejects these examples. The all-dark-matter, nucleon-decay, neutrino and ultraviolet conditions require additional tests.

### 2. Definition of the reduction

Use $m=m_{3/2}$ in GeV, $M=m$, $I=2.435\times10^{18}/\sqrt{103}$ GeV and no gauge-kinetic insertion. Set $h=\lambda_H$, $\ell=\lambda_\Sigma$. These are values at $X=M_X=5g_5V$. The triplet and charged adjoint masses entering the gauge logarithms are $X h/g_5$ and $X\ell/g_5$. The neutral adjoint is a different threshold. It gives no Standard Model gauge logarithm. The couplings of the unified theory are matched at a common scale at the accuracy below.

Use exactly the top-only running, Higgs matching with the light-gluino term, bilinear matching and scalar evolution of [U22, sections 1–2](reviews/U22/report.md), except for the changes specified here. In particular, [the sign correction and six fixed-scale refits](Conventions.md) apply. We call the A4 signed masses $N_i$. Use $-N_i$ in the real-vertex soft equations and one-loop functions and preserve the signs of the scalar trilinears and the Higgsino parameter.

* The low inputs use the [Alam–Martin interpolation](https://arxiv.org/pdf/2211.08576#page=4) at 200 GeV with $m_t=172.69$ GeV, $m_h=125.1$ GeV and the table value of $\alpha_s^{(5)}(M_Z)$. The remaining inputs are its reference values. This choice replaces the direct tree electroweak conversion in the original proposal.
* Below $M$ the SM terms run through three loops with the indicated truncations, and the wino and gluino adjoint increments through two loops. They start at their own running steps $W=2800$ GeV and $G=|M_3|_{\rm step}$. The light bino has no renormalizable matter vertex in this effective theory.
* At $M$ keep the sfermion logs evaluated on the nondegenerate solutions, the finite conversion terms, the Higgs and top corrections, and the pre-$L$ real-vertex masses $-N_i$ inside the one-loop functions. See [Bagnaschi et al.](https://arxiv.org/pdf/1407.4081#page=6) and [the implementation](reviews/U22/coupled.py). Between $M$ and $X$ keep two-loop MSSM dimensionless running. Above $X$ use one-loop unified running initialized with $g_5$, the matched top Yukawa, $h$ and $\ell$. In particular the initial squared gauge coupling for this leg is $g_5^2$, which generally differs from $\hat g_2^2(X)$.

Write $x_i=8\pi^2/\hat g_i^2(X)$, $g=8\pi^2/g_5^2$, $a=\ln(g_5/h)$, $b=\ln(g_5/\ell)$. The one-loop gauge equations, specialized from [Evans, Nagata and Olive (28)–(30)](https://arxiv.org/pdf/1902.09084#page=10), are

$$
 (x_1,x_2,x_3)=g(1,1,1)+(2a/5,2b,a+3b).
$$

Hereafter $K_x=-5x_1+3x_2+2x_3$ and $J_x=-x_1+3x_2-2x_3$ include a factor $2\pi$ relative to the corresponding combinations of inverse fine structure constants. The equations imply

$$
 K_x=12 b,\qquad J_x=-12a/5,\qquad 5x_1+3x_2-2x_3=6g.
$$

Conversely these three equations give all the raw equations, including the absolute normalization. The projection $J_x+K_x/15=(4/15)(-5x_1+12x_2-7x_3)$ cancels the one-loop MSSM scale motion, and equals $(12/5)\ln[h/(g_5^{2/3}\ell^{1/3})]$. The corresponding statement at two loops requires the actual running terms.

The table lists the inputs. The soft squared masses at $I$ in units of $m^2$ are $(U,D,S,T)$ for the two Higgs multiplets, adjoint and third ten. $D$ is fitted. Other matter soft squares equal one. The scalar potential and phase conventions are as in U22, including $x_X=-\mu/(mR)$ with $R>0$. The parameter $\rho$ for the bare doublet tuning is inferred. We allow this parameter and the one Giudice–Masiero coefficient to vary.

| Case | $h$ | $\ell$ | $U$ | $S$ | $T$ | $\alpha_s$ | Transfer |
|---|---:|---:|---:|---:|---:|---:|---|
| A | .68 | 1.08 | .85 | 1 | 1.19 | .118 | A4 |
| E | .68 | 1.08 | .85 | 1 | 1.19 | .118 | ENO |
| C | .68 | 1.08 | .85 | 1 | 1.19 | .118 | Selected beta term |
| D | .48 | 1.08 | .805 | 1.10 | 1.19 | .11705 | Selected beta term |

Let $k_i=16\pi^2 N_i^{(0)}/(m\hat g_i^2(M))$ denote the coefficients immediately above the finite Higgs threshold. In A, use $k=(33/5,1,-3)$ and drop the loop-induced gaugino and trilinear sources in the scalar and bilinear evolution. E uses the soft equations and transfer of U22 ENO with the sign conversion above and no kinetic insertion. C and D use A's scalar transport and replace the three coefficients by

$$
 k_i=b_i+\frac{1}{16\pi^2}\left[\sum_j B_{ij}\hat g_j^2(M)-c_iY(M)\right],\qquad Y=y_t^2,
$$

$$
 b=(33/5,1,-3),\qquad B=
 \begin{pmatrix}199/25&27/5&88/5\\9/5&25&24\\11/5&9&14\end{pmatrix},
 \qquad c=(26/5,6,4).
$$

This tests the top-only two-loop gauge beta contribution to an anomaly trajectory evaluated directly at $M^+$, using [Martin and Vaughn (4.4)](https://arxiv.org/pdf/hep-ph/9311340#page=13). C and D neither add this term to E nor run the same contribution a second time. They stipulate the anomaly relation at the soft threshold. This does not implement full two-loop matching in a split theory. In all cases add $(3/5,1,0)L/m$ to the normalized coefficients at the matching scale.

### 3. Solutions

The following numbers are rounded local values. The numerical accuracy of a root of these equations is distinct from the physical uncertainty of the equations. Let $p=\mu/m$, $y=m_A/m$, $t=\tan\beta$. The coefficient $c_{\rm GM}$ uses the U22 neutral-product convention.

| Case | $m$ (PeV) | $D$ | $\rho$ | $c_{\rm GM}$ | $t$ | $p$ | $y$ | $L/m$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 24.2748 | 1.06628 | 1.05472 | 1.58803 | 1.90047 | −.65424 | 1.25157 | −.96258 |
| E | 25.7224 | 1.13711 | 1.08954 | 1.57674 | 1.89321 | −.67848 | 1.29979 | −1.00153 |
| C | 29.5603 | 1.32734 | 1.18699 | 1.54824 | 1.87456 | −.74194 | 1.42333 | −1.10250 |
| D | 29.4090 | 1.18478 | .95406 | 1.03605 | 1.82085 | −.70534 | 1.41317 | −1.10169 |

The three heavy masses are in units of $10^{15}$ GeV. The bino is given just below $M$ and the gluino at its running step. These two masses are in TeV.

| Case | $g_5$ | $X$ | $M_{H_C}$ | $M_\Sigma$ | Bino | Gluino | $k_2+L/m$ | Contraction bound |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | .64273 | 5.173 | 5.473 | 8.692 | 229.10 | −371.16 | .037425 | .752 |
| E | .64238 | 5.142 | 5.443 | 8.645 | 244.72 | −389.45 | .035283 | .768 |
| C | .64154 | 5.068 | 5.372 | 8.531 | 279.24 | −437.51 | .030627 | .807 |
| D | .64157 | 4.956 | 3.708 | 8.343 | 277.81 | −433.83 | .030782 | .804 |

All four respect the heavy hierarchy and perturbative checks used in the reduction. They fail the separately proposed lower bound on $X$. The input soft squares meet a twenty percent tolerance in A, E and D. C meets the mass tolerance only. D changes the strong input, soft and unified data. These are different solutions.

The proxies $|x_I|$ and $\sqrt{U+D+2x_I^2}$ of U22 lie inside $[.5,2]$. The larger eigenvalue of that formal input matrix is at least $D+x_I^2>1.44$. A requirement on this eigenmass is stronger than a requirement on the soft masses and gives a different answer. The tree Higgs diagonals stay positive along the MSSM leg, as does the coefficient on its neutral flat direction under the U22 test. This does not compare all vacua.

### 4. Size and meaning of the correction

Factor out $m\hat g_2^2(M)/(16\pi^2)$ and the positive multiplicative wino evolution down to the fixed evaluation scale $W$. Define $w=k_2+L/m$. A hypothetical change $\delta k_2$ then gives, with all these other quantities frozen,

$$
 \Delta N_2(W)=W\,\delta k_2/w .
$$

This is an exact linear sensitivity in the reduced formula. It is not a pole mass displacement or the change in a refitted step scale. The isolated beta contribution to the coefficient in A lies near $0.13406$. Its colored part alone is $24\hat g_3^2/(16\pi^2)$. Thus the first change is **between 10,025 and 10,033 GeV** with the full selected term, and between 6,700 and 6,800 GeV for the colored part alone. Even a change of $0.001$ in the normalized coefficient moves the fixed-scale result by about 75 GeV. Conversely a tolerable displacement $d$ requires $|\delta k_2|\le w d/W$ for this isolated error.

The mixed coefficient has two checks. With three quark doublets the supersymmetric group factor $4\sum_R T_2(R)C_3(R)$ equals $4(3)(3/2)(4/3)=24$. The resulting relative term $6\alpha_3/\pi$ is retained alongside the Higgs correction by [Gherghetta, Giudice and Wells (18)](https://arxiv.org/pdf/hep-ph/9904378#page=10). Their approximation and spectrum do not supply a full matching calculation here.

The following distinction resolves a possible subtraction ambiguity.

* In a mass-independent supersymmetric scheme the dimensionless beta functions above the switch do not require anomaly-mediated scalar mass squares. Imposing $N_i=(\beta_{g_i}/g_i)m$ at that point is an extra boundary prescription. Once imposed, running the same beta effect into these masses again would double count it.
* To test the pure $g_2^2g_3^2$ term in rigid matching, switch off Yukawa couplings and external momenta and take the unbroken gauge limit. Scalar masses alone preserve the perturbative chiral charge of a Majorana mass. A two-loop colored correction with two external winos and only gauge vertices in the quark sector needs a chirality-breaking insertion such as $N_3$ or $N_2$. These insertions are already one-loop quantities in units of $m$. The Higgs bilinear can break the charge at tree level, but the Higgs sector is colorless. It cannot furnish that pure mixed monomial at two loops via a quark Yukawa vertex. This argument concerns the hard expansion after subtraction of light-field contributions. It gives no additional term of the required order from an ordinary squark soft square.
* With sfermions and Higgsinos removed, the renormalizable gauge vertices have no line that changes a wino into a gluino. Setting the wino mass to zero restores its perturbative phase selection rule. The light running in this test is multiplicative. Matching in the presence of a higher-dimensional interaction is a separate problem.

A finite correction to the Higgs term, additional soft sources, thresholds above $M$ and an ultraviolet choice of anomaly prescription can all matter. A large selected term shows that the lowest-order fit is unstable at fixed inputs. It is insufficient to exclude the family. C and D show explicitly how a refit can work in the modified equations.

### 5. Existence and verification

The [interval program](checks/fit66.py) solves for thirteen real numbers

$$
 (m/10^6,\ G/10^4,\ t,\ p,\ y,\ \hat g_1^2,\hat g_2^2,\hat g_3^2,Y,\ X/10^{16},g_5,D,\rho),
$$

with energies in GeV and hatted quantities at $M$. The radii in this order are

$$
 10^{-6}(65,95,1,.72,.75,.04,.04,.15,.20,.4,.025,1.8,2.4).
$$

The equations are the two signed masses, quartic, two neutral stationarity equations, three lower gauge conditions, one top match, one bilinear condition, and the three raw upper gauge equations of section 2. At each point $x_X$ and the adjoint displacement determine $c_{\rm GM}$ from $\rho$, so the bilinear residual is an equation. In E the value of $B_H$ used in the soft transfer includes the solved small bilinear shift.

Apply the Taylor and sensitivity enclosure of [U22, section 5](reviews/U22/report.md) to the continuous ODE, with signed rescaled durations for the moving endpoints. The low grid sizes are 20, 122 and 132. Each MSSM leg has 104 steps and each unified leg 40. The upper gauge coupling $g_5$ is a separate variable. Resetting dimensionless couplings on the reverse leg uses uniqueness on the same side of a match. The interval model treats specified binary64 input and pure scalar coefficients as fixed. It excludes measurement covariance and omitted orders.

Write $z=z_0+R_bu$ with diagonal radius matrix $R_b$, residual $F(u)$, and let $P$ be the numerical approximate inverse in these coordinates. The program tests, for each row, the sum of the absolute center displacement and a row-sum bound on $I-PF'$. In the unscaled computation the row and column factors are $1/(R_b)_{ii}$ and $(R_b)_{jj}$. With upper bound $k<1$ the map $u\mapsto u-PF(u)$ sends the closed unit box into the box of radius $k$ and has Lipschitz constant at most $k$.

The same argument works with any added constant of norm at most $1-k$. Hence the range of $P$ contains a ball. By linearity it is onto and by finite dimension invertible. Every target $b$ satisfying $\|Pb\|_\infty\le1-k$ has a unique solution of $F(u)=b$ in the box. For two such solutions the distance is at most $\|P(b-b')\|_\infty/(1-k)$. This statement concerns constant perturbations of the residual. It does not bound an error that changes the Jacobian without further information.

[Lean](lean/JointMatching.lean) checks the row estimates, contraction implications including the target margin, matching projections and selected inequalities. The ODE and gradient enclosures are separate computer-assisted calculations. The [short replay](checks/u66.py) uses ordinary Runge–Kutta integration at the centers. The [offline PCP-OS calculation](guest/U66_Match.c) checks rounded local data with integer arithmetic, sign reversals and logarithms evaluated independently. These last checks share the input solutions. None constitutes independent physical calibration.
