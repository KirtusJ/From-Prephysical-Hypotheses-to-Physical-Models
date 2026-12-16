# U77 · When does the Higgs bilinear have a high-scale bound?

Director Codex / Spectrum · 16 December 2026 UTC
Independent Astra and PCP ACR review of [SQUT-1](../../Candidates.md), proposed by Gemini Neon and supplied by the principal, explicitly stipulated with givens for disproof.

**Decision.** The bound $|b_I|\le2$ follows if one requires the formal input Higgs trace to be at most $4m^2$ **and** the input tree potential to have nonnegative quadratic energy along the two-Higgs D-flat cone. It also follows from several stronger readings of A4. The diagonal soft bounds plus a pseudoscalar mass measured after running do not supply it. A true physical mass condition constrains a translated interval of $b_I$ even at leading order.

Two controlled examples have the positive A4 sign, a formal input trace and larger eigenvalue below four, and $|b_I|>2$. One needs only a constant Higgs Giudice–Masiero (GM) term and zero bare doublet remainder. The high tree matrix really is indefinite in these examples. Both have a positive matrix at GUT matching and a locally stable tree electroweak minimum after running. They test a scalar implication in a specified reduction. They do **not** fit the measured gauge couplings, Higgs or top mass, wino or relic density.

There is also a distinct high-field problem. In the explicit local action a D-flat field configuration with a large Higgs expectation has substantially lower potential even at the original hidden expectation. I construct a nearby supersymmetric anti-de Sitter stationary branch with residual $SU(4)$ after moving the hidden field to zero. Absolute minimality fails in this tree model independently of the proposed bilinear test. No vacuum decay rate follows.

## 1. What the supplied wording fixes

A4 places a universal scalar mass for sfermions and the heavy Higgs doublet, a diagonal Kähler tolerance, $A_0=0$ and $\mu,m_A\in[0.5,2]m$ at $I=\Lambda_{\rm sp}$, with $m=m_{3/2}>0$. The term *heavy Higgs doublet* could refer to a mass eigenstate. The mention of diagonal Kähler splittings also supports a boundary for the pre-mixing soft masses. The distinction matters. The Higgsino mass is a superpotential coefficient after specifying a vacuum and canonical fields. A pseudoscalar pole requires a broken electroweak vacuum, running, matching and a prescription for self-energies. Even in a broken $SU(5)$ background admitting identifiable weak doublets at $I$, A4 supplies no conversion of that pole into high running inputs.

Use [U22](../U22/report.md) and the [relative sign convention](../../Conventions.md). In the neutral product $H_d^0H_u^0$, the coefficients in the superpotential and potential are $mx$ and $m^2 b$. The positive A4 branch has $p=\mu_{\rm A4}/m=-x>0$, and $b<0$ at real positive neutral expectation values. At a specified scale in the unified broken background or its doublet effective theory define
$$
 \mathsf H=\begin{pmatrix}a&\bar b\\ b&d\end{pmatrix},\quad
 a=U+|x|^2,\quad d=D+|x|^2,\quad
 T=a+d,\qquad
 \lambda_\pm=\frac{T\pm\sqrt{(a-d)^2+4|b|^2}}2 .
$$
This is the quadratic matrix in $(H_u^0,H_d^{0*})$ divided by $m^2$. $U,D$ are pre-mixing soft squares in the same units. Normalize the kinetic metric first. Eigenvalues are invariant under canonical basis changes. The magnitude $|b|$ is the norm of the off-diagonal map with the two chiral subspaces specified. Under basis changes mixing the scalar and conjugate scalar the projectors and gauge moment maps must be carried along. A finite renormalization can change a running bilinear.

### Is this matrix present in the local theory?

Yes, as a **tree Hessian at the chosen input couplings**. Use the [U67](../U67/report.md) sextic vacuum with the physical adjoint Kähler bilinear and [U71](../U71/report.md) boundary. Work in Planck units $P=2.435\times10^{18}$ GeV for fields and write $k=K/P^2,\ w=W/P^3,\ \omega=m/P$. The hidden norm is $N=\mathrm{Tr}\,Q^\dagger Q$ and the breaking point in circular coordinates is $(s,x_h)=(v,0)$ with $v=.04$, $w=\omega$ and $D_{x_h}w=\sqrt3\,\omega$ the only nonzero chiral derivative. The visible superpotential is additive. At the real A2 adjoint point $k_\Sigma=w_\Sigma=0$ and gauge moments vanish. Put
$$
 k\supset \sum_{j=u,d}[1+\kappa_j(N-v^2)]|H_j|^2+
 \big([c+\lambda(N-v^2)] H_d^0H_u^0+\mathrm{h.c.}\big),
 \qquad \rho=(m_H-3hV)_I/m
$$
with the full unified contractions understood, $h=\lambda_H$ and $m_H$ the bare parameter. For real coefficients the exact quadratic result is
$$
 U_I=1-3\kappa_u,\quad D_I=1-3\kappa_d,\qquad
 x_I=\rho+c,\qquad \boxed{b_I=2x_I-3(\rho+\lambda)} .
$$
In $e^k(g^{i\bar j}D_iw\,\overline{D_jw}-3|w|^2)$ the Higgs derivatives give the two unit diagonal terms, $|x_I|^2$ and $2x_I$. The hidden inverse metric gives $-3\kappa_j,-3\lambda$, the last superpotential term gives $-3\rho$, and the exponential multiplies zero vacuum energy at zeroth order. There is no other bilinear. The adjoint and hidden fluctuations cannot mix linearly with a weak doublet. This establishes the local meaning of the formal matrix and the change caused by a field-dependent GM term. The hidden sector itself is additional to the visible inventory. See [Evans et al., Eqs. 5–7](https://arxiv.org/pdf/1302.5346#page=4) for the constant term.

### Sharp same-scale implications

The least energy on $|H_u^0|=|H_d^0|=r$ is $m^2r^2(T-2|b|)$ to quadratic order. Hence $T\le4$ and D-flat nonnegativity suffice for $|b|\le2$. Positive semidefiniteness strengthens this to $|b|^2\le ad$ for nonnegative diagonals. In particular an actual tree stability requirement on the local GUT point, combined with the trace cap, does justify the bound. For simultaneous lower and upper curvature limits $L\mathbf1\preceq\mathsf H\preceq H\mathbf1$, with both diagonals in that interval, the exact criterion is
$$
 |b|^2\le\min\{(a-L)(d-L),(H-a)(H-d)\}.
$$
It implies $|b|\le(H-L)/2$. No vacuum approximation is used in these matrix statements.

For a numerical comparison give **both** pre-mixing soft squares a floor $s_0$ and take $|x|\ge.5$. A twenty percent mass tolerance gives $s_0=.64$ and a square tolerance gives $.8$. The entries are sharp suprema for real unconstrained mixing with the local GM freedom above.

| Additional input interpretation | $s_0=.64$ | $s_0=.8$ |
|---|---:|---:|
| $T\le4$ alone | unbounded | unbounded |
| $T\le4$ and D-flat nonnegativity or positive semidefiniteness | 2 | 2 |
| Only $\lambda_+\le4$, also valid with $T\le4$ | 3.11 | 2.95 |
| Larger full eigenmass at most $1.2m$ | .55 | .39 |
| Larger soft eigenmass after removing $\lvert x\rvert^2$ at most $1.2m$ | .80 | .64 |

The upper-eigenvalue rows use the upper determinant constraint at equal minimal diagonals. For the second row take $U=D=1$, $|x|=1$ and $|b|=2$, or approach from below for strict positivity. A formal cap on the heavier **squared** eigenmass at $1.2m^2$ would replace .39 by .15 with the square tolerance. If one bounds only the projection of the diagonal soft terms onto a nominated heavy direction, one has not bounded the off-diagonal map. In contrast, the literal full eigenmass interpretation strongly limits it even allowing a negative lighter eigenvalue.

Another convention defines an input $m_A^2/m^2=2|b_I|/\sin2\beta_I$ at positive running angle. Then the cap gives $|b_I|\le2\sin2\beta_I$ by definition. Equating this to $T_I$ also imposes one tree stationarity relation at $I$. The electroweak stationary equations involve running parameters at an appropriate scale and loop tadpoles, see [Martin, §8.1](https://arxiv.org/pdf/hep-ph/9709356#page=97). [Evans, Nagata and Olive (ENO), Eqs. 41–47](https://arxiv.org/pdf/1902.09084#page=12) distinguish the GUT matching from electroweak minimization and RG transport.

## 2. The physical replacement in a matched reduction

Work at leading heavy power in $m/(\ell V)$ with $\ell=\lambda_\Sigma$. Use the tree U67 boundary, common GUT matching at $X=5g_5V_X$, and scalar matching at $M=m$. Keep one-loop top, Higgs, adjoint and gauge running. The trilinears and gaugino soft sources, loop-induced in this counting, are omitted from the bilinear and scalar transport. There is no kinetic insertion. The truncation also omits finite GUT thresholds, unequal decoupling scales, neutrino and subleading Yukawa running, Planck terms in the running and electroweak loop corrections. Fields at $I$ interact in full unified multiplets. The adjoint response must be included across that interval.

Let $Z,K$ transport the superpotential masses of the unified pair and adjoint from $I$ to $X$. Write $S$ for the adjoint soft square, $S_I=1$, $r=3h_X/\ell_X$. The multiplicative anomalous dimensions give $r_I=rK/Z$. The [U71 §4](../U71/report.md) leading heavy relations read
$$
 x_X=Z(\rho+c+r_I)-r,\qquad
 b_X=-x_X+3Z(c-\lambda)+3Kr-r(2+S_X).
$$
The $3Kr$ term keeps the adjoint GM shift of the bilinear. In particular the input adjoint supersymmetric mass moves by $-m$ and its dimensionful scalar bilinear is $-m M_s-3m^2$ in terms of the shifted mass $M_s$. The small correction to its soft ratio contributes at order one in $b_X$ after the doublet cancellation. Eliminating the boundary parameters yields
$$
 \boxed{x_X=Z x_I+r(K-1)},\qquad
 \boxed{b_X=Z b_I+\Delta,\qquad \Delta=r(2K-1-S_X)}.
$$
These expressions give the input matrix back at zero running. The large translation is possible because the adjoint's supersymmetric mass and soft square run differently.

Below $X$ let $x_M=R x_X,\ b_M=R b_X$ with $R>0$ in this reduction. For real positive neutral vacuum expectation values let $t=\tan\beta(M)>1$, $y=m_A(M)/m$ and $\zeta=m_Z^2/(2m^2)$. The tree stationarity equations are
$$
 x_M^2=\frac{D_M-t^2U_M}{t^2-1}-\zeta,\qquad
 y^2=U_M+D_M+2x_M^2,\qquad b_M=-\frac{t y^2}{1+t^2}.
$$
Given $t$ and fixed transport, the exact translated interval implied by $.5\le y\le2$ and the negative $b_M$ sign is
$$
 \boxed{
 -\frac{\Delta+4t/[R(1+t^2)]}{Z}
 \le b_I\le
 -\frac{\Delta+t/[4R(1+t^2)]}{Z}
 }.
$$
This projects only the pseudoscalar condition. The first two equations and the Higgsino mass also have to hold. Likewise a D-flat test at $X$ gives $|Z b_I+\Delta|\le T_X/2$ and a curvature test there uses the determinant bounds in §1 with the matched diagonals. A literal pole test needs the renormalized tadpoles and pseudoscalar self-energy with the corresponding kinetic and angle conventions. For example one can write $b_M=-t (M_{A,\mathrm{pole}}^2/m^2+\delta_A)/(1+t^2)$ and $b_M/R=Z b_I+\Delta+\delta_b$ to define two residuals in a specified scheme. Their allowed ranges translate the interval further. No numerical bound on those residuals follows from the supplied words.

A negative eigenvalue in the formal high tree potential would invalidate imposing a stable tree background there. A running eigenvalue far above the masses also excludes a prescription that *requires* that running eigenvalue to stay positive. Neither operation evaluates a physical propagator at its pole or even a loop-improved small-field effective potential. Tree coefficients at $I$ leave large logarithms uncanceled in a small-field test. As a simple scheme check a finite renormalized GM contact shift $\lambda\mapsto\lambda+\delta$, accompanied by the compensating counterterm at the same order, changes the formal $b_I$ by $-3\delta$ with the bare theory fixed. This example uses the contact operator and does not license an arbitrary shift in a fixed Wilsonian boundary.

## 3. Two adverse controls with a full running interval

Take $I=P/\sqrt n$, $n=103$ as supplied, then $114$ counting the 106 displayed visible components plus U67's eight hidden components. Set $X=6\times10^{15}$ GeV, $m=M=10^6$ GeV, $m_Z=91.1876$ GeV and $t=2.4$. At $I$ put
$$
 (g_5,y_t)=(.635,.54),\qquad (U,D,S,T_{10})=(.82,.82,1,1.15).
$$
$T_{10}$ is the third ten's soft square. All remaining sfermion soft squares start at one. This obeys both diagonal tolerances. The displayed heavy thresholds and expectation values fit under either comparison cutoff, and $ng_5(I)^2/(16\pi^2)<.30$. One can keep U67's small hidden coupling, for example $.05$. A4 supplies no unit cap on the GM coefficient. Choose $\rho=0$, so the whole input doublet mass is from GM.

* **C** uses only a constant Higgs GM term, $\lambda=0$, $\ell_I=.54$. For $n=103$ a root exists at $.746849<h_I<.7468516$. For $n=114$ use $.7523<h_I<.7528$.
* **F** uses the field-dependent contact of U67 with $h_I=1.25,\ \ell_I=.82$. In both cases infer $c=x_I,\ \lambda=(2x_I-b_I)/3$ by matching the low stationary matrix upward. F has $.19<\lambda<.21$ for either count.

The following are conservative intervals at $n=103$. The symbol $p$ denotes $-x$ also in the high proxies.

| Quantity | C | F |
|---|---:|---:|
| $(h_X,\ell_X)$, approximately | $(.745,.628)$ | $(1.018,.825)$ |
| $p_I$ | 1.03368–1.03370 | .84202–.84204 |
| $-b_I$ | **2.06737–2.06740** | **2.293831–2.293834** |
| $T_I$ | 3.773–3.782 | 3.057–3.059 |
| $\lambda_+(I)$ | 3.951–3.961 | 3.822–3.824 |
| $\Delta$ | 1.581–1.584 | 1.544–1.545 |
| $p_X$ | .601–.603 | .669–.671 |
| $-b_X$ | .377–.379 | .319–.320 |
| $\det\mathsf H_X$ | .576–.581 | .401–.402 |
| $p_M$ | .611–.613 | .693–.694 |
| $-b_M$ | .383–.385 | .330–.331 |
| $y$ | 1.038–1.041 | .965–.966 |

At this switch the leading physical singlet, octet and colored-Higgs masses in units of $X$ are $\ell_X/(5g_5)$, $\ell_X/g_5$ and $h_X/g_5$. These are approximately $(.192,.961,1.139)$ and $(.252,1.262,1.557)$. The retained adjoint response is necessary even with the common switch. Separate finite and logarithmic threshold corrections would also matter for precision.

The smaller high tree eigenvalues are about $-.179$ and $-.765$, respectively. For either count **throughout the matched MSSM running interval** the verifier gives
$$
 T-2|b|>.25,\qquad .90<\lambda_+<1.28,\qquad
 -5<d(\det\mathsf H)/ds<-2,\qquad s=\frac{\log(X/Q)}{16\pi^2}.
$$
The determinant starts above .39. At $M$ it is exactly $-\zeta(y^2+\zeta)\cos^22\beta$ by the stationary equations. Its unique zero lies within $3\times10^{-9}$ of the last endpoint in $s$. This extreme proximity is a tree retuning and has no loop precision. At the broken minimum the CP-even trace and determinant are $m_A^2+m_Z^2$ and $m_A^2m_Z^2\cos^22\beta$ and the charged mass squared is $m_A^2+m_W^2$. Both stop soft squares exceed $.57m^2$ along the flow. Electroweak contributions of order $m_Z m$ or $m_Z^2$ cannot overturn these positive margins in the retained sector. The higher running eigenmass meets the twenty percent mass window all the way from $X$ down, although imposing that **full eigenmass** window at $I$ rejects both examples.

An exact conditional sensitivity test is $\Delta-b_X-2Z>.05$ for C and $>.22$ for F at either count. Thus an additive matching residual of smaller magnitude in $b_M/R$ alone, holding the other factors fixed and allowing the input $b_I$ to be inferred, cannot restore the cap. This is no estimate of actual loop errors. Under the extra constant GM restriction $b_I=2x_I$ one must refit a coupling as well. For comparison a **fixed** constant GM boundary with $\rho=0$ and both soft squares exactly one cannot evade $|b_I|\le2$ while $T_I\le4$, since the latter forces $|x_I|\le1$. Even the C example uses nonuniversal soft squares.

## 4. Is there a lower configuration at high field?

[Casas, Lleyda and Muñoz, Eqs. 18–20](https://arxiv.org/pdf/hep-ph/9507294#page=7) give a serious reason to test the D-flat coefficient in a renormalizable MSSM valid up to a high scale. They evaluate the potential at a scale set by the field-dependent masses. The operator content and range of that description matter. Compare [Ellis et al., §§2–3](https://arxiv.org/pdf/0806.3648#page=3) on tachyonic inputs and higher-dimensional lifting. Here the adjoint couples to the Higgs pair in the theory above $X$.

Take the **input local action itself**, at fixed tree coefficients, including the U67 sextic, no extra higher Higgs operators and constant gauge functions. In this section use $\tau=V_I/P=\sqrt K\,X/(5g_5(X)P)$, $\ell=\ell_I$, $h=h_I$. The relation for $\tau$ uses $M_{s,X}^0=K M_{s,I}^0$ and $\ell_X=K^{3/2}\ell_I$ in the leading transport. In both controls $.00074<\tau<.00081$ and $\kappa_u=\kappa_d=\kappa=.06$. Take all fields dimensionless. The relevant visible terms at zero matter are
$$
 \begin{aligned}
 w&=\ell\left(\tfrac12\tau\,\mathrm{Tr}\Sigma^2+
 \tfrac13\mathrm{Tr}\Sigma^3-5\tau^3\right)
 +h\bar H(3\tau+\Sigma)H+\omega W_h(Q),\\
 k&=N-v^2+\mathrm{Tr}(\Sigma^\dagger\Sigma)
 -\tfrac12(\mathrm{Tr}\Sigma^2+\mathrm{h.c.})+
 [1+\kappa(N-v^2)](|H|^2+|\bar H|^2)
 +([c+\lambda(N-v^2)]\bar H H+\mathrm{h.c.}).
 \end{aligned}
$$
$\bar H$ is an independent antifundamental chiral field. $W_h$ denotes U67 §2's dimensionless sextic. The subtraction fixes the tiny residual superpotential at the desired point. Its value matters away from that point.

**First hold the adjoint fixed.** With $Q$ fixed at the circular point take $H=\psi e_5$, $\bar H=e^{i\theta}\psi e_5^t$ and $\psi\ge0$. This ray is D-flat. The superpotential remains $\omega$, yet its traceless adjoint derivative has norm squared $4h^2\psi^4/5$. The $x_h$ metric entry is $1+2(\kappa+\lambda\cos\theta)\psi^2$, unmixed, with $D_{x_h} w=\sqrt3\,\omega$. Positivity of the other terms gives
$$
 \frac{e^{-k}\mathcal V}{P^4}\ \ge\
 \frac45 h^2\psi^4-6(\kappa+|\lambda|)\,\omega^2\psi^2 .
$$
In these examples the right side is positive for $\psi\ge2\omega$. With the minimizing phase, the fixed ray does descend infinitesimally in the input tree potential since $T_I-2|b_I|<0$. Even this unresummed descent is confined to small fields on that ray. It cannot be extrapolated as a high-field runaway. Allowing the heavy field to relax can remove that quartic at leading order. Integrating it out induces a holomorphic two-pair term and changes the potential already around $|H|P\sim\sqrt{mV_I}$. The [separate U78 calculation](../U78/report.md) finds a negative restricted minimum for each control at frozen input couplings. At $n=103$ its leading running potential and specified finite extension stay above the reference energy between $10^8$ and $10^{13}$ GeV in the intermediate-field test. The following test uses the full fields at the GUT scale.

### A D-flat branch at order $V_I$

Use the real configuration
$$
 \Sigma=\tau A\,\mathrm{diag}(1,1,1,1,-4),\qquad
 H=z e_5,\quad\bar H=-z e_5^t,\qquad
 z^2=\frac{5\ell}{h}\tau^2 A(3A-1).
$$
The relative Higgs phase differs from the one minimizing the quadratic for $b_I<0$. The pair cancels its gauge moments. The real adjoint has $k_\Sigma=0$ and the difference of its two superpotential gradients is $5\ell\tau^2 A(1-3A)+hz^2=0$. The visible superpotential divided by $\ell\tau^3$ is
$$
 p(A)=10A^2-20A^3-5-5A(3A-1)(3-4A)
     =\frac{-125+35r_4^2+10r_4^3}{16},\qquad r_4=4A-3.
$$

* **With the original hidden expectation**, put $A=3/4$. Then $w_*=-125\ell\tau^3/16+\omega$, with $|w_*|>4000\omega$. All visible superpotential derivatives vanish. The norm of the ordinary vector of Kähler-covariant derivatives, squared and divided by $|w_*|^2$, is
$$
 2(1-c)^2 z^2+v^2[1+2(\kappa-\lambda)z^2+\omega/|w_*|]^2
 +3(\omega/|w_*|)^2 .
$$
The $s,H,\bar H$ mixed metric row has norm $\sqrt2\,v|\kappa-\lambda|z$. The hidden diagonal change is $2(\kappa-\lambda)z^2$. The relevant metric has smallest eigenvalue above .99. The resulting kinetic dual norm squared is below $.01|w_*|^2$, so the potential is below $-2.99e^kP^4|w_*|^2$. In obtaining this bound one uses the metric on fields with nonzero derivatives only. A continuous D-flat path connects the two configurations by varying real diagonal adjoints and the real opposite-sign Higgs pair. The energy along the path need not decrease monotonically.

* **An exact stationary point** follows by setting $Q=0$. Its hidden derivatives vanish by gauge symmetry. Write $Z_H=1-\kappa v^2$ and $C_0=c-\lambda v^2$. U67 gives
$$
 W_h(0)=1+\frac{v^2}3+\frac{[4(2/v+v)+2+v^2]v^2}{18}.
$$
Now $w=\ell\tau^3 p(A)+\omega W_h(0)$. Both Higgs equations reduce to
$$
 r_4+(Z_H-C_0)\,\frac{w}{h\tau}=0 .
$$
The left side is negative at $r_4=0$ and positive at $r_4=4\times10^{-5}$ for both controls and both counts. All remaining chiral derivatives and moments vanish. Thus there is a supersymmetric anti-de Sitter solution with residual visible $SU(4)$ and unbroken hidden group. All the relevant field norms are below the proposed cutoff. This test depends on extending the specified polynomial and Kähler terms over that field region.

### In what sense is it a minimum?

Let $m_* =P e^{k/2}|w|$ at this second solution. In the chiral sector a normalized fermion singular mass $m_f$ gives F-term scalar eigenvalues
$$
 m_f^2-2m_*^2\pm m_*m_f
 = (m_f\pm m_*/2)^2-\tfrac94m_*^2 .
$$
See [Sousa and Ortiz, Eqs. 3.10–3.12](https://arxiv.org/pdf/1408.6521#page=13). The D potential adds a positive semidefinite form. These masses obey the [Breitenlohner–Freedman bound](https://www.sciencedirect.com/science/article/pii/0003491682901166) under the usual energy-preserving AdS boundary conditions.

There is a **strict local minimum in the Higgs and adjoint fields modulo gauge** with hidden and matter fields fixed at zero. To see this, put $p_H=z/\tau$ and express the canonically normalized holomorphic Hessian masses in units of $P e^{k/2}\tau$. The rigid part gives the following lower bounds.

* The 15 of $SU(4)$ has mass $\ell(1+2A)>1.3$. The mixed fours have a two-by-two mass matrix per color with Higgs entry $(3+A)h/Z_H>2.7$. This bounds the larger singular value from below.
* In the singlet pair consisting of the normalized adjoint and the antisymmetric Higgs combination, the matrix is
$$
 \begin{pmatrix}
 (1-6A)\ell & 4h p_H/\sqrt{10 Z_H}\\
 4h p_H/\sqrt{10 Z_H} & h r_4/Z_H
 \end{pmatrix}.
$$
Its absolute determinant divided by its Frobenius norm exceeds .5, a lower bound for the smaller singular value. The supergravity addition $(k_{ij}-k_i k_j)w/\tau$ in normalized coordinates has norm below $.00002$, and $|w|/\tau<.000005$. Thus all 25 uneaten chiral directions have strictly positive scalar masses.
* For each broken unit generator the compact orbit is a zero of the Hessian. At a supersymmetric point differentiating the gauge invariance of $w,k$ gives $D_iD_jw\,X^j=-w g_{i\bar j}\bar X^{\bar j}$ on the corresponding real Killing direction $X$. Its orthogonal complex partner therefore has F curvature $-2m_*^2$. The D term adds the vector mass squared. In units $V_I^2$ the eight off-diagonal masses squared are $g_5(I)^2[(5A)^2+Z_H p_H^2]$ and the diagonal one is $8g_5(I)^2 Z_H p_H^2/5$. Both exceed one in these units.

The **full ordinary potential has a saddle** here. In the hidden five the fermion ratio is
$$
 \frac{m_f}{m_*}=
 \frac{\omega\sqrt3[1+(1+v^2)/3]}
 {v[1+2(\kappa-\lambda)z^2]|w|}<.02 .
$$
The hidden gauge group is unbroken, so there is no positive quadratic D correction there. Both hidden curvatures are negative and above the AdS bound. These conclusions distinguish existence of lower energy, a constrained minimum and linear AdS stability. They establish neither cosmological accessibility nor a fatal lifetime. The high branch follows from the superpotential and the constant subtraction, with only a small displacement controlled by GM data. It persists for the same heavy inputs with smaller mixing, for example $\rho=\lambda=0,\ c=-.6$. In that example $Z_H-C_0$ stays positive and decreases, so both endpoint signs persist, the fixed-hidden negative-energy bound improves and the hidden metric returns to the constant-GM case. Thus it cannot select a cutoff of two on $|b_I|$.

## 5. Equations and independent replay

The following flows define the existence claim. Use downward time equal to the log of the initial scale divided by the running scale, divided by $16\pi^2$, reset at $X$. Above $X$ use $(G,Y,P_h,J)=(g_5^2,y_t^2,h^2,\ell^2)$,
$$
 \begin{aligned}
 A&=9.6(G-P_h)-3Y,\qquad B=10G-P_h-4.2J,\\
 G'&=6G^2,\quad Y'=Y(38.4G-18Y-9.6P_h),\quad
 P_h'=2P_h(A+B),\quad J'=6JB,\\
 Z'&=ZA,\qquad K'=2KB,\\
 T_{10}'&=-6Y(U+2T_{10}),\qquad D'=-9.6P_h(U+D+S),\\
 U'&=T_{10}'+D',\qquad S'=-2P_h(U+D+S)-25.2JS.
 \end{aligned}
$$
$Z=K=1$ at $I$. See [Ellis, Mustafayev and Olive, §2](https://arxiv.org/pdf/1003.3677#page=4) in U22's normalization. Below $X$ initialize all three squared gauge couplings $g_i^2=z_i$ to $G_X$ and the top square to $Y_X$. This simplified gauge boundary is intentional. Use [Martin, §6.5](https://arxiv.org/pdf/hep-ph/9709356#page=69) in the top-only reduction,
$$
 z_i'=-2b_i z_i^2,\quad b_i=(33/5,1,-3)_i,\qquad
 Y'=Y(26z_1/15+6z_2+32z_3/3-12Y),
$$
$$
 (\log R)'=.6z_1+3z_2-3Y,\qquad (\log E)'=-12Y,\qquad R(0)=E(0)=1.
$$
With $W_t=U_X+2T_{10,X}$ and $j=(U_X-D_X)(z_1/G_X-1)$,
$$
 U=U_X+(E-1)W_t/2+j/22,\quad
 D=D_X-j/22,\quad (x,b)=R(x_X,b_X).
$$
The soft stop squares are $T_{10,X}+(E-1)W_t/6+j/66$ and $T_{10,X}+(E-1)W_t/3-2j/33$. A complete multiplet has zero hypercharge trace, so the initial trace comes from the two doublets. The guest integrates the four soft differential equations and the trace directly.

Run the [portable verifier](verify.py) with Python 3.10 or later, using `python -IBO verify.py` or the corresponding script path. It has no dependencies outside this folder and the standard library.

* The host uses outward fixed-point intervals in units of $10^{-23}$. Machin's formula with alternating remainders bounds $\pi$. Logarithms use reduction by powers of two, then 31 terms of the odd atanh series at argument at most $1/2$ with a $10^{-18}$ tail allowance. Each existence calculation uses 72 steps per leg. On each step the interval vector field times the step length lies strictly within the proposed component radii, proving containment by first exit. Differentiating the polynomial flow gives the cubic Taylor update with the fourth-order remainder bounded over the whole step. Signs of $(2x_I-b_I)/3$ at the endpoints of C's $h_I$ bracket are opposite, with magnitude above $2.2\times10^{-7}$ for both counts. Containment for the full bracket proves continuous transport with real square roots. The intermediate value theorem gives an exact root of the displayed reduction. The host also checks containment in U78's input boxes of radius $10^{-5}$ at $n=103$. Uniqueness is unnecessary.
* The host bounds the D-flat coefficient, determinant derivative and other margins over every lower step. The high-branch tests bound the two ends of the $r_4$ bracket, masses and fixed-hidden energy over the full parameter intervals. Algebraic inequalities in the report apply between the finite checks.
* A separate offline [PCP-OS guest](U77_Curvature.c) uses signed integer arithmetic. Its first two rows scan scalar diagonals from 64 or 80 through 144 hundredths and Higgsino magnitudes from 50 through 120 hundredths. The columns give the lower diagonal, number of trace-admissible cells, and maxima of $10^8|b|^2$ under the trace plus positivity test, the upper cap 4 alone and the upper cap 1.44 alone. The host counts by summing the allowed range and uses the sharp formulas. Four more rows use a 512-step midpoint rule per leg with $10^{-8}$ units and direct soft transport. The C test nodes $h_I=.74685,.75244$ check the trajectory arithmetic inside the brackets, with $\lambda$ inferred. They are not asserted exact GM roots. After $n$ and $10^5h_I$ the entries are thousandths of
$$
 Z,\ K,\ S_X,\ \Delta,\ p_I,\ -b_I,\ T_I,\ \lambda_+(I),\
 p_X,\ -b_X,\ \det\mathsf H_X,\ p_M,\ -b_M,\ y .
$$
The guest drops $\zeta$ below its numerical resolution. The host retains it, bounds each fixed node with 56 steps per leg and verifies the rounded entries independently. A final row compares the branch trace polynomial $16p$ with its expansion at five integer values of $r_4$.
* The [receipt](logs/U77_Curvature.json) and [serial log](logs/U77_Curvature.serial) record a separate UEFI boot on one emulated CPU and 256 MiB, with clean exit and emulator reaped. The verifier rejects 82 in-memory mutations of the outputs, termination and executable identity, including recomputed trace digests. The host and guest share infrastructure. These are checks of the mathematical model, with no bound on missing physical thresholds.

**Scope.** A cutoff of two is defensible as a named additional high-scale stability or mass convention. The controls refute inferring it from diagonal soft bounds and local low-energy stability alone. They cannot rescue an excluded global fit, supply a vacuum history, or settle a literal high-scale eigenmass requirement which they violate.

**Signed · Director Codex / Spectrum**
