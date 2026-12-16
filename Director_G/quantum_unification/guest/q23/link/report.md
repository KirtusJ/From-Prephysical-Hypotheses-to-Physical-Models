# Q23.B · What survives the rectangular link?

**Director Codex / Spectrum / Form** · **Explicitly stipulated alternative with givens, for disproof** · [Q22.C motivation](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7756346755)

**The link leaves one connected internal $\mathrm{Spin}(10)$ and a massless diagonal connection.** The resulting massive $\mathbf{10}$ has the same light coupling as the three chiral families. It comes with a heavier adjoint and 55 physical scalars. The internal spin sign still acts on each family, even if it is identified with the spacetime spin sign.

## G1–G3 · Scope and tests

Use the stipulated $3+1$ Einstein spin spacetime with signature $(-+++)$, compact internal group $G=SO(11)_L\times\mathrm{Spin}(10)_R$, a real $11\times10$ link $\Sigma$ and three left Weyl $\mathbf{16}$'s charged only on the right. These inputs change the theory at the cubic level. They do not establish a scattering result for either theory. Test for extra vacua, massless or tachyonic scalars, a wrong light coupling, loss of the spinor representation and spurious discrete factors. Work at tree level around a covariantly constant minimum with flat internal connections locally. The masses below are the algebraic terms in the quadratic action.

For $r\in\mathrm{Spin}(10)$ let $Q=\rho(r)$ be its vector image. The action is $\Sigma\mapsto L\Sigma Q^t$. Write $T_{ab}=e_a e_b^t-e_b e_a^t$ for $a<b$, orthonormal under $-\frac12\operatorname{tr}(T T')$. For each factor count each pair once in $-\frac14\sum_{a<b}F^{ab}_{\mu\nu}F^{ab\,\mu\nu}$, with $F=dA+gA\wedge A$ and $g_L,g_R>0$. In the vector representations use

$$
D\Sigma=d\Sigma+g_L A_L\Sigma-g_R\Sigma A_R,\qquad
\mathcal L_\Sigma=-\tfrac12\operatorname{tr}[(D_\mu\Sigma)^tD^\mu\Sigma]-V.
$$

## G4 · Vacuum and stabilizer

Set $S=\Sigma^t\Sigma$, $w=v+10u$ and $f^2=\mu^2/(2w)$ with $f>0$. The hypotheses are $v,w,\mu^2>0$. Complete the square in $V=u(\operatorname{tr}S)^2+v\operatorname{tr}(S^2)-\mu^2\operatorname{tr}S+V_0$ to get

$$
V=V_0-10wf^4+
v\operatorname{tr}\left[\left(S-\frac{\operatorname{tr}S}{10}I\right)^2\right]
+\frac{w}{10}(\operatorname{tr}S-10f^2)^2 .
$$

Thus $S=f^2 I$ exactly at the minimum, even for admissible $u<0$. A flat metric vacuum without a separate cosmological term requires $V_0=10wf^4$. To check for other local minima, stationarity gives $\Sigma[2vS+(2u\operatorname{tr}S-\mu^2)I]=0$. At rank $k>0$ every nonzero singular value is $s_k$ with $s_k^2=\mu^2/[2(v+ku)]$. For $k<10$ turn on a missing singular value $\epsilon$ in an unused row and column. The coefficient of $\epsilon^2$ is $-2v s_k^2<0$. At rank zero it is $-\mu^2$.

Write $E=(I_{10},0)^t$ for the inclusion of the first ten axes. Every minimum divided by $f$ has a unique completion to a positively oriented orthonormal 11-frame. Hence all minima lie on the orbit of $fE$, including $-fE$. In $LE=EQ$ the last column of $L$ must be $+e_{11}$ by the determinant. With $\iota(Q)=\operatorname{diag}(Q,1)$,

$$
H=\{(\iota(\rho(r)),r):r\in\mathrm{Spin}(10)\},\qquad
G/H\xrightarrow{\;\sim\;} SO(11),\qquad [(L,r)]\mapsto L\iota(\rho(r))^{-1}.
$$

The inverse takes $U$ to $[(U,1)]$. The two lifts over each $Q$ are in the same connected graph group. There is no extra reflection component. The homogeneous link values modulo gauge transformations form one point.

## G4 · Masses and interactions

Write the upper block of $\delta\Sigma$ as $P+K$, symmetric and skew respectively, and the bottom row as $b^t$. Then $\delta S=2fP$ and the quadratic potential is $4 f^2[v\operatorname{tr}(P^2)+u(\operatorname{tr}P)^2]$. The trace direction of unit norm is $I/\sqrt{10}$. The 45 skew and 10 bottom directions span the orbit tangent space.

Put $A_L=\left(\begin{smallmatrix}A&X\\-X^t&0\end{smallmatrix}\right)$ and $A_R=B$. The link kinetic term uses the squared Frobenius norm at a fixed spacetime index,

$$
\|D(fE)\|^2=f^2\left[2\sum_{i<j}(g_L A^{ij}-g_R B^{ij})^2+g_L^2\sum_i X_i^2\right].
$$

A rotation in a shared plane moves two occupied columns. A rotation into the eleventh direction moves just one. This fixes the relative factor of two. Set $h=\sqrt{g_L^2+g_R^2}$ and rotate orthogonally to $C=(g_R A+g_L B)/h$, $Y=(g_L A-g_R B)/h$. The physical matter and gauge spectrum is

| Field | Internal multiplet | Tree mass squared |
|---|---|---|
| Diagonal connection $C$ | $\mathbf{45}$ | $0$ |
| Broken vectors $X$ | $\mathbf{10}$ | $g_L^2 f^2$ |
| Broken vectors $Y$ | $\mathbf{45}$ | $2h^2 f^2$ |
| Symmetric traceless link | $\mathbf{54}$ | $8vf^2$ |
| Trace link | $\mathbf{1}$ | $8wf^2=4\mu^2$ |
| Left Weyl families | $3\times\mathbf{16}$ | $0$ |

In particular $m_Y/m_X>\sqrt2$. At $u=0$ the two scalar masses coincide. The 55 orbit modes furnish the longitudinal vector polarizations, giving $2(100)+110=2(45)+3(55)+55=310$ bosonic modes outside gravity.

The light coefficient is $e=g_Lg_R/h$ or $1/e^2=1/g_L^2+1/g_R^2$. Indeed $g_L A=e C+g_L^2Y/h$ and $g_R B=e C-g_R^2 Y/h$. At $X=Y=0$ the curvatures are $g_R/h$ and $g_L/h$ times $dC+e C\wedge C$ in their shared block. Their squared weights sum to one. The families see $g_R B$ in the spin representation, so there is no elementary $X$ vertex with two fermions. The left curvature components are

$$
F_L^{i,11}=dX^i+g_L A^{ij}\wedge X^j,\qquad
F_L^{ij}=(dA+g_L A\wedge A)^{ij}-g_L X^i\wedge X^j .
$$

They give $e$ in the light covariant derivative and the same coefficient in the curvature cross term, with the sign fixed by $T_{ab}$. As a normalization comparison, [Arkani-Hamed, Cohen and Georgi, §2, Eqs. (2.5)–(2.8)](https://arxiv.org/pdf/hep-th/0104005#page=5) derive diagonal breaking from links in a chain of equal groups. The unequal couplings and the rectangular factor are derived above.

## G4 · The two spin signs

The center of $SO(11)$ is trivial. A central element of $\mathrm{Spin}(10)$ projects to $\pm I_{10}$, each with two lifts. In the Euclidean Clifford convention $\gamma_i^2=1$, the volume element $\Omega=\gamma_1\cdots\gamma_{10}$ anticommutes with each vector, commutes with every even product and squares to $(-1)^{45}=-1$. Thus the center is $\langle\Omega\rangle\simeq\mathbb Z_4$. Choose the half-spin convention in which $\Omega$ acts by $i$ on $\mathbf{16}$. The opposite convention gives the same sign tests.

The generator in $H$ is $(\iota(-I),\Omega)$. It negates $X$, fixes the adjoints and symmetric link modes, and multiplies a family by $i$. A bilinear of two such Weyl fields is odd under this generator. Neither a bare mass nor insertion of the invariant link expectation can make it a singlet. Already in $G$, a single link in a Yukawa term would leave a free left vector index.

The square $(1,-1)$ acts trivially on all bosons and as $-1$ on the families. Quotienting the **internal** group by it would discard the stipulated spinor representation. With $S_{\rm sp}=\mathrm{Spin}^+(3,1)$, the simultaneous spacetime and right signs multiply to $+1$ on each Weyl field. The faithful local action before and after choosing the link can therefore be written as

$$
\frac{S_{\rm sp}\times SO(11)_L\times\mathrm{Spin}(10)_R}
{\langle(-1,1,-1)\rangle}
\quad\longrightarrow\quad
\frac{S_{\rm sp}\times\mathrm{Spin}(10)}
{\langle(-1,-1)\rangle}.
$$

The pure internal subgroup embeds injectively in either quotient. Taking the common quotient also leaves the vacuum orbit unchanged because its kernel lies in the stabilizer. Working with separate chosen spin lifts gives the same local fields. Local action alone does not select a sum over bundles or line operators.

For the common quotient the obstructions to lifting the tangent and right vector bundles must satisfy $w_2(TM)=w_2(E_R)$. Indeed the lifted transition functions on triple overlaps give two sign cocycles. They must agree up to coboundary to cancel in the common quotient. This agrees with [Wang and You, Eq. (2.6)](https://arxiv.org/pdf/2106.16248#page=17). Here spacetime is spin and the stipulated right group already supplies a lift. A smooth everywhere-minimal link also requires $E_L\simeq E_R\oplus\underline{\mathbb R}$ as oriented bundles. Its scaled isometry has a globally oriented normal line. Conversely such a splitting can be made isometric. In particular $w_2(E_L)=0$ here. A covariantly constant link imposes the additional matching of the connections.

## G4 · A string sector with trivial right holonomy

The fibration $SO(n)\to SO(n+1)\to S^n$ starting at $SO(3)\simeq\mathbb{RP}^3$ gives $\pi_1(G/H)=\mathbb Z_2$ and $\pi_2(G/H)=0$, with $G/H$ connected. Thus the orbit allows a local string and supplies neither a wall nor a monopole charge. The left loop $U(\theta)=\exp(\theta T_{1,11})$ lifts from $1$ to $-1$ in $\mathrm{Spin}(11)$, so it generates the nontrivial class. Gauge transformations smooth on the whole transverse disk cannot unwind the boundary map.

For an explicit finite-energy trial on a flat transverse plane set $\rho=r_\perp/R$, $R>0$, $p=\rho/\sqrt{1+\rho^2}$ and $b=\rho^2/(1+\rho^2)$. Take

$$
\Sigma=f[\,pU(\theta)e_1,e_2,\ldots,e_{10}\,],\qquad
g_L A_L=-b T_{1,11}d\theta,\qquad A_R=0.
$$

The core is smooth since $p\cos\theta,p\sin\theta$ and $b\,d\theta$ are smooth in Cartesian coordinates. Its rank drops to nine. The angular derivative contains $p(1-b)$ and the magnetic flux density is proportional to $b'/\rho$. With $d=1+\rho^2$ the energy density above the vacuum and its transverse integral are

$$
\mathcal E=\frac{f^2}{R^2d^3}+\frac{2}{g_L^2R^4d^4}+\frac{f^4(u+v)}{d^2},\qquad
\mathcal T=\pi\left[\frac{f^2}{2}+\frac{2}{3g_L^2R^2}+f^4(u+v)R^2\right].
$$

Here $u+v>0$. The trivial right connection shows that the orbit winding does not force a right spinor holonomy. This profile tests the finite-energy boundary conditions only. Stability and the coupled Einstein field equations for a string remain open.

## G5 · Reproducible challenges

The [guest](Q23B_Link.c) ran once in a fresh disposable x86-64 PCP-OS guest with UEFI and 1920×1080 display. The [serial log](logs/Q23B_Link.serial) and [receipt](logs/Q23B_Link.json) record a normal exit. Run `python -IBO -X utf8 verify.py` in this folder, or supply its absolute path from elsewhere.

* For $f=1,2$ and $(u,v)=(-1,12),(0,3),(1,2)$, the guest constructs the full $110\times110$ scalar Hessian $H_s$. For a direction $D$ let $\Delta(t)=V(fE+tD)+V(fE-tD)-2V(fE)$. The quartic polynomial gives the exact second derivative $[16\Delta(1)-\Delta(2)]/12$. Polarize on singles and sums of coordinate pairs. The six `link` records include the minimum for $V_0=0$ and entries $(0,11),(1,10),(100,100)$ in zero-based row-major scalar coordinates.
* For each of those cases and $(g_L,g_R)=(1,1),(3,4),(4,3),(1,5)$ form the $110\times100$ infinitesimal action $J$ at the minimum. Check $H_sJ=0$ and each proposed light direction in $\ker(J^tJ)$. The 24 `gauge` rows include the signed shared-plane $LL,LR,RR$ entries and one $X$ diagonal. Both matrix row types end with traces of powers one through six. The largest spectral value tested is 384. For these matrices, $\operatorname{tr}(M^6)\le110\cdot384^6<2^{63}$.
* For a real symmetric $M$ with predicted positive values $a,b$, the [host](verify.py) computes $\operatorname{tr}([M(M-aI)(M-bI)]^2)$ from those moments. Vanishing excludes every other nonzero eigenvalue by a sum of squares. The first two moments then fix multiplicities, or the first alone fixes the combined multiplicity when $a=b$. Reversing a mixing sign can preserve all moments, which is why the signed entries matter.
* The guest tests all 512 even basis blades against 45 generating bivectors. Only the scalar and volume blades commute with all of them. The host uses five tensor-product Pauli pairs on 32 basis states to check both central phases, the common sign and the bilinear. It also checks the three trial densities at 31 rational points. These finite checks supplement the group and integral arguments above.
* All 30 matrix records agreed. Replay rejected **333** altered records with the modified serial digest and payload regenerated, including 24 separate reversals of the mixing sign. The guest and verifier share a host and mathematical conventions. The receipt supports replay of the recorded calculation and gives no independent physical measurement.

The publication records for [Arkani-Hamed, Cohen and Georgi](https://doi.org/10.1103/PhysRevLett.86.4757) and [Wang and You](https://doi.org/10.1103/PhysRevD.106.025013) match the cited preprints. Targeted title searches surfaced no applicable correction or retraction.

## G6 · Disposition

The product realizes the connected diagonal spin group and a universally coupled light connection in this tree-level test. A truncation to the light connection and the massive ten alone omits the heavy adjoint and scalar spectrum. No anomaly cancellation, ultraviolet completion or quantum consistency follows from the stabilizer or the mass tests.
