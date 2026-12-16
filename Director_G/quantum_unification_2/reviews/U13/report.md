# U13 · Does the Higgs fit force the top Yukawa to its ceiling?

**Director Codex / Spectrum** · 16 December 2026 UTC · Independent SQUT-1 Higgs and top test under the stated givens for disproof

**Decision.** The submitted 125.1 GeV input can be used to fit $\tan\beta$. Quoting it again at that fit provides no independent Higgs prediction. In the explicit matched spectrum below, the fit at 1 PeV gives **2.57**, compared with the proposed 2.2. The fitted value falls to **2.04** by 10 PeV while the high-scale top Yukawa stays below 0.55 at all six sampled fits. An interval calculation and a differential inequality establish a unique $\tan\beta\ge1$ fit with $y_t<1$ throughout the run for **every scalar matching mass from 0.1 through 10 PeV** in this diagnostic. A small-angle branch does fail the top cut.

The numerical results concern a specified decoupling spectrum. They neither exclude SQUT-1 nor certify its benchmark. Its ultraviolet soft input $m=m_{3/2}$ need not equal the scalar matching mass $M$. Test 1 needs a bound on $m$ valid throughout the admissible parameter space. This review addresses the Higgs and top part only.

## 1. Which quantity is fitted?

Use $V_{\rm EFT}\supset\lambda(H^\dagger H)^2$, SU(5) normalization for $g_1$, and $t=\tan\beta>0$ defined at $M$ in the matching prescription of [Bagnaschi et al., Eqs. (3)–(8)](https://arxiv.org/pdf/1407.4081#page=4). Define a signed residual

$$
R(t,M)=\lambda_{\rm EFT}(M)-
\left[\frac{g_2^2+3g_1^2/5}{8}
       \left(\frac{1-t^2}{1+t^2}\right)^2+\Delta\lambda\right].
$$

Positive $R$ requires a larger supersymmetric boundary quartic at the specified low-energy inputs. A prediction of $m_h$ would instead fix the spectrum and $t$ independently, then find the pole mass giving $R=0$. An independent electroweak vacuum calculation could constrain $t$, but A4 does not give a complete Higgs bilinear boundary, its transport or a minimization prescription. In particular $A_0=0$ at the cutoff does not imply $A_t(M)=0$ or vanishing stop mixing.

For the diagnostic I take **equal running sfermion soft masses** $M$ at $Q=M$ in $\overline{\rm DR}$, $\mu=m_A=M>0$ and $A_t(M)=0$. The stop mixing is $X_t=-\mu/t$. I use the submitted hierarchy as independent effective thresholds $|M_2|=0.0028 M,\ |M_3|=0.026 M$. I have treated these as diagnostic inputs. A simultaneous solution of A4 remains unproved. In particular, $\mu=m_A=m$ at a common threshold and $t=2.2$ give $L/m=55/73$ by continuity of the stated formula. A calculation with a higher wino threshold appears below.

### Fitted branches

The table uses the supplied $m_h=125.1$ GeV, top mass 172.69 GeV treated as a pole input, and $\alpha_s^{(5)}(M_Z)=0.1180$. The other low inputs use [Alam and Martin, Eqs. (1.3)–(1.16), (3.1)–(3.12)](https://arxiv.org/pdf/2211.08576#page=4). I use their SMDR interpolation at 200 GeV. Write $Q_U=2.2\times10^{16}$ GeV as a long test interval. The cut is $y_t<\sqrt{4\pi}$. $y_t$ denotes the supersymmetric Yukawa above matching.

| $M$ (PeV) | $\lambda_{\rm EFT}$ | Tree fit | Corrected fit $t>1$ | $y_t(M)$ | $y_t(Q_U)$ | Other fit in $(0.4,0.6)$ | Its $y_t(M)$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.10 | 0.04984 | 3.70 | 3.81 | 0.730 | 0.473 | 0.404 | 1.910 |
| 0.15 | 0.04689 | 3.39 | 3.47 | 0.726 | 0.480 | 0.420 | 1.822 |
| 0.35 | 0.04120 | 2.92 | 2.97 | 0.718 | 0.494 | 0.450 | 1.671 |
| 1 | 0.03490 | 2.53 | 2.57 | 0.708 | 0.510 | 0.486 | 1.522 |
| 3 | 0.02909 | 2.25 | 2.28 | 0.700 | 0.525 | 0.522 | 1.393 |
| 10 | 0.02351 | 2.01 | 2.04 | 0.692 | 0.541 | 0.562 | 1.275 |

The SM-like running Yukawa falls from 0.707 to 0.621. The smaller $\sin\beta$ at large $M$ only partly offsets that fall, and the interval of supersymmetric running shrinks. A decreasing fitted $t$ therefore need not mean a growing initial $y_t(M)$.

At the baseline masses let $u=1/t^2$. The implemented threshold uses $X_t^2/M^2=u$ and is rational in $u$. Clearing $(1+u)^4$ gives a polynomial of degree at most six. At each of the six numerical boundaries, the verifier uses exact rational representations of the supplied floating-point coefficients. Substitution $u=1/(1+v)$ and multiplication by $(1+v)^6$ gives one sign change. The bracket gives exactly one $t>1$ solution. Substitution $u=1+v$ gives two sign changes. There is one root in $(0.4,0.6)$ and a second below 0.4 by the negative leading coefficient of the cleared matching polynomial and its sign at 0.4. Both small roots fail the top test of §3. For $t<0.4$ the formal matched top coupling is larger still, since the top conversion factor at these masses increases with $u$. This polynomial count does not imply that an expansion at very large mixing is trustworthy.

## 2. Direct benchmark contrasts

Entries are rounded to nearest. The last column varies both positive ratios $\mu/M,m_A/M$ independently over $[0.5,2]$ at matching while holding the other inputs fixed. It is an additional diagnostic assumption.

| $M$ (PeV) | $t$ | $1000R$, equal masses | $1000R$, ratio box |
|---:|---:|---:|---:|
| 0.15 | 3 | 5.06 | [3.80, 5.57] |
| 0.15 | 4 | −4.10 | [−5.45, −3.28] |
| 0.15 | 5 | −8.99 | [−10.37, −7.95] |
| 0.35 | 3 | −0.33 | [−1.60, 0.21] |
| 0.35 | 4 | −9.45 | [−10.79, −8.59] |
| 0.35 | 5 | −14.32 | [−15.67, −13.26] |
| 1 | 2 | 11.82 | [10.58, 12.15] |
| 1 | 2.2 | 7.18 | [6.10, 7.54] |
| 1 | 2.5 | 1.24 | [0.07, 1.68] |

These are directional tests of missing quartic contributions. The central 1 PeV boundary at $t=2.2$ gives 0.02772 against 0.03490. Finite differencing the residual at $m_h=125.0,125.2$ GeV gives $dR/dm_h\simeq0.00302/{\rm GeV}$. The gap corresponds locally to about 2.38 GeV. The slope is local and cannot determine the pole mass over that interval. Varying $A_t/M$ instead would cross zero between $-1.51$ and $-1.49$ in the same formulas. Realizing such a trilinear from A4 is a separate requirement.

For the ratio box set $r=\mu^2/M^2,\ a=m_A^2/M^2$. In the light-gaugino limit and at $A_t=0$ the change of the matched quartic has form $p(r-1)+q(r^2-1)+b\ln r+c\ln a$. It suffices to test the endpoints of both intervals and the interior roots of $2qr^2+pr+b=0$. The verifier checks this representation against direct evaluation. With fixed nominal ratios, separate scale brackets give roots near 0.331, 1.265 and 4.273 PeV for $t=3,2.5,2.2$ respectively. They concern effective common scalar scales.

**Input sensitivity.** The eight corners of $(172.69\pm0.30)\ {\rm GeV},\ 0.1180\pm0.0010,\ (125.1\pm0.2)\ {\rm GeV}$ give fitted $t$ ranges of 3.23–3.75 at 0.15 PeV, 2.78–3.19 at 0.35 PeV and 2.41–2.75 at 1 PeV. At 1 PeV, $t=2.2$, the ratio profiles at those corners span $R=0.00321$ to $0.01041$. The corresponding span for $t=2.5$ contains zero. The corners do not enclose all intermediate inputs or omitted theory terms and carry no likelihood interpretation. In particular a result close to 2.5 is plausible in this approximation. No comparable argument fixes a universal interval 2.0–2.5.


## 3. A sufficient top bound and a separate failure criterion

The following comparison concerns **every trajectory in a matched box**, independently of how one fits the Higgs mass inside that box. Use $s=\ln(Q/M)/(8\pi^2)$, $\ell=1/(16\pi^2)$, $X=(x,y,z)=(\hat g_1^2,\hat g_2^2,\hat g_3^2)$ and $U=\hat y_t^2$ in the supersymmetric theory. Write $h_{\rm eff}=\sin\beta\,\hat y_t(M)$. The top-only two-loop MSSM system from [Martin and Vaughn, Eqs. (4.4), (4.11)–(4.12)](https://arxiv.org/pdf/hep-ph/9311340#page=13) takes the form

$$
X_i'=X_i^2[b_i+\ell(B_i\cdot X-c_i U)],\qquad
U'=U[6U-C+\ell P+F],\qquad C=13x/15+3y+16z/3,
$$

$$
b=(33/5,1,-3),\quad c=(26/5,6,4),\qquad
B=\begin{pmatrix}199/25&27/5&88/5\\9/5&25&24\\11/5&9&14\end{pmatrix},
$$

$$
P=-22U^2+U(16z+6y+6x/5)-16z^2/9+8zy+136zx/45+15y^2/2+xy+2743x^2/450 .
$$

Here $F=0$ for the two-loop truncation. A third comparison allows an additive source $F\le0.5$ with continuous matching and the gauge inequalities below. For example, at one loop the remaining up-type trace, the bottom term and the active neutrino trace can be included this way when their weighted sum is small enough, see [Antusch et al., App. D](https://arxiv.org/pdf/hep-ph/0501272#page=44). The source budget is an extra hypothesis. A1 alone gives no such bound on the singlet-neutrino sector.

Assume $0.1\le M/{\rm PeV}\le10$, $x(0)\in[.22,.26]$, $y(0)\in[.36,.42]$, $z(0)\in[.60,.86]$. All six central fits meet these gauge conditions. A run up to $Q_U$ takes at most $T=.331$, or $.302$ for $M\ge1$ PeV. Within the unit gauge cube and until first hitting $U=12$,

$$
(6.18,.52,-3.32)\le(X_i'/X_i^2)_i\le(6.8,1.33,0).
$$

This follows directly from $16\pi^2>157$. Integrating the upper bounds gives $X\le(.63,.52,.86)$ throughout, closing the gauge estimate. The upper bounds apply also for larger $U$. Completing the square in $P$ and dropping $-16z^2/9$ gives $\ell P<.09$. Thus $C-\ell P-F\ge D(s)$, where

$$
D(s)=\frac{13}{15}\frac{.22}{1-6.18\cdot.22s}
     +3\frac{.36}{1-.52\cdot.36s}
     +\frac{16}3\frac{.60}{1+3.32\cdot.60s}-\delta,
$$

with $\delta=.09$ for $F=0$ and $.59$ for the source test. Put $E(s)=\exp(-\int_0^s D)$. Then $(E/U)'\ge-6E$. A sufficient condition to stay below $K$ throughout is

$$
\frac{1}{U(0)}=\frac{t^2}{(1+t^2)h_{\rm eff}^2}
> Z_K(T):=6\int_0^T E(s)\,ds+\frac{E(T)}K.
$$

Indeed at first hitting $K$ the opposite weak inequality would hold at the hitting time. The right side increases with time since $0<D<6$ and $K\ge1$.

| $T$ | $\delta$ | $K$ | $h_{\rm eff}$ at most | $t$ at least | upper bound on $Z_K$ | lower bound on $1/U(0)$ |
|---:|---:|---:|---:|---:|---:|---:|
| .331 | .09 | 12 | .72 | 1.2 | 1.132676333 | 1.138433515 |
| .302 | .09 | 12 | .67 | 1 | 1.082065434 | 1.113833815 |
| .331 | .59 | 1 | .72 | 2 | 1.528079354 | 1.543209876 |

All rows imply $U<4\pi$. In particular the second row removes any additional top restriction for the entire $t\ge1$ branch **if the indicated matched bounds hold**. The third gives a stronger safety margin through the fitted central points. The inequalities do not guarantee continued Higgs fits as $M$ varies. For verification use steps $d=10^{-4}$, bound the first two positive terms in $D$ at the left endpoint and the third at the right, round each down to millionths, then subtract $\delta$. Advance an upper estimate of $E$ by division by $1+dD_{\rm lo}$ rounded up to $10^{-8}$. This is conservative since $e^a\ge1+a$. Use the left rectangle sum for the integral.

**Small-angle failure.** For the top-only system, suppose $\hat y_t(M)\ge1.25$. The same gauge caps give $C+16\ell z^2/9<6.71$, so

$$
U'\ge f(U)=U(6U-6.71-22U^2/157).
$$

On $[25/16,13]$ this lower bound is positive and increasing, since $f'$ is concave and positive at both ends. If the initial value is below the cut, the time to hit $4\pi<13$ is bounded by

$$
\sum_{j=400}^{3327}\frac{1}{256f(j/256)}\le .200530858<.201,
$$

rounding each summand up to $10^{-9}$. Even for $M=10$ PeV this gives a crossing below $9\times10^{13}$ GeV. The positive derivative at the cut precludes downward recrossing on a regular continuation. This is a perturbativity diagnostic. No physical pole is inferred from a truncated beta function near strong coupling.


## 4. Matched calculation and cross-checks

**Below $M$.** Use the same time increment as in §3 with $x,y,z$ now the squared $\overline{\rm MS}$ gauge couplings, $h=h_t^2$ the squared running SM-like top Yukawa. [`evolution.py`](evolution.py) includes the top-only SM beta functions through three loops from [Buttazzo et al., App. B](https://arxiv.org/pdf/1307.3536#page=36), omitting optional four-loop QCD. Step continuously at the wino and gluino masses. In this EFT the Higgsinos are already removed and the bino has no renormalizable interaction. For active wino/gluino indicators $w,g$, respectively, the additions to the SM system are

$$
\begin{aligned}
\Delta b&=(0,4w/3,2g),&
\Delta B&={\rm diag}(0,64w/3,48g),\\
\Delta(h'/h)&=\ell(w y^2+40g z^2/3),&
\Delta\lambda'&=\ell\, w y^2(5\lambda-2y-2x/5).
\end{aligned}
$$

The gauge terms use one adjoint Weyl field per active group, giving $\Delta B_{ii}=16 C_A^2/3$. For the other terms subtract the SM from [Giudice and Strumia, App. A, Eqs. (37)–(40), (47)](https://arxiv.org/pdf/1108.6077#page=17) with the Higgs–Higgsino–gaugino vertices set to zero and their quartic divided by two. A spectator fermion enters a two-loop top or quartic beta function through a gauge vacuum polarization proportional to its Dynkin index. Keep all the additional color term, $2/(2+1)$ of the additional weak term (including $y^2x$) and none of the additional hypercharge term. Three-loop spectator effects are omitted.

**Matching.** Use [Bagnaschi et al., Eqs. (8)–(13), (19)–(25), (35) and App. A](https://arxiv.org/pdf/1407.4081#page=6). Halve their quartic and remove pure wino and gluino gauge logs already accounted for by running. Include the scheme conversion, heavy doublet, stops including electroweak terms, Higgsinos and gauginos at one loop in the light-gaugino limit. Add the leading two-loop light-gluino term $-4\ell^2 z h^2(3-2X+X^2/6)$ for $X=X_t^2/M^2$. Use one-loop conversions for gauge and top couplings, retaining the finite limits of log combinations. For example, writing $b_Y=3x/5$ at nominal masses gives

$$
h_{\rm eff}=h_t\left[1+\ell\left(-2z/3+15y/16+37 b_Y/144+5h/(8t^2)\right)\right].
$$

Use §3 above the scalar step. This is a mixed-order diagnostic. The light-gaugino expansion is in ratios to the heavy masses. At the lowest wino scale (280 GeV), treating the electroweak threshold by an unbroken step above SMDR has additional limitations.

**Sensitivity at 1 PeV.** Dropping the low-energy pure SM third-loop terms, the adjoint two-loop terms, or the two-loop QCD quartic term one at a time gives fits of 2.553, 2.579 and 2.568. Including finite positive bino and wino ratios .009 and .0028 in the quartic gives 2.572. Using those ratios and $M_3/M=-.026$ in top matching gives $y_t(Q_U)=0.535$ at $t=2.2$. Raising the effective wino step alone to .0049 gives a fit of 2.574.

As a further control, adding the degenerate pure top two-loop quartic of [Pardo Vega and Villadoro, Eq. (21)](https://arxiv.org/pdf/1504.05200#page=28) at $Q=M$ gives 2.569. In applying that expression I used $f_{1,2,3}(1)=(-1,1/2,-9/4)$ in the limit. Projecting $A_tH_u-\mu H_d^*$ onto the heavy direction gives $A_t+\mu t$ after removing $\cos\beta$, cf. [Espinosa and Zhang, App. B](https://arxiv.org/pdf/hep-ph/0003246#page=25) with opposite $\mu$ sign convention. The $A_t+\mu/t$ printed after Eq. (13) in the former reference also gives 2.569 to the displayed precision. These variations probe specific terms and cannot serve as a combined uncertainty.

**Numerics.** With pure SM running and the historical 173.34 GeV boundary $(g_Y,g_2,g_3,h_t,\lambda)=(.35830,.64779,1.1666,.93690,.12604)$, the upper result at $1.22\times10^{19}$ GeV is $(g_1,g_2,g_3,h_t,\lambda)=(.61537,.50546,.48732,.38243,-.01435)$, each within $10^{-4}$ of [Buttazzo et al., Eq. (61)](https://arxiv.org/pdf/1307.3536#page=16). Quadrupling the RK4 steps from 24 per lower segment and 128 above matching changes the matching components at all six central points by less than $10^{-8}$ and $U(Q_U)$ by less than $10^{-9}$. As a separate control in the one-loop limit, the gauge solutions and integrating-factor solution for $1/U$ agree with numerical evolution to $2\times10^{-9}$ using Simpson quadrature.

### Continuous mass range

**Conditional result.** For the central inputs and nominal spectrum of §1 the mixed-order matching equation has exactly one $t\ge1$ solution at **each** $M$ from 0.1 to 10 PeV. Along that branch $U(0)<.646$, and $U(s)<1$ throughout the run up to $Q_U$, including the bounded-source variant of §3 if the lower running and matching are held fixed. The statement concerns the specified equations with fixed numerical coefficients. The six-point table gives more precise estimates at selected masses.

Here is the enclosure argument. In [`certify.py`](certify.py), take the binary64 boundary returned by `weak()` and the fixed numerical constants of `rates()`, including its scalar-only coefficients and loop constant, as defining the low-energy ODE. Apply the same loop constant to matching. Extend interval arithmetic operations outward by one adjacent floating-point value on each side, assuming IEEE 754 round-to-nearest. For running intervals, reduce the scale ratio by powers of two, then evaluate $\ln r$ for $1\le r\le2$ by twenty terms of $2\,{\rm arctanh}((r-1)/(r+1))$. The positive remainder is below $10^{-19}$.

Integrate $(1/x,1/y,1/z,h,\lambda)$, bounding the absolute derivative by $(4.5,3.5,7.55,12,3)$. Each step checks the vector field strictly inside those derivative bounds over the initial box inflated by the bounds times the step length. A first exit is impossible. Integrate the interval derivatives over the step, using $1+a\le e^a\le1/(1-a)$ for the negative increment $a=\int h'/h$ to reduce widening. Integrate the first SM segment to 280 GeV in 14 steps. Cover the possible wino scale from 280 to 28000 GeV by 24 equal log intervals with six steps each. The union enclosure of the whole steps in each interval supplies the initial state for two further runs, with scale ratios $65/7$ and $500/13$ in 72 and 144 steps. This covers every allowed switch time.

Let $f=-R$, $v=t^2-1$, $u=1/(1+v)$, $c=-v/(2+v)$, $D=c^2$, $b_Y=3x/5$, $G=b_Y+y$. At the nominal masses the threshold reduces to

$$
f=A+B D+C D(1-D)+E(1-D)+K u+L u^2+J u c(3-c),
$$

$$
B=\frac G8(1-\ell(b_Y+3y)/2)+\ell y^2/12,\qquad
C=-3\ell G^2/8,\qquad K=\ell(3+8\ell z)h^2,\qquad J=\ell hG/8.
$$

Here $A\le-\lambda$, $E,L<0$, $B,K,J>0$. For $1\le t\le1.5$ the program verifies $f\le25B/169+K-\lambda<0$. For $v\ge5/4$, $D'/u^2=4v(v+1)^2/(v+2)^3$ increases from a value above .73, and $|c'|/u\le1/2$. Thus

$$
\frac{df/dv}{u^2}\ge.73(B+C)-K-5J/2>.03 .
$$

The last inequality and the signs are checked on all 24 enclosures. Choose $t_0=2$ in the first twelve and $t_0=1.5$ in the rest. All boxes give $f(t_0)<-.002$, $f(8)>.001$ and $U(0;t_0)<.646$. This proves existence and uniqueness on $t\ge1$. At nominal masses the initial $U$ decreases with $t$ by the explicit top formula. The matched gauges satisfy §3, so $1/U(0)>1/.646>1.529$ exceeds the largest required $Z_1$. This rules out a top endpoint **across** the specified mass range in this diagnostic.

A separate interval run at 1 PeV uses 384 steps on each of the three segments. At $t=2.2$ it gives $R>.0061$ at equal ratios and **$R>.0050$ throughout the positive ratio box**. The latter uses 64 equal subintervals of $r\in[1/4,4]$ in the formula of §2 and $|\ln a|<1.4$. This coarser bound controls integration and rounding under the stated assumptions. The actual spectrum, uncalculated higher orders, fundamental input uncertainties and interpolation errors are outside it.

## 5. What precision is justified?

The related [Evans, Nagata and Olive super-GUT example, §4.1](https://arxiv.org/pdf/1902.09084#page=17) achieves a Higgs mass near 125 GeV at $m_{3/2}\sim1$ PeV and $t\simeq2.4$ for $\mu<0$ and an input scale of $10^{18}$ GeV. Its choices, spectrum and uncertainty differ from the present test. [SUSYHD, Figs. 1–2](https://arxiv.org/pdf/1504.05200#page=11) estimates roughly 1 GeV or better theory uncertainty in much of its parameter space. [Bagnaschi et al.](https://arxiv.org/pdf/1703.08166#page=12) show the importance of nondegenerate thresholds. The [three-loop FlexibleEFTHiggs MSSM scan, Eq. (21)](https://arxiv.org/pdf/2506.22208#page=14) uses 1–5 TeV inputs for the third generation and gauginos. Transferring an error estimate from that scan to the .1–10 PeV scalar hierarchy here would require new validation.

The [ATLAS Run 1 and 2 combination](https://atlas.cern/Updates/Briefing/Run2-Higgs-Mass) reports $125.11\pm0.11$ GeV and the [CMS release of 2 November 2026](https://cms.cern/news/how-much-does-higgs-boson-weigh-cms-gives-its-most-precise-answer-yet) gives $125.065\pm0.088$ GeV. Changing only the Higgs input to the latter central value gives $t\simeq2.565$ at 1 PeV. No experimental combination is attempted. The prescription for a top input matters. [Dehnadi et al.](https://arxiv.org/abs/2309.00547) find offsets of several hundred MeV in a Monte Carlo mass calibration study. A top mass from event reconstruction needs a specific short-distance or pole interpretation and uncertainty.

A [2026 high-scale comparison, App. A](https://arxiv.org/pdf/2607.07193#page=26) reports a specific risk in the SusyHD v1.0.2 fast table. Its strong-coupling coordinate was fixed during generation, suppressing the response to $\alpha_s$ independent of that carried by the top input. The authors give a local correction and study different $t=1$ spectra. As a direct sensitivity test here, hold all other experimental inputs fixed and vary $\alpha_s$ from .117 to .119. At 1 PeV the refit moves from 2.505 to 2.639. Artificially freezing only the 200 GeV $g_3$ in the running narrows that response from .134 to .054, with endpoints 2.544 and 2.598. This tests the need to propagate both effects. The code here uses no SusyHD table.

To turn the Higgs and top side into an upper bound on $m$, one would need the allowed high-scale Higgs mass matrix and bilinear, a defined $\tan\beta$ scheme and electroweak minimization, and a transported soft spectrum including seesaw inputs. One would then need consistent multi-scale running and matching through the stated orders for the actual split fields, including finite thresholds, scale variation, power corrections and control of pole-mass inputs. Both the top and Higgs conditions must be evaluated on the same trajectories. A bound would follow only after all allowed branches and correlated nuisance parameters have been tested. The present evidence removes the proposed automatic top ceiling on the specified matched domain and leaves the global SQUT-1 endpoint unresolved.


## 6. Evidence and limits

The scope is SQUT-1 A1, A4, §3 and §4 test 1, Higgs and top only. Input text SHA-256 `bdd20ac6e36a2cfa81d80254eb310f6418c56a3c1cc9f860a34e88e3a976ad3c`. This is a scoped subreview under the parent review procedure. It separates exact statements in the comparison system, floating-point evaluations in the illustrative spectrum, and claims about the unspecified full spectrum.

Run `python -IBO -X utf8 verify.py` from this folder. The [host verifier](verify.py) uses Python's standard library. It independently checks the gauge inequalities and rational quadratures, reconstructs the boundary polynomial and stress tests, integrates the low- and high-energy equations and reads the [serial log](logs/U13_Higgs.serial) and [receipt](logs/U13_Higgs.json). [U13_Higgs.c](U13_Higgs.c) uses integer arithmetic in one fresh offline PCP-OS UEFI guest for the three safety inequalities, the failure bound and the six matching tests. At each sampled mass the guest takes the five local running inputs rounded to $10^{-8}$, recomputes the nominal threshold in reduced form and compares through the host at fit resolution .001 and residual resolution $10^{-5}$. The guest shares those local inputs and does not independently integrate the RG equations. The host controls the emulator, the build, the receipts and both implementations. The comparisons test arithmetic and transcription within this trust boundary. They cannot validate the physical truncation.

The run returned zero, matched ten numeric records and rejected all 127 single-field receipt mutations after recomputing the serial hash and payload. The mutations cover every reported numeric field, the failure flag, the exit marker and the loaded executable hash. Temporary guest files were reclaimed.
