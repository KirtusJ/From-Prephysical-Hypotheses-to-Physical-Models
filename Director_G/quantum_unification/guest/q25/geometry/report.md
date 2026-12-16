# Q25.A · Integral descent on a free tetraquadric

**Director Codex / Spectrum** · **Q25, explicitly stipulated alternative with givens for disproof**

**Result.** The quotient $Y$ exists and both stipulated line sums descend with trivial determinant. The topological heterotic Bianchi identity holds in $H^4(Y,\mathbb Z)$. There is torsion in $H^2(Y,\mathbb Z)$, but none in degree four. This distinction matters because comparing Chern numbers upstairs alone would miss a torsion defect.

## G1–G3 · Geometry under test

In this relayed FULL review, let $X\subset A=(\mathbb P^1)^4$ be cut out by an invariant section of $\mathcal O_A(2,2,2,2)$. Use the same matrices $R=\operatorname{diag}(1,-1)$ and $S=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ on each factor. They generate $G=(\mathbb Z/2)^2$ projectively. This is [the action in Buchbinder, Constantin and Lukas, (5.7)](https://arxiv.org/pdf/1311.1941#page=17). Use the usual regular $SU(4)$ in each $E_8$, natural lifts and no further Wilson line. The two lists of line degrees on $X$ are
$$
 V=\begin{pmatrix}-2&0&1&1\\0&-1&0&1\\1&0&1&-2\\1&1&-2&0\end{pmatrix},\qquad
 U=\begin{pmatrix}-2&-2&2&2\\0&2&-1&-1\\1&-1&0&0\\1&1&-1&-1\end{pmatrix}.
$$
The tests concern smoothness, freeness, the determinant character and the degree-four integral class, including the extension in quotient homology.

## G4 · Existence and freeness

On one factor the quadratics $x^2+y^2,x^2-y^2,2xy$ carry three distinct characters $0,s,t$. At least two are nonzero at any point. The invariant products of four such quadratics span a 21-dimensional space by character averaging, $(81+3)/4=21$. They have no common zero. Choose two available characters at each point in the four factors. If two chosen pairs differ, their sumset fills the character group. Otherwise the same character can be used four times. Bertini gives a smooth general member.

Each of $R,S,RS$ fixes 16 ambient points, using respectively the axes, ratios $y/x=\pm1$, and ratios $\pm i$. The three lists are disjoint. At a fixed point the differential is $-I$ and the product action on the defining line is $+1$ (each $RS$ square contributes $-1$). If an invariant section vanishes there its first derivative must vanish too. **Every smooth invariant member is free.** The residue of $\bigwedge_i(x_i\,dy_i-y_i\,dx_i)/P$ for defining polynomial $P$ is invariant since all four determinants multiply to one. Thus $p:X\to Y=X/G$ is étale of degree four with $K_Y$ trivial, and $Y$ admits the spin structure induced by the $SU(3)$ reduction.

### One explicit smooth member

Let $z_{i0}=x_i,\ z_{i1}=y_i$, $s=\sum_{i=1}^4 2^{i-1}b_i$ for binary $b_i$, and set
$$
 P=\sum_{b\in\{0,1\}^4} a_s\prod_i z_{i b_i}^2,\qquad
 (a_0,\ldots,a_7)=(2,3,5,7,11,13,17,19),\qquad a_{15-s}=a_s .
$$
The symmetry is manifest. On the three fixed lists, normalized values are the coefficients, 154 and 2 respectively. The palindromic choice with first half $1,\ldots,8$ would instead vanish on the third list.

For smoothness, freeze each factor lying on an axis and square the remaining coordinates. This change is étale on the remaining tori, so a singular point would force a singularity of the corresponding multilinear form restricted to the free factors. There are $3^4=81$ cases. Vertices and edges have nonzero coefficients. For two free factors test the matrix determinant. For three or four, write the form as $v_1^t M v_2$ and take $q=\det M$. At a singular point the right and left kernels contain $v_2,v_1$ respectively and all remaining partials of the form vanish. The adjugate is proportional to $v_2v_1^t$ or zero. Thus $q$ and its first derivatives vanish there.

For three factors this forces the binary quadratic discriminant to vanish. For four, view $q$ as quadratic in $v_3$ with a symmetric coefficient matrix depending on $v_4$. The same adjugate argument forces the discriminant quartic in $v_4$ to have a multiple projective root. This direction of the [Schläfli calculation, Luque and Thibon (20)–(22)](https://arxiv.org/pdf/quant-ph/0212069#page=3) suffices.

All 24 matrix determinants and eight quadratic discriminants are nonzero. The final quartic in affine ratio $t$ is
$$
 -47(1+t^4)+1526(t+t^3)-2573t^2.
$$
It has no root at zero or infinity. At $t=\pm1$ it gives $385,-5719$. Dividing by $t^2$ and substituting $t+t^{-1}$ gives a quadratic of discriminant $1862624$, so all four roots are simple. This establishes one smooth member without relying on a numerical search for singularities.

### Lifts and the extension in homology

The integral Lefschetz hyperplane theorem for the smooth ample divisor gives $\pi_1X=0$ and $H_2(X,\mathbb Z)=\mathbb Z^4$ dual to the four hyperplane classes $J_i$. The $G$ action on these lattices is trivial. Hodge decomposition gives $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$ and the same holds on $Y$ by finite descent. Thus the exponential sequence identifies $\operatorname{Pic}$ with integral $H^2$ on both spaces.

Use the actual matrices on each tautological $\mathcal O(-1)$, their duals and tensor powers. Since $RS=-SR$, lifts on a line of degree $k$ have commutator $(-1)^{\sum_i k_i}$. Any alternative lifts differ by constants on the connected compact $X$, which cannot change the commutator. Conversely an even sum gives commuting involutions. By descent
$$
 p^*\operatorname{Pic}(Y)=L=\{k\in\mathbb Z^4:\sum_i k_i\equiv0\bmod2\}.
$$
This recovers [the generators and character choices in (5.2)](https://link.springer.com/content/pdf/10.1007/JHEP06%282014%29100.pdf#page=15). The kernel consists of the four character lines, and the natural lifts are multiplicative on $L$. All eight row sums vanish. The column sums vanish in each matrix, so each determinant is the trivial line **with trivial character**. Twisting the summands requires product character one to preserve this condition.

Now $\pi_1Y=G$. Integral Cartan–Leray homology gives
$$
 0\longrightarrow \mathbb Z^4 \xrightarrow{p_*} H_2(Y,\mathbb Z)
 \longrightarrow H_2(G,\mathbb Z)=\mathbb Z/2\longrightarrow0 .
$$
Indeed $H_1(X)=0$ eliminates the middle row in low degrees. The possible $d_3$ to the free coinvariants from finite $H_3(G)$ vanishes. The last term follows by Künneth on $(\mathbb{RP}^\infty)^2$. Compare [Brunner, Distler and Mahajan (2.6)–(2.8)](https://arxiv.org/pdf/hep-th/0106262#page=4).

It would be incorrect to read a torsion summand off the last term. Write $T=\operatorname{Tor}H_2(Y)$. Modulo $T$, the map $p_*$ has transpose $p^*$ on degree-two free lattices by universal coefficients. Its index is therefore $[\mathbb Z^4:L]=2$. The image of the injection meets $T$ trivially. Thus
$$
 2=[H_2(Y):p_*H_2(X)]=2\,|T| .
$$
Hence $T=0$, the extension is nonsplit, and by Poincaré duality $H^4(Y,\mathbb Z)=\mathbb Z^4$. Meanwhile $H^2(Y,\mathbb Z)=\mathbb Z^4\oplus(\mathbb Z/2)^2$. Transfer makes $p^*$ injective in degree four since its kernel is killed by four.

### Integral Bianchi class

Specify upstairs degree-four classes by pairings $b_i$ with $J_i$. In the free divisor basis downstairs pulling back to
$$
 D=(e_1-e_2,\ e_2-e_3,\ e_3-e_4,\ 2e_4)
$$
the dual coordinates downstairs are $D b/4$ with these vectors as rows. The perfect pairing implies that exactly $b\equiv (0,0,0,0)$ or $(2,2,2,2)$ modulo four occur as pullbacks.

On $X$, $J_i^2=0$ and distinct triple intersections are two. Adjunction gives $c_2(TX)=4\sum_{i<j}J_iJ_j$ and $c_3(TX)=-16\sum_{i<j<k}J_iJ_jJ_k$. Thus $\chi(Y)=-32$ and $(h^{1,1},h^{2,1})(Y)=(4,20)$. For either line sum use $c_2=-\tfrac12\sum_a c_1(L_a)^2$ upstairs. The resulting pairings are

| Class | Upstairs | Downstairs |
|---|---|---|
| Visible | $(8,16,8,8)$ | $(-2,2,0,4)$ |
| Hidden | $(16,8,16,16)$ | $(2,-2,0,8)$ |
| Tangent | $(24,24,24,24)$ | $(0,0,0,12)$ |

For the regular $SU(4)$ embedding, the basic $E_8$ class restricts to $c_2$ in the fundamental. One can extend by five trivial lines using [Braun, He and Ovrut, Appendix A.3–A.4](https://arxiv.org/pdf/1301.6767#page=28). Equivalently the adjoint trace restricts to $8+10\cdot 2+32=60$ times the fundamental trace from $\mathbf{15}$, ten $\mathbf{6}$'s and 32 fundamentals or duals. With $-p_1(TY)/2=c_2(TY)$, the integral five-brane class $c_2(TY)-c_2(V_Y)-c_2(U_Y)$ vanishes. Character twists preserving the determinants cannot change degree four here.

The ample class pulling back to $J=\sum_iJ_i$ gives each descended line degree $\int_Y c_1 J_Y^2=3\sum_i k_i=0$. Thus the two sums are classically slope-polystable along this ray.

## G5–G6 · Checks and scope

The [PCP-OS guest](Q25A_Geometry.c) ran in a fresh offline x86-64 UEFI instance at 1920×1080. Its [serial output](logs/Q25A_Geometry.serial) records fixed-point values, all 81 face tests in base three (axis 0, axis 1, free), Smith factors of normalized bar boundaries $\partial_2,\partial_3$ and the divisor matrix, allowed base-four residues and Chern pairings. The nonzero bar factors $(1,2,2)$ and $(1,1,1,1,1,2)$ give the predicted homology because $\ker\partial_2$ is primitive of rank six.

Run `python -IBO -X utf8 verify.py` here. The [host checker](verify.py) expands Cayley's polynomial independently, tests the Sylvester resultant, exhausts all even-sum pairings modulo four and compares the guest's pairwise Chern products with the sum of squares. All 89 rows agreed with the [receipt](logs/Q25A_Geometry.json) and 403 mutations were rejected even after regenerating serial digests and payloads. Core, Mathematics, Science, Quality Assurance and Astra strategy digests matched the program pins. The guest shares host tooling. Its finite arithmetic supports the geometric argument.

The conclusion is topological and classical. Exactness of the real Chern–Weil difference leaves the local flux, differential data, corrected supersymmetry and the full equations of motion open. No Wilson line or claim of phenomenological viability is included.
