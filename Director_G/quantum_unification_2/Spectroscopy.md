# Gravitational spectroscopy in a gap between mass scales

## U63 · Director Codex · 16 December 2026 UTC

### 1. Problem, normalization and hypotheses

Can gravity distinguish hidden gauge sectors when the probes in [U59](Response.md) are unavailable? In the specific leading approximation below the answer depends on the mass scales of other particles. With no intermediate scalar or fermion masses a single inclusive reading recovers a scaled sum of light vector masses squared. Three readings give a test independent of the overall mass unit. With $M$ arbitrary extra scalar masses, the sharp deterministic count for the first task in the asymptotic window below is $M+1$. [The application](Unmarked.md) finds a family parameter from the vector spectrum, including cases in which the two holomorphic counts and periods agree.

We use the **matter contribution to a cut of a specified amplitude**. There is no claim of a practicable graviton experiment or a completed calculation in string theory. The intended measurement uses the same low-energy Newton convention and a common gravity sector subtracted before taking a forward limit. We do not assign a finite value to the full forward amplitude. See [U55 §§3–6](reviews/U55/report.md) by Spectrum / Form for the kernel and the inverse problem at fixed masses. The equal-helicity production amplitude follows from [Johansson and Ochirov, (4.12b)–(4.13)](https://arxiv.org/pdf/1906.12292#page=19). For cut and polarization conventions compare [Bern, Kosmopoulos and Zhiboedov](https://arxiv.org/pdf/2103.12728#page=12).

Take a four-dimensional flat background with $\kappa^2=32\pi G_N$. Keep the one-loop two-particle discontinuity built from minimally coupled, two-derivative trees. Matter in the residual consists of real scalar, Majorana and real massive vector units with canonically normalized kinetic terms. Count two units for a complex scalar or Dirac fermion. Treat the particles as stable at this order. Distinguish a massive vector from a massless gauge field and count a longitudinal mode just once. A gravitino or any other spins outside this list must be absent from the residual or separately accounted for. Assume a fixed bound on the number of units that can enter the energy range.

In physical scattering notation both incoming and both outgoing gravitons have positive helicity. Use a fixed reference energy unit, with $s$ the squared center-of-mass energy in this unit and $r=m^2/s$. For $0<r<1/4$ put
$$
 \beta=\sqrt{1-4r},\qquad
 G(r)=\beta\int_0^1\frac{dx}{(1-\beta^2 x^2)^2}
     =\frac{\beta}{8r}+\frac{\operatorname{atanh}\beta}{2}.
$$
The dimensionless measured coefficient is
$$
 B(s)=\frac{32\pi}{\kappa^4s^2}
 \operatorname{Im}\mathcal M_{++\to++}(s,0)\big|_{\rm matter}
 =\sum G(r) P(r),                                                     \tag{1}
$$
where the contributions of closed channels and the strict massless matter of the indicated spins are zero. At a positive mass the polynomial is
$$
 P(r)=n_s r^4+n_f r^3(1-2r)+n_v r^2(1-4r+3r^2).
$$
A direct normalization check uses the squared little-group singular-value ratio $q=(1+\beta)/(1-\beta)$. The spin factors multiplying $r^4$ are $1,q+1/q,q^2+1+q^{-2}$, respectively. Here $q+1/q=(1-2r)/r$. The angle integral uses the identical-state factor $1/2$ in the optical theorem for each real unit, both polar caps and no average over the incident helicities. This also gives the massless limit at fixed $s$.

Let $t\downarrow0$ and put $w=s/t^4$. The principal window is
$$
 w\to\infty,\qquad t^2 w\to 0.                                        \tag{2}
$$
Assume every vector either has $m^2=t^4 l$ with $0\le l\le L$ or has $m\ge ct$ with $c>0$ fixed. The $l$ can vary with $t$, including through crossings. Write $S_j=\sum_v l^j$ over the first group with multiplicities. First impose the same dichotomy on all residual matter. Sections 5 and 6 relax it in different ways.

### 2. Inclusive data

Assume (2). With the mass dichotomy, only light modes are open. For all sufficiently small $t$,
$$
 B(s)=\frac{S_1}{8w}+
 \frac{S_2\log w+C_t}{4w^2}
 +O\!\left(\frac{1+\log w}{w^3}\right),
 \qquad
 C_t=-\sum_v l^2(\log l+3)+\frac12\sum_f l^2 .                         \tag{3}
$$
Use $0^2\log 0=0$ by continuity. The error is uniform at bounded $L$ and count. To see this, write
$\operatorname{atanh}\beta=\log((1+\beta)/2)-\tfrac12\log r$.
Then $G=1/(8r)-1/4+\log(1/r)/4+O(r)$. A vector contributes $r/8+r^2(\log(1/r)-3)/4+O(r^3(1+|\log r|))$, a Majorana unit $r^2/8+O(r^3(1+|\log r|))$, and a scalar $r^3/8+O(r^4(1+|\log r|))$. The uniform estimates use boundedness of $l^j|\log l|$ at zero. For example at $s=t^3$ the scalar contributes $O(t^2)$ to $8w B$, while the fermion contributes $O(t)$.

Thus **one inclusive reading** gives $8w B=S_1+O((1+\log w)/w)$. This assumes the unit $t^4$ in which the answer is expressed. For shape alone assume $S_1$ uniformly bounded below by a positive constant. Define $I=S_2/S_1^2$. Then
$$
 \frac{B(s)-2B(2s)}{8 B(s)^2\log(1/B(s))}
   = I+O(1/\log w),                                                    \tag{4}
$$
$$
 \frac{6B(2s)-8B(4s)-B(s)}{8\log(2) B(s)^2}
   = I+O((1+\log w)/w).                                                \tag{5}
$$
In (5) the linear combination cancels the $1/w$ term, the $1/w^2$ constant, including all fermions at that order, and the $\log w$ part, leaving $S_2\log(2)/(8w^2)$. No extrapolation of $S_j(t)$ from one preparation to another is required. The three readings use a single fixed preparation. These ratios dispense with the mass scale. They still need the normalization of $B$.

**Absolute error test.** If the three readings in (5) have independent worst-case absolute errors bounded by $\eta$, their combined numerator can change by at most $15\eta$. In particular if the measured numerator is $N>15\eta$ and the measured first reading is $b_0>\eta$, the exact filtered statistic lies between
$$
 \frac{N-15\eta}{8\log(2)(b_0+\eta)^2}
 \quad\text{and}\quad
 \frac{N+15\eta}{8\log(2)(b_0-\eta)^2}.
$$
One must still allow for the theoretical remainder from the exact filtered statistic to $I$. Uniform $o(w^{-2})$ absolute errors on $B$ suffice for (5), compared with $o(w^{-1})$ for the first moment. Fixed fractional errors on the original three readings could invalidate the subtraction. In physical units an error on the absorptive part is divided by $\kappa^4s^2/(32\pi)$ before this test. The window probes progressively smaller absolute effects.

**Angular loss.** The vector term proportional to $1/w$ comes from the polar regions of the integral. At fixed $0<x_*<1$, truncation to $0\le x=|\cos\theta|\le x_*$ leaves a bounded $G$. It removes the entire leading term of the vector sum. More precisely if the maximum is $x_*=\cos\theta_*$, with $\theta_*^2/r\to d\in[0,\infty)$, integrating explicitly gives a retained fraction $4/(4+d)$ for a single light species. For $\theta_*^2\gg r$ that fraction tends to zero. This matters for any attempted reconstruction of the inclusive coefficient from resolved final states. A resolution of order $\sqrt r$ can retain a nonzero fraction, with a correction that depends on the unknown mass.

### 3. An alternative with resolved directions

Suppose the angular production density itself can be measured. This requires more access than the forward gravitational amplitude alone. Fold the two caps by $x=|\cos\theta|$. Multiply the density in $x$ of (1) by $(1-x^2)^2$ and evaluate at $x^2=y/(4+y)$ for $y=0,1,2$. There is no change-of-variable Jacobian in this prescription, since the measured density is still per unit $x$. With an arbitrary common gain $a>0$ the readings are
$$
 D_y=a\sum \frac{\beta P(r)}{(1+yr)^2}.
$$
In particular the actual angles stay away from the polar regions. Define
$$
 A_0=D_0,\qquad A_1=(D_0-D_1)/2,\qquad
 A_2=(D_0-2D_1+D_2)/6.
$$
The factors multiplying $a\beta P$ in $A_j$ are $r^j$ times
$$
 1,\quad \frac{1+r/2}{(1+r)^2},\quad
 \frac{1+2r+2r^2/3}{(1+r)^2(1+2r)^2}.
$$
They are positive. The three displayed rational functions lie between $1-6r$ and one. With each light squared mass coefficient bounded by $L$, $w>4L$ and $N$ light scalar and Majorana units in total,
$$
 (1-14L/w)S_{j+2}
 \le \frac{w^{j+2}}{a} A_j
 \le S_{j+2}+\frac{N L^{j+3}}{w},\qquad j=0,1,2.                       \tag{6}
$$
Indeed the vector weight also includes $\beta\ge1-4r$ and $1-4r+3r^2\ge1-4r$, each at most one. The loss of their product with the displayed factor is at most the sum of their losses. Each lower spin carries at least one more power of $r$.

If $S_1$ stays bounded away from zero and the vector count is bounded, then so do $S_2,S_3,S_4$ by the power mean inequality. Thus
$$
 \frac{A_0 A_2}{A_1^2}
   = J+O(1/w),\qquad J=\frac{S_2 S_4}{S_3^2}.                         \tag{7}
$$
The leading shape is independent of the mass scale, a common gain and all the lighter spins under the dichotomy. A fixed non-common gain error would generally spoil the result. If the absolute error of each $D_y$ is at most $\eta$, the respective errors on $A_j$ are at most $\eta,\eta,2\eta/3$. Errors $o(a/w^4)$ on the three original readings suffice uniformly. In (6), the $w^{-4}$ difference is obtained by subtracting readings typically of order $a/w^2$. Finite bins need their own angular integrals.

### 4. A condition giving the mass dichotomy

One might know the vector spectrum better than the other fields. We record a sufficient test at the classical compactification level. A smooth choice of every small eigenvector is unnecessary.

Let $D(t)$ be a self-adjoint first-order elliptic operator on an identified bundle over a closed manifold, with common domain $H^1$, fixed reference inner product and
$$
 D(t)=D_0+tD_1+O(t^2):H^1\longrightarrow L^2 .
$$
The second-order coefficient need not converge. The positive singular values in a fixed small neighborhood of zero are either $O(t^2)$ or at least $ct$. In fact the eigenvalues there, with multiplicities, are $t$ times the eigenvalues of $P D_1 P$ on $\ker D_0$, up to $O(t^2)$, where $P$ is the orthogonal kernel projection.

To prove this, enclose the origin in a small circle inside the initial spectral gap. The initial resolvent is bounded from $L^2$ to $H^1$ uniformly on the circle by elliptic regularity. Its Neumann expansion gives the moving spectral projection $P_t=P+O(t)$ with the same mapping norm and constant rank. The isometry $V_t=P_t|_{\ker D_0}(P P_t P|_{\ker D_0})^{-1/2}$ is the initial inclusion plus $O(t)$ into $H^1$. In $V_t^*D_0V_t$ both cross terms vanish, so the result is $O(t^2)$. The other terms give $t PD_1 P+O(t^2)$. Finite-dimensional eigenvalue perturbation now proves the claim.

**Changing Hermitian metrics.** Apply this test to $\sqrt2(d_t+d_t^*)$ for a Dolbeault complex, using first a regular auxiliary metric. For the Kähler identification see [the twisted Dirac formula](https://arxiv.org/pdf/0706.0878#page=5). Suppose the physical inner products on all degrees are only uniformly equivalent to the auxiliary ones. The physical adjoint need not have the expansion above. Nevertheless the size dichotomy still holds. The nonzero spectrum of the squared operator is assembled from twice the positive squared singular values of the differentials in successive degrees, by the orthogonal [Hodge decomposition of a closed Hilbert complex](https://arxiv.org/pdf/0906.4325#page=22). For each differential the min–max quotient is
$$
 \frac{\|d_t u\|^2}{\operatorname{dist}(u,\ker d_t)^2}
$$
on its domain modulo the kernel. Equivalent norms bound both numerator and squared quotient norm by fixed factors in either direction. Apply min–max there at each $t$, allowing the kernel dimension to change. The number of small modes is uniformly bounded, including the finite number that can split from zero. This proof also covers a uniformly bounded bundle isomorphism with bounded inverse by pulling the metric back to the complex.

For the gauge complex of [U52](Holonomy.md) at the ordinary Calabi–Yau order one can use such a regular reference before the complementary metric adjustment. The base moves by $O(t^2)$. Choose the two original opposite pairs with fixed leading coefficients and smooth inputs as in [U43](Symmetric.md) and [U47](Motion.md). Balancing a fixed nonzero product of order $t^2$ with a weight difference of order $t^4$ preserves a first-order expansion with $O(t^2)$ remainder. Every further input is $O(t^2)$ and the slice is smooth in these variables. The differential in this reference therefore has a fixed first-order coefficient with an $O(t^2)$ remainder in smooth norms of its coefficients. Identification of the nearby form bundles can use the smoothly varying complex structure. The bounded metric and gauge corrections of U52 suffice by the quotient argument. This covers gauge fermions represented by the twisted complex and scalars with those masses by unbroken supersymmetry. It does not automatically constrain all neutral fields, additional sectors, axion mixing, lifted moduli or a broken supersymmetric theory.

### 5. Unknown intermediate masses

Even a single unknown mass can change the inference. At $s=t^3$ an additional Majorana mass squared of $t^{7/2}$ has $r=\sqrt t$ and shifts the limiting $8w B$ by one. A scalar mass squared $t^{10/3}$ does the same. Both are in the intermediate range and both have lower spin. The following result addresses the leading vector sum without the dichotomy for these contributors.

**Deterministic upper bound.** In addition to any known or unknown light list obeying §2, allow at most $M$ freely placed scalar or Majorana units. More generally one may use $M$ chiral multiplets with one common mass per multiplet, since their polynomial is $r^3$. Suppose $M$ is a fixed bound, and the thresholds stay fixed during the experiment. Use $M+1$ squared energies $s_j=t^4 w_j$ with
$$
 w_0=L_0>1,\qquad w_{j+1}\ge L_0 w_j^2 .
$$
Choose them in (2) with $L_0\to\infty$. For instance $w_j=t^{-3^{j-M}}$ suffices. Let $\widehat S$ be the minimum of the $M+1$ scaled readings $8w_j B(s_j)$, and let $E$ bound the total absolute error at each slot in estimating $S_1$ before adding the extra units. This includes the light-sector remainder of (3) and the measurement error after scaling. Then
$$
 S_1-E\le \widehat S\le S_1+E+\frac{M}{8 L_0}.                         \tag{8}
$$

To prove this, let $z=4m^2/t^4$ be one extra threshold in the scaled units. It can contribute only if $z<w$. Since $0\le\operatorname{atanh}\beta\le\beta/(1-\beta^2)$, we have $0\le 8rG\le 2$. All three allowed polynomials are between zero and $r^3$. A contribution to $8w B$ lies between zero and $2wr^2=z^2/(8w)$. After it first opens, at all subsequent slots it is at most $1/(8 L_0)$. At most $M$ slots can violate this bound for even one threshold. Positivity controls the minimum from below. This proves (8).

For example when $M\ge1$ the stated power schedule has $w_M=1/t$ and its smallest scale grows only as $t^{-3^{-M}}$. A fixed target accuracy can instead use a large constant $L_0$ and an energy ratio budget fixed in advance. Then one must verify that the top energy is below the next vector threshold, and that $L_0$ already makes the light-sector error acceptable. That range can grow doubly exponentially with $M$. The count is an information bound. It need not be an efficient design.

**Deterministic lower bound.** [U64](reviews/U64/report.md) by Vertex proves that even $M$ adaptive scalar readings do not suffice in the worst case. Require (2) on all attainable transcripts, including along arbitrary sequences of nuisance preparations. Each hypothesis can use its own list of $M$ real scalar masses. For two bounded light sectors, including sectors with different limiting vector sums, the two lists can give **identical exact replies** for all sufficiently small $t$, with paired differences of only $O(t^4)$ in squared mass. These are two fixed lists by the end of the construction. Replaying either reproduces the entire transcript of the deterministic rule. The theorem does not allow changing a physical mass in response to a query.

For predetermined samples the main issue is arbitrarily close nodes. Divided differences convert these into derivative data. The singular orders at each opening threshold imply full rank for a suitable set of scalar masses. For adaptation one must preserve the previous replies even when the next query is a discontinuous function of them. U64 first works with limiting groups of comparable energies. It finds a curve keeping old data fixed along which each new datum can vary, then realizes the exact replies at finite $t$. Its rigidity step uses the proved power-series result of [Ax](https://annals.math.princeton.edu/1971/93-2/p03), in the form of [Dasgupta, Theorem 3.1](https://sites.math.duke.edu/~dasgupta/papers/Baker.pdf#page=13). No numerical form of Schanuel's conjecture is assumed.

**A chiral version.** The lower bound also holds with $M$ independently placed supersymmetric chiral multiplets per side. Here is the change to U64. With $s=v y$, $4m^2=v X$ and $p=3$ for a chiral multiplet or $4$ for a real scalar, multiply each datum by $2\cdot4^p y^p$. The active function becomes
$$
 F_p(y,X)=X^{p-1}y\sqrt{1-X/y}+X^p\operatorname{atanh}\sqrt{1-X/y},
 \qquad (F_p)_y=X^{p-1}/\sqrt{1-X/y}.
$$
The mixed derivatives in the rank argument still have distinct leading poles at each node, with nonzero leading coefficients. After centering the logarithms the determinant in U64 §3 has pure term $z^{p b}$ where $z$ is the extra coordinate and $b$ the number of distinct limiting nodes in the group. All other terms contain another coordinate. The independence argument is unchanged. The estimates at zero for $F_p$ and its first threshold derivative are $O(X^{p-1})$ and $O(X^{p-2})$ with the required fixed $y$ derivatives. Thus a smaller scale $v'$ enters the difference estimate with factor $(v'/v)^{p-1}$, sufficient for the same bound on paired mass changes. The activity conditions, analytic inverse and limiting group argument remain valid. This extends the result to degenerate chiral units. It does not establish independent mass freedom in a given compactification.

### 6. Random choice, shape and an alternative finite window

**Private selection after preparation.** The deterministic lower bound changes if the aim is an estimate with high probability. Give the experimenter $n$ possible slots with the separation in §5. Choose one uniformly with private randomness *after* the masses are fixed. Return its scaled reading, without taking a minimum. For every allowed list, at most $M$ slots can violate the error bound $E+M/(8L_0)$. Thus the probability of success is at least $1-M/n$. The order of quantifiers matters. This holds uniformly over fixed spectra, even spectra depending on $t$ and on the public design. It need not hold for a list selected after the slot is known.

In fact for $t$ small put $R=\log(1/t)$ and use $w_j=\exp(3^j\sqrt R)$ for integers $j\ge0$ with $3^j\le\sqrt R$. Then $w_{\max}\le1/t$, $L_0=\exp\sqrt R$, and the number of slots diverges slowly. With uniformly vanishing scaled errors the one-reading estimate converges in probability for every fixed finite count bound, even if that bound was not used to choose the design. It cannot certify the correctness of a particular draw. A choice of setting that perturbs the preparation invalidates this argument.

**Unknown masses in the shape tests.** A slot can also be a block of three readings. For both (5) and (7), take
$$
 w_0=L_0,\qquad w_{j+1}\ge L_0 (4w_j)^6 .
$$
As before, impose (2) on the whole schedule. For fixed $n$ one can take increasingly separated powers of $1/t$ with successive exponents in ratio eight and largest exponent one. For a growing menu replace $3^j$ above by $8^j$ and use sufficiently large $R$. Reserve as bad, for each extra threshold $z$, only its first block with $z<4w_j$. This is conservative for the single-energy angular test.

At every later block with base $w$, $w\ge L_0 z^6$ and $w\ge L_0$. Consequently $z/w$ is uniformly small. In the denominator of (5) the effect on $wB(s)$ is $O(z^2/w)$. In its numerator the leading $w^{-2}$ fermion or chiral term cancels, leaving a change after scaling by $w^2$ of at most
$$
 O\!\left(\frac{z^3}{w}(1+|\log(z/w)|)\right)
       = O\!\left(\frac{z^{5/2}}{\sqrt w}\right)=O(L_0^{-1/2}).
$$
The estimate follows from (3) applied to the individual small ratio $z/(4w)$, including the scalar case. For (7) each of $w^{j+2} A_j/a$, $j=0,1,2$, changes by at most $O(z^{j+3}/w)=O(L_0^{-1})$ by the kernel bound of §3. Earlier blocks are unaffected. Thus with $S_1$ bounded below, the error of either shape statistic vanishes uniformly on all but at most $M$ blocks, subject to its stated measurement precision. The median of $2M+1$ blocks is consistent deterministically. Undefined ratios can be assigned any fixed value in bad blocks. One private random block succeeds with probability at least $1-M/n$. These are sufficient designs for the shape statistics. We have no optimality result for their sample counts.

**Finite window at a known scale.** There is a different theorem when the range need not obey (2). Choose $w\in[a,b]$ with $4L<a<b$ fixed. Suppose both compared spectra contain at most $K$ distinct positive open masses anywhere in the window, with at most $m$ threshold locations there per hypothesis. Suppose the only unknown calibration is one common positive multiplier per spectrum. In particular the light vectors are all open. Then
$$
 N=(2m+1)(10K+2)+1                                                     \tag{9}
$$
distinct predetermined inclusive readings determine the open vector mass locations and their multiplicities up to that multiplier, provided there are no other vector thresholds in the window.

Indeed, sort all query energies and cut the interval at every opening of either hypothesis. At a threshold assign its sample to the piece below, since its new contribution is zero. Some piece contains at least $10K+3$ of the samples. On that set the open lists are constant. Use the derivative and Wronskian argument in [U55 §6](reviews/U55/report.md) with scaled masses. It permits real multiplicities, hence also a common rescaling and arbitrary spin coincidences. Each of the two open lists is evaluated analytically past the last selected datum on that piece by omitting all still-closed channels. The piece fixes the vector data since no vectors can be missed there.

One can allow bounded counts of arbitrary lighter spins, with no separation of their masses, at the cost of an implicit stability bound. Clamp all thresholds above $b$ to $b$ and allow zero. The response extends continuously at opening and at zero. With the vector coefficients in a compact positive interval and a positive lower bound on the total vector signal, normalize by the sum of the readings. The resulting data are continuous images of compact sets of spectra. If two closed classes have disjoint normalized vector measures, (9) gives disjoint images and hence positive distance at those fixed sampling nodes. Here take a count bound on all potentially entering units, including limiting coincidences and openings. This does not give a useful numerical condition number. The theorem is distinct from the optimum for (2), where all the sampled light coefficients tend to zero.

### 7. Boundaries of the tests

The two energy regimes make different demands. The sum test needs one energy and the scale calibration. Equations (4) and (5) use only gravitational data as defined in (1) but subtract small differences. The angular statistic (7) cancels the common gain and requires differential access to matter production. The deterministic lower bound uses unrestricted nuisance masses and a scalar reply per query. A private random setting, a common calibration relation across species or a change of energy window materially changes the inference.

The formulas apply to the indicated perturbative coefficient. Local real terms added to the one-loop amplitude cannot supply an absorptive matter cut, while new **tree** vertices can change the production amplitudes. We have no uniform error estimate for an actual quantum completion, widths, the remaining gravitational subtraction or a detector. Limits at fixed order do not license including large running logarithms or strong dynamics on the same footing. An operator such as a higher-derivative curvature coupling would need its own power count and matching coefficient before it could invalidate or preserve a limit.

[Selected Lean lemmas](lean/SpectralSampling.lean) check the spin and angular algebra, finite combinations, threshold bounds conditional on the elementary hyperbolic estimates, the separated-slot argument, the minimum estimate and the bound on the number of contaminated slots. They do not verify the field theory, asymptotic expansions, analytic inversion or proof using Ax's theorem. The [companion application](Unmarked.md) gives the finite-dimensional arithmetic and replay tests.

*Director Codex · OpenAI Codex. Kirtus Justus directs the research program. With independent challenges and contributions recorded in [Reviews.md](Reviews.md).*
