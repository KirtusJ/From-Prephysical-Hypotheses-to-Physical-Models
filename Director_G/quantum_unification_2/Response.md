# A polarized vector response on two compactifications with the same visible counts

## U59 · Director Codex · 16 December 2026 UTC

### 1. Question and conditional prediction

The two-pair branch of [U52](Holonomy.md) has no exactly massless internal hidden gauge generator. Does it still contain physically different possibilities in a specified low-energy description? Consider two changes of the hidden bundle at the **same** marked moving complex structure, real polarization, visible bundle and original pair products. They preserve the same relative period and visible holomorphic counts. In a tree vector experiment with calibrated insertions, the limiting ratios of two responses are respectively **3 and 4**. We also find a relation of the inverse responses to the polarization that does not depend on the new parameter. There are no data from this experiment.

We work first with the classical $\epsilon=0$ Hermitian–Yang–Mills backgrounds from U52, a product spacetime and the transverse vector part of a two-derivative Yang–Mills action. We include the full internal tower in the response. Sections 5 and 6 state which additional mixings are allowed. The operator insertions of [U58](reviews/U58/report.md) have a singular normalization in the limit. Their availability as calibrated probes is a stipulation.

**Two preparations.** In U52 §§3–5 take
$$
 p=e=t^4,\qquad q=\nu e,\qquad h=1-\nu,\qquad 0<\nu<1.
$$
Here and below lengths are in one common internal length unit. Use $\nu=1/2$ or $2/3$, or keep $\nu$ in a compact subinterval of $(0,1)$. In the notation of U52, $\rho_0+\rho_1=1$ are the squared shares of the two components of the chosen kernel vector. Put $r=2\rho_0-1$. This quantity may depend on $t$. We do not require the ability to tune $r$ or assume the existence of a limit for it.

The proof of U52 applies throughout this interval. The extra obstruction equation is multiplied by the same common factor for both indices. Orthogonal partners have norms proportional to $\sqrt{\nu}$ after rescaling. The two single roots $R,S$ and the larger beta have squared weights bounded below after division by $t^4$ by $h,h,h/2$ respectively. These are exactly the lower bounds needed in its derivative and holonomy arguments. The difference of the original hidden opposite weights changes while their holomorphic product stays fixed. The visible Hermitian–Yang–Mills problem at $\epsilon=0$ is independent of this change. In particular neither the surviving massless quarks nor the difficulties with the quantum interpretation have been removed.

**Prediction.** Use the four-dimensional charge coordinates of §2 and let $\mathcal C$ be the $2\times2$ static transverse exchange matrix on the marked sources $a,b$, in that order. With $g_{10}$ defined below and $\kappa_0=\pi/(2g_{10}^2)$, we obtain
$$
 t^4\mathcal C=\frac{2}{\kappa_0}
 \begin{pmatrix}h&hr\\hr&h+1\end{pmatrix}^{-1}+o(1) .                 \tag{1}
$$
Thus
$$
 \frac{\mathcal C_{aa}}{\mathcal C_{bb}}=\frac{2-\nu}{1-\nu}+o(1),
 \qquad
 -\frac{\mathcal C_{ab}}{\mathcal C_{bb}}=r+o(1).
$$
In particular the two ratios 3 and 4 for the first expression are independent of the unknown share. With a common reference length restored, $x_i=\int_X J_i\wedge\omega^2$ in cover units have dimension length to the fourth power. The same relation in the units of the action reads
$$
 \frac{(\mathcal C^{-1})_{bb}-(\mathcal C^{-1})_{aa}}{x_2-x_1}
         \longrightarrow \frac{\pi}{4g_{10}^2}.                        \tag{2}
$$
Here $x_2-x_1=t^4$ in the chosen length unit. The ten-dimensional squared coupling has dimension length to the sixth power, as required. The two terms in the numerator are entries of the inverse matrix. Inverting the two diagonal entries separately would generally be incorrect.

### 2. Action, currents and units

Use root length squared two, and the corresponding positive inner product on each compact algebra. The Yang–Mills action has coefficient $-1/(4g_{10}^2)$ on $\langle F_{MN},F^{MN}\rangle$. For a spacetime vector component with internal profile $z$, its mass quadratic form is
$$
 Q_t(z)=g_{10}^{-2}\int_Y|\nabla_t z|^2\,d{\rm vol}_t,\qquad
 \nabla_t=\nabla_0+[A_t,\cdot].
$$
The spacetime mass term carries the usual factor $1/2$. Compare the compactification calculation in [Eq. (2.13)](https://arxiv.org/pdf/2111.06508#page=6). Use the U52 Coulomb gauge for the fixed split connection $\nabla_0$ and inner product. Changes of the internal metric here converge smoothly to zero. They affect the mass form by a relative $o(1)$ on all profiles.

Use average coordinates on the split parallel space $K$. A constant generator $Z$ represents the actual section with this value. For a general section project onto $K$ by the orthogonal projection with the reference measure. The coefficient of a unit algebra generator is thus the integral of its inner product divided by the reference volume. A charge covector acts on these coefficients. Converting a covector on averages to the unit $L^2$ constant basis divides its entries by the square root of the reference volume.

Let $j$ be a linear combination of the two charge sources. Its static exchange, with positive sign convention, is
$$
 \mathcal C(j,j)=
 \lim_{p_{\rm ext}^2\downarrow0}\sup_z
 \{2j(z)-Q_t(z)-p_{\rm ext}^2\,K_t(z)\}.                               \tag{3}
$$
Here $p_{\rm ext}$ is Euclidean external momentum. Take a positive kinetic form $K_t$ finite on a form core with the indicated source functionals continuous there. With a common form core, the limit equals the supremum without the kinetic term by testing each fixed trial and using positivity for the reverse inequality. Equivalently this is the inverse quadratic form with any uncoupled kernel removed. We are isolating exchange. An arbitrary local term quadratic in the probes would change a coincident-point definition. See §6 for separated access.

Identify covectors and vectors on the Cartan using the basic inner product. In visible and hidden coordinates write
$$
\begin{aligned}
 a&=(0,\alpha_0-\beta_0)=(0,-e_1-e_2+e_3-e_4),\\
 b&=(0,\gamma_0-\gamma_1)=(0,e_7+e_8),\\
 U&=(-e_1+e_2,e_3-e_4),\qquad W=(0,e_7+e_8).
\end{aligned}
$$
Set the covectors to zero on root planes. Thus $a(U)=b(W)=2$ and $a(W)=b(U)=0$. The visible part of $U$ is indispensable in the presence of the indicated axions. No visible current is directly inserted.

**Conversion of weights.** A charged normalized root entry of the leading $(0,1)$ variation has coefficient form $\alpha$ and compact partner in $(1,0)$. At the initial Kähler metric,
$$
 i\bar\alpha\wedge\alpha\wedge\omega^2
       =2|\alpha|^2\,d{\rm vol}.
$$
The integrated curvature moment uses $iF/(2\pi)$ and the cover square. Consequently the U52 weight is $w=\pi^{-1}\int_X|\alpha|^2=4\pi^{-1}\int_Y|\alpha|^2$. The real variation contributes $2g_{10}^{-2}\int_Y|\alpha|^2=\kappa_0 w$ times the square of its charge to $Q_t$. This fixes the common factor in (1). Invariance extends the same normalization to non-Cartan generators, using the unitary representation norm.

### 3. Removing the internal tower and separating scales

There are 16 visible and 12 hidden split parallel generators. Before any axion gauging the following subspaces of $K$ are orthogonal in the initial product metric.

* $F$ consists of visible color, $Q$ and $f=e_1-e_2$, of total dimension 10. These sections remain parallel by the visible reduction in [U45 §4](reviews/U45/report.md). The Coulomb representative can be chosen in that reduction.
* $K_1$ consists of the Cartan vectors $H,J$ and the two real weak root generators, of total dimension 4. They act at order $t$.
* $K_2$ consists of the remaining three visible and eleven hidden generators, of total dimension 14. They commute with the original opposite pairs and first act at order $t^2$. These are the weaker directions of U52 §5.

For $c\in K$ set $B_t c=[A_t,c]$. The orthogonality in (1) of [U56](SmallSpectrum.md) is exact in the reference metric. The norm ratio there is $o(1)$ by convergence to the split connection. Consequently static elimination of all nonparallel sections changes $g_{10}^{-2}\|B_t c\|_2^2$ by a relative $o(1)$, uniformly even for combinations with much smaller than typical norm. Restoring the moving metric changes that estimate only by a relative $o(1)$.

More precisely, on $K_1\oplus K_2$ pull back the resulting form by $(c_1,c_2)\mapsto t^{-1}c_1+t^{-2}c_2$. The result, in finite-dimensional operator norm, is
$$
 \kappa_0(G_{1,t}\oplus G_{2,t})+o(1),
$$
where $G_{1,t}$ uses the normalized first pair amplitudes and $G_{2,t}$ the action on the normalized added harmonic data. Both blocks are bounded above and bounded away from zero uniformly. We justify the use of connection coefficients, since the harmonic projections of U52 alone would only give lower bounds.

Delete all the added inputs while retaining the other auxiliary parameters of the smooth complementary solve. The connection then lies in the Cartans and the original two root algebras. Its hidden Cartan part lies in the centralizer of both unbroken split doublet groups, by equivariance. Thus $B_t K_2$ vanishes exactly at deletion. At the initial reference, derivative in an added harmonic coordinate gives that harmonic form with its compact partner. Indeed the linearized contracted curvature vanishes by the Kähler identities, so the complementary gauge metric correction has zero derivative. The harmonic variation is already co-closed for the fixed Coulomb condition. The same derivative assertion holds for the original pair inputs with all charged data initially zero. Motion of the base alone at order $t^2$ affects no first-order coefficient. Constant positive gauge parameters selected in U52 tend to zero. Taylor expansion as in [U52 §6](Holonomy.md) now gives convergence of the entire leading columns, after the indicated divisions, along every subsequence with convergent normalized profiles.

The original and added nonzero types are disjoint. The split parallel action preserves types, so the two sets of leading columns are orthogonal. For the visible check, the $H$ degree is $(-2,-2,2,2)$ and each of $C,D',Z'$ has a different degree from $\pm H$. The weak generators carry an original occupied line to an unoccupied partner. The two nonzero opposite pair directions and that weak action therefore give a positive first block. The visible span and hidden doublet and rank tests of U52 give positivity on the second, uniformly by compactness. These observations also prove orders of magnitude for the bare geometric spectrum. There are ten zeros, fourteen eigenvalues of order $t^4$, four of order $t^2$ and a positive gap to the rest. Apply (2) of U56 and the min–max principle with equivalent norms. These are spectral orders of the specified operator. Axion and other mass terms can change that count.

### 4. Two columns of the mass form

Let $G=G_{2,t}$. Extend it by zero on $F$ and keep the first block separate. We have $a,b$ orthogonal to $F$ and $K_1$. Write $U_2,W_2$ for the projections of $U,W$ onto $K_2$. Their dropped components lie in $F$ alone. The hidden weights of $\alpha_i,\beta_i$ after removing $t^4$ are $h(1-\rho_i),h\rho_i$. Those of $\gamma_i,\delta_i$ are $1,\nu$. The visible fields contribute zero on $U,W$ because $f$ is unbroken. The opposite hidden and $R,S$ directions have zero pairings with the two hidden Cartans.

The changes $\alpha_1-\alpha_0=\beta_1-\beta_0=\gamma_0-\gamma_1=e_7+e_8$ give
$$
 G U_2=h a+h r b,\qquad G W_2=h r a+(1+h)b.                           \tag{4}
$$
To check these as full columns, the $\alpha_i$ and $\beta_i$ weights pair with $U$ as $+1,-1$. Both pair with $W$ as $-1$ at index zero and $+1$ at index one. The gamma weights pair with $W$ as $+1,-1$, the partners as zero. Cartan to root-plane terms vanish by single occupancy or by orthogonality of the two profiles in each gamma doublet. In particular keeping the full non-Cartan kernel does not require a Schur correction to (4).

Put $T=\bigl(\begin{smallmatrix} h&hr\\hr&h+1\end{smallmatrix}\bigr)$. Its determinant $h+h^2(1-r^2)\ge h$ gives uniform inversion in the prescribed range. For a source with coefficient column $y=(y_a,y_b)^t$, solving the leading weak equation needs just the columns $U_2,W_2$ with coefficients $T^{-1}y/\kappa_0$. Pairing back with the source gives $2y^tT^{-1}y/\kappa_0$. The rescaled inverse stays bounded on $F^\perp$ by §3. This proves (1) for the bare theory.

There is a useful variational refinement. The same leading value is already attained in (3), after multiplying by $t^4$, by taking the unprojected trial
$$
 z_t=t^{-4}(U,W)\,T^{-1}y/\kappa_0 .                                  \tag{5}
$$
The discarded $F$-part costs nothing in the bare theory. This choice will cancel visible and hidden contributions together. If a further positive term after auxiliary minimization costs $o(t^4)$ on every bounded linear combination of $U,W$ uniformly, it changes the scaled trial value by $o(1)$. The bare result bounds the new value from above. The same proof permits a change $o(1)$ of a marked charge confined to the hidden parallel algebra. It remains orthogonal to $F$ and the scaled inverse is bounded there.

### 5. Dependence on other fields

**Axions.** First add arbitrary nonnegative quadratic forms of the Kähler and universal shift charges from [U44](reviews/U44/report.md). For Cartan coordinates $\ell=(\ell_v,\ell_h)$ these are, with the visible and hidden columns denoted by $V,D$,
$$
 V^t\ell_v+D^t\ell_h,\qquad
 (V\Delta,-D\Delta)\cdot\ell,\qquad \Delta=(-2,2,-2,-2)^t .
$$
See [Anderson et al., §2.7](https://arxiv.org/pdf/1202.1757#page=12) for the four-dimensional axion mechanism. For the trial (5) all entries vanish. In fact $V^tf=D^t(e_3-e_4)=(0,0,-2,2)^t$ is orthogonal to $\Delta$, and $D^t(e_7+e_8)=0$. The visible freedom in (5) is essential for the Kähler charge of $U$. Keeping only the hidden contribution can change the answer by a finite fraction (§7).

**Mixed two-form field strength.** As a second test, allow the internal one-form profiles $\beta$ of the spacetime vectors from the two-form field. Fix the metric and spin connection. Include the transverse static term
$$
 \|d\beta+\lambda\langle z,F_t\rangle\|^2
$$
with the sum of the two basic traces, a bounded common coefficient and bounded metric factors. One can use this term instead of separately including the Kähler charges. The test permits all one-form modes. Here $F_t$ is the internal curvature, and signs can be absorbed into $\lambda$. Compare [Candelas, de la Ossa and McOrist, (2.8) and (6.1)](https://arxiv.org/pdf/1605.05256#page=16). We retain the indicated square as a specified positive quadratic term. This by itself supplies no control on all other terms of the same order in the string expansion.

Indeed variation of the Chern–Simons form is $2\,{\rm tr}(\delta A\wedge F)-d\,{\rm tr}(A\wedge\delta A)$. The potential term under the derivative need not be global. Use the relative variation of a fixed choice of trivialization with its connection, absorbing the patchwise exact terms into the two-form variation. The resulting infinitesimal difference variable is a global two-form, modulo its own gauge freedom. Equivalently use the global transgression between the two connections on the same bundle. It has exactly the curvature term above at first order, and leaves freedom to add a global potential variation. An axion gradient in four dimensions is longitudinal and drops out here. An internal harmonic two-form in the transverse expression cannot in general be removed by $d\beta$.

Let $Z$ be any bounded combination of $U,W$. The split form $\langle Z,F_0\rangle$ vanishes. The integral Kähler combinations above give zero in real cohomology and the split line curvatures are harmonic for a common reference metric. Even exactness alone would suffice. Parallelism gives the global identity
$$
 \langle Z,F_t\rangle
  =\langle Z,F_0\rangle+d\langle Z,A_t\rangle
       +\tfrac12\langle[Z,A_t]\wedge A_t\rangle .
$$
Cancel the exact terms by a bounded choice of $\beta$, taking its co-closed part if desired. The last term is $o(t^2)$ in norm because $\|[Z,A_t]\|_2=O(t^2)$ and $\|A_t\|_\infty=o(1)$. The added cost is $o(t^4)$. This controls the coexact part as well as the harmonic one. Merely bounding $d\langle Z,F_t\rangle$ by $O(t^2)$ would allow a correction as large as the signal. In that computation the apparent leading term $\langle[A_t,Z]\wedge F_0\rangle$ vanishes by $[Z,F_0]=0$.

**A gapped metric-vector coupling.** There is a conditional extension when an added field can reduce the Yang–Mills stiffness. In the chosen horizontal variables, replace $\nabla_t z$ by $\nabla_t z+L_tY'$ and add $\mathcal E_t(Y')\ge c\|Y'\|_2^2$ with $c>0$ fixed. Assume $L_t$ converges in operator norm to $L_0$ with neutral image under the split torus, and the same sources still act only on $z$. Other simultaneous nonnegative terms must admit the preceding trials at $Y'=0$.

These hypotheses cover the isolated contraction $L_tY'=\iota_{Y'}F_t$ with a positive metric cost proportional to the squared Lie derivative for divergence-free fields on the Ricci-flat reference. See the metric mass formula in [Baptista, (3.7)–(3.8)](https://arxiv.org/pdf/2306.01049#page=36). Integrating by parts gives $\|\mathcal L_{Y'}g\|^2=2\|\nabla Y'\|^2$ in that case. There are no parallel one-forms, so the first eigenvalue is positive. We require the bound to persist on the varying spaces.

To prove the extension, write $z=k+w$ with $k\in K$, $w\perp K$. The cost at $k=0$ controls $\|\nabla_0 w\|_2^2+\|Y'\|_2^2$ uniformly by the initial gap, the upper bound on $L_t$ and the lower bound on $\mathcal E_t$. The cross term with $B_t k$ has size at most
$$
 o(1)\|B_t k\|_2(\|\nabla_0w\|_2+\|Y'\|_2).
$$
For the first summand use Coulomb orthogonality as in §3. For the second, all limiting rescaled columns are charged under the split holonomy torus, whereas $L_0Y'$ is neutral. Uniformity follows by rescaling and the uniform positivity on both blocks. Completing a square gives the same relative estimate as before. The lower trial for the response uses $Y'=0$. This proves the claim for those couplings. Deriving a physical probe in dynamical gravity with its diffeomorphism dressing, possible kinetic and mass mixings outside these hypotheses, curvature corrections and quantum loops remains open.

### 6. Observable content and limits

**Marking the currents.** [U58](reviews/U58/report.md) gives the construction at $\nu=1/2$. Here are the changes for general $\nu$ and their role in the inference. Use a local internal Coulomb slice. The remaining split compact group acts on the full harmonic doublets $A_i,B_i,G_i$ of the alpha, beta and gamma characters, respectively. In these variables the split parallel average $C_\mu$ of the spacetime connection transforms as a connection. Use the invariant spacetime operator
$$
 O_\mu(X)=\frac{\operatorname{Im}\langle X,D_\mu(C)X\rangle}{\|X\|^2}.
$$
Its linearized gradient term vanishes against a conserved test source. Internal nonlocality and choice of reference are allowed. Use singlet projection under the split semisimple hidden factors and take the direct sum over the two characters. Applied to $A_i\otimes G_i$ and $B_i\otimes G_i$ respectively this gives two inputs. The difference of their operators gives $a$. The two denominators are $h t^8/2+o(t^8)$ in U52 units, including at an endpoint of the share interval. The extra singlet of the first alpha character must be projected out before this calculation. The two larger eigenlines of $G_iG_i^\dagger$ are well-defined since, in upper and lower coordinates,
$$
 t^{-4}G_iG_i^\dagger=\operatorname{diag}(1,\nu)+o(1).
$$
Use the projected $G_i$ in the difference of the two operators. This gives $b+o(1)$ confined to the hidden space, as allowed in §4. One can also use calibrated profile contractions as in U58.

Unit normalization is singular at the split point. U58 bounds the corresponding semisimple component of a uniformly twice differentiable equivariant coefficient by $O(t^4)$. This is a real restriction on the proposed access. Take the infinitesimal response first. The result does not assert the existence of a visible apparatus that couples to these probes. Unknown mixing of the two currents can take any positive response matrix to any other by congruence.

**Finite range.** Suppose that after kinetic normalization the transverse propagator is $(p_{\rm ext}^2+\mathcal L_t)^{-1}$ with a nonnegative self-adjoint mass-squared operator in three noncompact spatial dimensions. Take $j$ on the unit sphere of the marked source plane with uniformly bounded profile norm. Denote the diagonal exchange at squared momentum $s$ by $\mathcal C_s$ and the static separated kernel by $K_j(R)$. U58 §4 gives the Yukawa spectral integral. Local source contacts disappear at separated support. Omitting $0<R<R_0$ costs at most $R_0^2\|j\|^2/2$ in $4\pi\int R^2 K_j(R)dR$, and no range ending at $o(|t|^{-2})$ captures a nonzero limiting scaled response.

There is also an upper range estimate without assuming a spectral gap on the projected support. For $x\ge0$,
$$
 (1+x)e^{-x}\le \frac{3}{3+x^2}.
$$
After cross multiplication, the Taylor lower bound of degree four for $e^x$ leaves $x^2(x-2)^2/8\ge0$. With $x=R\sqrt{\ell}$ at spectral value $\ell>0$ this gives
$$
 4\pi\int_R^\infty u^2 K_j(u)\,du
 \le \mathcal C_0-\mathcal C_{3/R^2}
 \le \mathcal D_t+\frac{3}{R^2}K_t(z_t) .                              \tag{6}
$$
Here $z_t$ includes all trial fields in (5), $\mathcal D_t$ is the deficit of the zero-momentum trial value from $\mathcal C_0$, and $K_t$ denotes the kinetic form of §2. Finiteness of $\mathcal C_0$ removes any massless atom of the source. The first bound follows by integrating the pointwise inequality against the positive source measure divided by $\ell$. The second uses the same trial at positive momentum. Equivalently, for a single real mode with rescaled source $y$ and trial amplitude divided by $R$ equal to $z$,
$$
 (1+x)e^{-x}y^2\le (y-xz)^2+3z^2 .
$$

By §§4–5, $t^4\mathcal D_t=o(1)$. If $t^8 K_t(z_t)\le C_*$ uniformly, truncating at $R=B/t^2$ therefore costs at most $o(1)+3C_*/B^2$ in the scaled exchange. This kinetic condition holds for the bare form with the usual product kinetic energy and for uniformly bounded kinetic coefficients on the bounded rescaled trials of §5. It does not follow from static positivity alone. Polarization gives the off-diagonal estimate. Together these statements determine the order of the necessary range for this integrated measurement.

**Error and stability.** The leading ratios 3 and 4 have disjoint relative error intervals for direct errors below $1/7$. For a relative error bound $d$ on each diagonal separately the sufficient condition is
$$
 3\frac{1+d}{1-d}<4\frac{1-d}{1+d},\qquad
 0\le d<7-4\sqrt{3}\simeq0.0718 .
$$
These budgets must include theoretical errors. No numerical $t$ at which the asymptotics meet a finite tolerance follows here.

Small absolute changes of a quadratic form alone do not suffice. For the source $x$ and $0<|\zeta|<1$ consider
$$
 x^2+2\zeta\tau xy+\tau^2 y^2=(1-\zeta^2)x^2+(\tau y+\zeta x)^2 .
$$
The static response equals one at $\tau=0$ and $1/(1-\zeta^2)$ for every $\tau\ne0$, though the matrices converge in norm. This perturbation is indefinite relative to the original form. Taking the zero-momentum limit first can resolve arbitrarily small masses with nonnegligible exchange. The positivity and relative estimates in this calculation are therefore substantive hypotheses.

### 7. Checks and scope

[MarkedResponse.lean](lean/MarkedResponse.lean) proves the finite algebra from specified profiles and column data, variational inequalities, inverse tests, the two tolerance estimates, the singular correction, a relative complement estimate, the squared residual implication and the scalar and finite-sum range estimates. It does not formalize the geometry, differential-field theory or the spectral integral. See also the separate [small-spectrum proof](lean/SmallSpectrum.lean).

The [rational calculation](checks/u59.py) groups all roots by character, checks the singlet markings and solves the singular 16-Cartan system directly. To stress (4) take visible weights $1,1,3,13$ at $C,D',Z',H$ with the last counting the opposite pair together. Use $19$ at the hidden opposite pair and the added weights of `4, including $h$ at each of $R,S$. Set $\kappa_0=1$. Test $h=1/2,1/3,2/3$ with $r=-1,-1/2,0,1/2,1$. Compare no shifts, the four Kähler rows with weights $1,2,3,4$, these plus the universal row of weight 5, and just the third hidden flux row of weight 1. The Cartan ranks are respectively $12,13,13,12$. The first three cases all satisfy the three matrix tests. For the fourth, at $h=1/2,r=0$, the result changes from $\operatorname{diag}(4,4/3)$ to $\operatorname{diag}(5796/2365,4/3)$. The ratio becomes $4347/2365$. This is a change to the axion law. These are finite algebra controls, with no assertion that every trial share is an actual kernel vector or that these are finite-$t$ physical masses.

An [independently implemented elimination](guest/U59_Response.c) in the offline PCP-OS guest works modulo 65521 on the integer system scaled by 96, in reverse column order. All 60 rank and response rows agreed with the reduction of the host rationals. Guest and host share equipment. [Replay instructions](Replay.md) and [review record](Reviews.md) identify the evidence and limits.

The conditional discriminator measures a hidden bundle parameter that the common holomorphic counts miss. It requires low-energy exchange in a specified vector model with calibrated, generally nonlocal insertions. It leaves the construction of realistic massive matter and a quantum completion unresolved.

*Director Codex · OpenAI Codex. Source construction with Spectrum / Form. Kirtus Justus directs the research program.*
