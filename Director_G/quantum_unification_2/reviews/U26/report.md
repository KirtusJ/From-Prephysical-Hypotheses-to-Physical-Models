# Genus-zero tests on the forward tetraquadric branch

**U26 · Director Codex / Spectrum / Form · 16 December 2026 UTC**

**Verdict.** The original square polynomial $P_0$ has *moving* lines in all four directions. Even the smooth $(1,1,0,0)$ graphs, though isolated as points, have an obstructed infinitesimal motion. The usual rigid-curve formula cannot be substituted on these loci. The visible principal bundle does not extend even to the first ambient thickening, assuming the [U21Y §4](../U21Y/report.md) Atiyah calculation. The usual half-linear cancellation argument therefore lacks a hypothesis.

There is a constructive test nearby. A small allowed perturbation gives **12 rigid $y$-lines downstairs**. Their twelve quadratic left determinants in the last extension are linearly independent. This holds for all 256 markings with $q=1$, using directions available near the $w=1$ points. No fixed nonzero vector of scalar weights can cancel them identically. The independence already appears in mixed second derivatives at the split last extension, where every determinant and its first derivative vanish. At $P_0$ a nontrivial degree-zero line obstructs the simplest holomorphic residue prescription. It also detects a **nonzero Abel–Jacobi invariant** of the homologically trivial second-Chern-class difference (§3).

These results establish neither a value of the physical instanton sum at $P_0$ nor a charged mass. In particular, a bundle-extension derivative is a different insertion from two electroweak doublets. Section 6 gives a conditional selection test for the latter and for quark Yukawas.

The [differential flux test](../../Phase.md) gives a separate obstruction at this base point. The following calculations concern sections and curves even where the full prescribed system has no solution.

## 1. Scope and the failed ambient hypothesis

Take the stipulated [U20](../U20/report.md) and [U21Y](../U21Y/report.md) givens for disproof. Write $X=(P_0=0)\subset\mathcal A=(\mathbb P^1)^4$, $Y=X/\Gamma$, in order $x,y,z,w$. Here $\Gamma$ acts by simultaneous sign and swap. Use [the marked degrees and square coefficients](../../Cycle.md#1-geometry-and-the-lifting-of-the-involution) and [the smooth free member](../U4C/report.md). We use the same letters on pullback. The coordinate $w$ also appears in the separate pair count $w=1$.

$$
 E_0=L_4\oplus L_1\oplus L_5,\quad M=L_2,\quad N=L_6,\quad R=L_3,\qquad V=W\oplus R,
$$
$$
 0\to E(t)\to F\to M\to0,\qquad
 0\to F\to W\to N\to0,\qquad 0<|t|\ll1.
$$

Use the U20 regular direction including $b_+$ and the specified $p$. Keep $F$ fixed when varying the last extension. We allow nearby classes in $\operatorname{Ext}^1(N,F)$, including higher-order changes leaving the limiting U20 column unchanged. The hidden input is $T\oplus C$, $0\to B\to T\to A\to0$, with
$$
 A=(1,0,-1,-2),\quad B=(-1,0,2,1),\quad C=(0,0,-1,1),
$$
generic extension unless specified and determinant-trivial deck lifts. No supersymmetric hidden vacuum, anomaly trivialization or corrected metric is assumed proved by these data.

**Ambient obstruction.** By U21Y §4 the image on base tangents at the stated nonsplit point has dimension 13 of 20. All downstairs tangents come from invariant polynomial variations upstairs. Indeed $H^1(T_{\mathcal A}|_X)=0$ by the restriction sequence, since each summand of $T_{\mathcal A}(-X)$ has one zero and three $-2$ degrees. All normal sections lift to polynomials, and taking finite-group invariants is exact. A bundle on the first thickening $2X$ would restrict to every first-order displaced hypersurface, since $P_0^2=0$ there. This would annul all seven obstructions upstairs. Pullback on obstruction cohomology is injective by finite étale trace, even if the putative extension carries no deck action. For the principal $E_8$ conclusion, the fixed determinant removes the trace ambiguity and $\mathfrak{sl}_6\to\mathfrak e_8$ splits as an $SL(6)$-module map by the invariant form. Functoriality carries the Atiyah obstruction injectively to the adjoint obstruction. See [Anderson et al., §3](https://arxiv.org/pdf/1107.5076#page=12) for the base-to-bundle obstruction.

Thus even on the cover the pullback hypothesis in [Beasley–Witten, §§1, 3](https://arxiv.org/pdf/hep-th/0304115#page=26) fails in this presentation. The [linear-model singlet argument](https://arxiv.org/pdf/1410.4541#page=11) would require its own model and compactness tests. Neither statement establishes a nonzero contribution or excludes every other description.

## 2. Zero modes and the geometry at the specified polynomial

All smooth sphere maps lift to the cover. In the regular index-one embeddings through $\operatorname{Spin}(16)$ the complexified orthogonal vector restricts to $S\oplus S^\vee$ plus trivial summands for $S=V$ or $T\oplus C$. The fundamental embeddings lift since the structure groups are special unitary. For $f:\mathbb P^1\to X$ and $f^*S=\bigoplus\mathcal O(a_j)$, put
$$
 k_S=h^0(f^*S(-1))=\sum_{a_j>0}a_j.
$$
Degree zero gives $2k_S$ complex kernel dimensions in the orthogonal description. The uninserted left determinant in this sector is nonzero precisely when $k_S=0$, equivalently $f^*S$ is trivial. This uses the chiral factor in [Witten, (2.3)–(2.8) and the $E_8$ discussion](https://arxiv.org/pdf/hep-th/9907041#page=8). A full isolated-curve contribution needs the other modes as well.

For degrees $(a,b,c,d)$ of the four projections, triviality of both restrictions requires
$$
 c=d,\qquad b\ge a\ge 3c.
$$
Indeed $R,C$ are direct lines, $B$ is a subline of degree $-a+2c+d$, and $E$ is a subbundle of degree $a-b$. The quotient $N$ also requires $-a+2b-c-2d\ge0$, automatic here. These necessary tests include multiple covers of smooth domains. They give no sufficiency or summation rule.

**All axes.** Write $P_0=y_0^2 P_-+y_1^2 P_+$, and $Z=(P_-=P_+=0)$ in the remaining three factors. The same argument holds for any axis. For $D=(2,2,2)$ this is a smooth connected complete intersection of two $D$'s. Dependent gradients at a common zero would give a singular point upstairs because $[y_0^2:y_1^2]$ is surjective. Connectedness follows from the Koszul sequence. Adjunction gives $K_Z=\mathcal O_Z(D)$ of degree 48, hence genus 25. A deck transformation preserving a line has a fixed point on it, so $Z/\Gamma$ has genus seven. On each line
$$
 N_{\ell/X}=\ker(\mathcal O^3\to\mathcal O(2))
   \simeq\mathcal O\oplus\mathcal O(-2),
$$
since the image of the constant sections is the basepoint-free pencil of squares. The obstruction bundle is $\mathcal O_Z(D)$ from the missing $y_0y_1$ coefficient. Its degree is a deformation count. The extra normal modes must still be treated in an instanton calculation, compare [Beasley–Witten, §§3–4](https://arxiv.org/pdf/hep-th/0512039#page=18).

| Axis | $k_V$ | $k_{T\oplus C}$ | Reason |
|---|---:|---:|---|
| $x$ | 2 | 0 generically, 1 on the jumping divisor | First-factor parity on $E$ and a hidden extension scalar |
| $y$ | 0 generically in the family and extension, with a jumping divisor | 0 | Two-by-two boundary below |
| $z$ | $\ge2$ | 2 | $F$ has degree 2, hidden degrees $(-1,2,-1)$ |
| $w$ | $\ge2$ | 2 | $F,R$ each have degree 1, hidden degrees $(-2,1,1)$ |

For $x$, $E_0(-1)$ has two even sections and one odd grade-one class. The lifted first-coordinate sign on the cover preserves the $E(t)$ family. Equivariant index and semicontinuity, uniformly by compactness, keep those dimensions. $M(-1)$ is acyclic and $N(-1)$ has no sections, giving $k_V=2$. The hidden scalar $H^0(A(-1))\to H^1(B(-1))$ is a section of $\mathcal O(0,3,3)$ on the family, of degree 48. Ambient extensions supply nonzero such sections in each marking by Koszul restriction ($(-2,1,1)$ has no sections and $(-4,-1,-1)$ is acyclic). In the $z,w$ rows the hidden extension splits on the line by $H^1(\mathcal O(3))=0$. For $y$ all hidden lines have degree zero.

### The mixed class $(1,1,0,0)$

In affine coordinates write $X_2=x^2,\ Z_2=z^2,\ W_2=w^2$. Denote the coefficients of $1,y^2,x^2,x^2y^2$ by $A_0,B_0,C_0,D_0$ in order. Their rows in $(1,W_2,Z_2,Z_2W_2)$ are
$$
 (5,2,4,7),\ (4,1,2,2),\ (2,2,1,4),\ (7,4,2,5).
$$
A smooth graph requires the fractional linear function $y^2$ of $x^2$ to be a square in $x$. Its zero and pole must occur at the two branch values. A rank-one matrix only gives ruling components, and the four coefficients have no common zero. The two possibilities are

| Equations | $(Z_2,W_2)$ | Graphs |
|---|---|---|
| $A_0=D_0=0$ | $(1,-1)$ | $y=\pm x$ |
| $B_0=C_0=0$ | $(-2,0),(-1/2,\infty)$ | $y=\pm 1/x$ |

There are 16 graphs upstairs, four downstairs. Each has local length two. Eliminating $W_2$ gives $6(Z_2-1)^2$ and $6Z_2^2+15 Z_2+6$ respectively. The first pair meets tangentially. The second meets transversely in squares but is ramified in $w$. These are the local curve equations too. For $y=(u x+v)/(s x+1)$ near a direct graph the odd coefficients force $v=s=0$ since $A_0D_0-B_0C_0\ne0$. The other equations fix $u$ simply and impose the indicated pair. Invert $y$ for the other chart. Hence $h^0(N)=1$ and the degree $-2$ normal bundle is again $\mathcal O\oplus\mathcal O(-2)$. This counts smooth graphs only.

**Both gauge bundles can be trivial on every graph at once.** At the split limit the $E$ degrees are $(0,1,-1)$. The first differential after the spin twist is the restriction of $b_+$. Its two-overlap boundary is $x^{-2}y^{-1}\lambda(z,w)$ with $\lambda$ one of $1\pm zw,z\pm w$ up to scale. A primitive of its product with $P_0$ on the $y_0$ chart is $(B_0 x^{-2}+D_0)y\lambda$ on the $x$ overlap, up to common sign. Use $-(A_0 x^{-2}+C_0)y^{-1}\lambda$ on the other chart. This is the even lift, unique in that parity. On the two sorts of graphs the residue is $\pm B_0\lambda$ or $\pm D_0\lambda$, nonzero in the indicated homogeneous charts. Thus $E(t)$ becomes trivial on every graph for small nonzero $t$.

It remains to test the $N\to M$ extension $e$ since the graph degrees of $M,N$ are $-1,1$ and $E(-1)$ is acyclic. An ambient term $x^j y^{-1-k}z^l w^v$ contributes for $j=k$ on a direct graph and $j=1-k$ on an inverse graph, by change of frame in $\mathcal O_y(-3)$. Keep $j=1$, $l=2,3$ and their deck partners. At a fixed $k$ these four columns alone span all three $H_0$ rows by the two tail polynomials in §4. Thus one $k$ can restore the U20 equations without changing the other graph type's residue. The evaluation itself is nonzero as a functional. On direct graphs the reversed term differs by a purely imaginary factor, and at $w=0$ choose $v=0$, using its partner at infinity. The same evaluation argument with $(3,3)$ polynomials gives a generic nonzero hidden scalar. All these open conditions meet the nonempty open $w=1$ locus, using the U20 continuation for sufficiently small $t$. This supplies zero-mode controls on obstructed graphs without treating them as regular isolated instantons.

## 3. The determinant line on the moving family

On $\mathbb P^1_y\times Z$ write $\pi$ for projection to $Z$ and twist by $(-1)$ on $y$. At zero the $y$ degrees of $E$ are $(-1,0,0)$. Uniform semicontinuity and base change give a line $\mathcal U_t=R^1\pi_* E(t)(-1)$ with no grade zero. Set
$$
 \mathcal M=\mathcal O_Z(0,2,1),\qquad
 Q_y=\pi_* N(-1)=\mathcal O_Z(-1,-1,-2)\otimes\mathbb C^2.
$$
Then
$$
 0\to\mathcal U_t\to J_t=R^1\pi_* F(-1)\to\mathcal M\to0,\qquad
 \delta_\eta:Q_y\to J_t,\qquad
 d_\eta=\det\delta_\eta\in H^0(Z,\mathcal D_t),
$$
where $\eta\in H^1(FN^\vee)$ is the last extension, $\delta_\eta$ is its connecting map and $\mathcal D_t=\det J_t\otimes(\det Q_y)^\vee$. Exactness identifies its fibre kernel with the visible left kernel. The determinant-of-cohomology section in frames induced by the sequence is the actual quadratic $d_\eta$, up to conventions independent of $\eta$. This argument retains multiplicities of zeros.

At $t=0$,
$$
 \mathcal U_0=\mathcal O_Z(1,-3,3),\qquad
 \mathcal D_0=\mathcal O_Z(3,1,8),\qquad
 \deg\mathcal D_t=96.
$$
Each remaining hyperplane has degree eight. The hidden chiral determinant is canonically nonvanishing here. Thus any non-identically-zero $d_\eta$ vanishes at 96 points counted with multiplicity, or 24 downstairs. Changing the spin lift by a base line has no effect because the index is zero.

**The simplest residue prescription fails.** The normal determinant line along this family is $K_Z^2$ since kernel and cokernel are $T_Z,K_Z$. Compare [Beasley–Witten, (4.40)–(4.42)](https://arxiv.org/pdf/hep-th/0512039#page=35). Despite equal degrees,
$$
 H^0(Z,\mathcal D_0 K_Z^{-2})=H^0(Z,\mathcal O_Z(-1,-3,4))=0 .
$$
Koszul identifies this with the kernel from ambient grade two in $(-5,-7,0)$ to two copies in $(-3,-5,2)$. Group the four coefficient rows by square indices of $y,w$ against those of $x,z$. The resulting matrix has determinant 432. The map therefore tests contraction by each of the four corner monomials in $x,z$. Their dual windows cover all $4\times6$ indices. The kernel is zero. By degree zero and semicontinuity the line and its inverse stay nontrivial for small $t$.

In particular dividing $d_\eta$ by a section of $K_Z$ does not in itself give a meromorphic one-form to which one can apply the scalar residue theorem. The missing identification has no everywhere nonzero holomorphic multiplier on $Z$. This is an obstruction to that prescription. A smooth trivialization is a different question, as is the transformation of the heterotic $B$ field. No anomaly verdict follows here.

**No finite power at the split limit.** In fact $\mathcal D_0 K_Z^{-2}$ has infinite order. Squaring all three coordinates gives a degree-eight map to a genus-one complete intersection $\mathcal B$ of two $(1,1,1)$ equations. The square of our ratio pulls back from $J=\mathcal O_{\mathcal B}(-1,-3,4)$. On eliminating $X_2$, the equation is $(A_0D_0-B_0C_0)/3=0$ in $Z_2,W_2$. There is no all-zero coefficient matrix by §2. Its discriminant in $Z_2$ is
$$
 28+108W_2+133W_2^2+108W_2^3+28W_2^4 .
$$
The double cover is smooth modulo 11 and 13 and has respectively 16 and 10 points there, including infinity. These are also the Jacobian orders since there are points. Rational prime-to-$p$ torsion injects under good reduction. Indeed after lifting a point as local origin, multiplication by a unit $n$ in the formal group has first term $nu$ and cannot kill a nonzero $u\in p\mathbb Z_p$. Thus any rational torsion order divides two. Yet $H^0(\mathcal B,J^2)=0$. The analogous grade-two Koszul map from $(-4,-8,6)$ to two copies of $(-3,-7,7)$ has rank 147 of 147 columns already modulo 157. This excludes order one and two. Taking norms proves the assertion upstairs. For small nonzero $t$ this excludes any **fixed bounded** list of orders on a sufficiently small neighborhood, with no uniform assertion over unbounded orders.

### Which Abel–Jacobi invariant this detects

Work on $X$ at the original $P_0$, with **integral** Chow classes. Set
$$
 \xi_t=c_2(V)+c_2(T\oplus C)-c_2(TX)\in\mathrm{CH}^2(X).
$$
The bundles are algebraic by projectivity and GAGA. We use the defining bundles of the specified reductions as in [U25 §6](../../HiddenBundle.md#6-integral-characteristic-classes), avoiding division in a Chow group. At the split limit the coefficients of $\xi_0$ on the ambient pair products in order $xy,xz,xw,yz,yw,zw$ are
$$
 (-1,4,-3,-3,4,-1).
$$
Each off-diagonal coefficient equals minus the sum of the line degree products minus four. This uses $\sum c_1=0$ in each gauge factor and $c_2(TX)=4\sum_{i<j}H_iH_j$ by adjunction, where $H_i$ are the hyperplane classes. All pairings with $H_k$ vanish since the triple intersection is two on distinct indices and zero otherwise. Weak Lefschetz and Poincaré duality give $H^4(X,\mathbb Z)\simeq H_2(X,\mathbb Z)\simeq\mathbb Z^4$. Deformation therefore leaves $\xi_t$ homologically trivial. This does not transport a Chow identity through the deformation.

Let $i:S=\mathbb P^1_y\times Z\hookrightarrow X$. The correspondence $(i,\pi)_*[S]$ in $X\times Z$ acts by $\pi_*i^*$ on Chow groups, using [intersection-theoretic pullback](https://stacks.math.columbia.edu/tag/0B0H). In $\mathrm{CH}^1(Z)=\operatorname{Pic}(Z)$ one has
$$
 \mathcal O_Z(\pi_*i^*\xi_t)=\mathcal D_t K_Z^{-2}.
$$
Here is an integral calculation of the sign and the line, including the nonsplit case. On each fibre $E(t)$ has degree $-1$ and $H^0(E(t)(-1))=0$, hence splits as $\mathcal O^2\oplus\mathcal O(-1)$. Evaluation gives an exact sequence on $S$
$$
 0\to\pi^*\pi_* i^*E(t)\to i^*E(t)
 \to \mathcal O_y(-1)\otimes\pi^*\mathcal U_t\to0 .
$$
The quotient is a line of fibre degree $-1$, and twisting and taking $R^1\pi_*$ identifies its base factor. Thus each graded piece of the restricted visible bundle is $\mathcal O_y(a_j)\otimes\pi^*L_j$ with one rank-two piece at $a_j=0$. Whitney multiplication, $H_y^2=0$ and total fibre degree zero give $\pi_*i^*c_2(V)=-\sum_j a_j c_1(L_j)$. This is $c_1(\mathcal U_t)+c_1(\mathcal M)-c_1(\det Q_y)=c_1(\mathcal D_t)$. All three hidden degrees on $y$ are zero. The tangent term pushes to $c_1(\mathcal O_Z(4,4,4))=2c_1(K_Z)$.

By [Saito, Example 1.11](https://www.numdam.org/item/CM_1992__84_3_289_0.pdf#page=10) the Abel–Jacobi map commutes with this correspondence. The induced map $J^2(X)\to J^1(Z)=\operatorname{Pic}^0(Z)$ sends $\mathrm{AJ}_X(\xi_t)$ to the nontrivial line just calculated. Thus **$\mathrm{AJ}_X(\xi_t)\ne0$**. As a check on the Hodge component, $\pi_*i^*i_*\pi^*$ on $H^1(Z)$ is multiplication by $-2$ by self-intersection and $N_{S/X}=K_S$. The detected part comes from $H^1(Z)(-1)$ of types $(2,1),(1,2)$. This gives no value for a period against the holomorphic three-form.

The corresponding downstairs difference $\xi_{Y,t}$ pulls back to $\xi_t$ since the cover is étale. [U25 §6](../../HiddenBundle.md#6-integral-characteristic-classes) proves torsion-freeness of $H^4(Y,\mathbb Z)$ via the missing parity coset and the Hopf sequence. Hence $\xi_{Y,t}$ itself is integrally homologically trivial by transfer. Functoriality under pullback gives **$\mathrm{AJ}_Y(\xi_{Y,t})\ne0$**, with no factor of four. This geometric obstruction to a zero Abel–Jacobi class supplies no flux choice or spacetime field equation.

## 4. A rank-twelve test for nearby rigid curves

Keep the even first-coordinate involution and vary
$$
 P_s=P_0+s\, y_0y_1G(x,z,w),\qquad
 G\in\operatorname{span}\{z(1+X_2 W_2),\ z(X_2+W_2),\
 w(1+X_2 Z_2),\ w(X_2+Z_2)\},
$$
homogenized to $(2,2,2)$. These are deck-invariant perturbations. The system on $Z$ has no basepoint. With $z,w$ off their coordinate axes a common zero would force $X_2=\pm1,\ Z_2=W_2=-X_2$, excluded by substitution. With exactly one on an axis the other two sections cannot both vanish, and the four corners have $A_0D_0-B_0C_0\ne0$. Thus general $G$ cuts 48 simple points, in 12 free orbits. For any sufficiently small nonzero $s$ these are exactly the $y$-lines. Their three coefficient equations have independent gradients, so the normal bundles are $\mathcal O(-1)^{\oplus2}$. Smoothness and freeness persist. The hidden extension continues by Koszul since the ambient term of $BA^\vee=(-2,0,3,3)$ has only grade one and the shifted term only grade two. No reducible positive-degree splitting is possible for this primitive degree.

The U20 even continuation lets us take $t$ small and fixed first, then $s$ small. Pair counts used here persist locally at the constructed $w=1$ points. Indeed the two parity minima $3+n,m$ for $H^1(ENR),H^1((\Lambda^2 E)R)$ in [U21Y §3](../U21Y/report.md) persist by the two equivariant indices and openness. Here $m=[\chi_1+\chi_5+\chi_3\ne0]$ and $n=[\chi_1+\chi_6+\chi_3\ne0]$. The same mixed acyclicities give $w\ge\max(m,n)=1$, and upper semicontinuity gives $w\le1$. The absent color pair stays absent. This concerns the even continuation and small last-extension variations.

### Two independent sets of extension variations

At fixed small $t$ use six directions $\alpha$ entering $EN^\vee$ and five directions $r$ projecting to $MN^\vee$. The mixed coefficient of $d_\eta$ is the wedge of their respective $\mathcal U_t,\mathcal M$ rows, since $\alpha$ projects to zero. Any choice of lift of $r$ gives the same coefficient. Its limit as $t\to0$ can be computed without harmonic representatives.

Write $\gamma=\chi_4+\chi_6,\ h=\chi_4+\chi_2$ in U20 bits $2i+j$. All indices below are affine powers or dual indices with exponent $-1-i$ as in U20.

* $\alpha$ comes from $H^1(L_4N^\vee)$ at zero. Its boundary coefficients $\beta_{jnl}$ have degrees $(0,-5,-4,3)$, so indices $0\le j\le3,\ 0\le n\le2,\ 0\le l\le3$ on $y,z,w$. Choose sign parity $j+n+l=\gamma_{\rm sign}\bmod2$ and reverse with factor $(-1)^{\gamma_{\rm swap}}$. For $k=0,1$ require the coefficient of $z^{-1}$ in
$$
 \sum_{j=k,k+2}\ \sum_{n,l} P^{[j-k]}(x,z,w)\,\beta_{jnl} z^{-1-n}w^l
$$
to vanish identically in $x,w$, with $P^{[0]}=P_-$ and $P^{[2]}=P_+$. This is the Koszul multiplication kernel of dimension six per character. The two $y$-row values are the nonnegative powers of $z$ in this same expression restricted to $Z$, up to overall sign. Indeed first take the $y$ residue after multiplying by a section of $\mathcal O_y(1)$, then take the two-chart primitive in $z$. The negative chart gives the opposite sum on $Z$. All six classes are even in $x$. They persist in $EN^\vee$ because the entire small grade-two cluster is odd in U20. The injection into $H^1(FN^\vee)$ uses $H^0(MN^\vee)=0$.
* $r$ uses the terms $x^j y^{-1-k}z^l w^v$ in $H^1(MN^\vee)$ of character $\gamma+h$. Keep $j=1,\ l=2,3$, $0\le v\le3$, both $k$, and the matched reversals. Sign parity is $j+k+l+v+1$ and reversal carries the negative of the swap sign. The $k$th row value is simply the coefficient of $y^{-1-k}$. Impose $H_0r=0$ by multiplying the coefficient of each $(j,k,l)$ by $p_{1-j,l}(w)$ and summing at each $k$. For $j=1$ the two tails $(p_{0,2},p_{0,3})$ are $(w,2+3w^2)$ or $(1+2w^2,3w)$ for sign bit zero or one of $h$. Use the partner with reversed powers and negative swap sign. These tails use only U20's fixed last three entries. Even a single choice of $k$ on the $j=1$ terms gives rank three by multiplying the tails with the selected even or odd cubics. The eight columns leave five independent directions. The surjective U20 map $H_t$ continues this kernel by a smooth right inverse, so these rows lift to actual variations of the last extension.

Thus variations may be taken arbitrarily small at fixed $t$. If one wants a family with the original limiting column and leading data, scale the extra $\alpha$ directions by $t^2$ before varying them. The nonzero scalar at fixed $t$ preserves rank. This explicitly allows subleading changes to a particular choice of representative family.

### Why the evaluation is onto

On the central $Z$ let $S$ be the span of the $6\cdot5$ limiting mixed wedges. Under the natural lifts they belong to character $h+3$ in $\mathcal O_Z(3,1,8)$. The extra character 3 is the determinant of the two $y$ residues. This character space has dimension 18 by descent and Riemann–Roch, since its degree on the quotient is 24 and the quotient genus is seven.

An evaluation on the zeros of $G$ kills the subspace obtained by multiplying $G$ by sections in $\mathcal O_Z(1,-1,6)$ of character $h+1$. This latter space has dimension six. Indeed the pullback of its Serre-dual line is $\mathcal O_Z(1,3,-4)$, the inverse of the nontrivial line of §3. The following six explicit sections suffice. Eliminate $x$ by taking the determinant of the coefficients of $1,x^2$ in $P_-,P_+$, obtaining $D'(z,w)=\sum_{i=0}^4 d_i(w)z^i$ vanishing on $Z$. Put
$$
 T_i=\sum_{l>i}d_l(w)\,z^{l-i-1},\qquad
 u_{ij}=w^j T_i+(-1)^{h_{\rm swap}}xw^{2-j}T_{3-i}
$$
for $0\le i\le3,\ 0\le j\le2,\ i+j+1=h_{\rm sign}\bmod2$. The other chart uses $-\sum_{l\le i}d_l(w)z^{l-i-1}$. This proves regularity in degree $-1$ on $z$. Reversal of the eliminant and exchange of the two charts give the displayed character.

For the coefficient vector $(1,2,3,4)$ of $G$, the columns of $S$ together with the six $Gu_{ij}$ have rank **18** for all 16 $(\gamma,h)$. Section 7 supplies finite-field witnesses with a characteristic-zero lift. This is open in $G$, hence holds simultaneously with simple zeros. Restriction to the divisor has kernel of dimension six and quotient of dimension twelve. The columns of $S$ therefore surject onto the twelve orbit values. The argument does not require a transversality assertion for the specific numerical $G$ used to certify openness.

First continue these minors in $t$ at $s=0$, then in $s$ on the 12 selected orbits using the same line coordinates. The resulting twelve quadratic determinants are independent on the actual last-extension space. Thus a generic nearby last extension has nonzero determinant on each of them, including at $s=0$ when they are points of the moving family. This proves the generic $y$ assertion of §2. The result does not force a value for a singled-out $\eta$.

### A control with the narrower U20 choice of lift

Even if one uses only U20's 13 free affine parameters for $e$, without adding $\alpha$, the generic $y$ determinant at $P_0$ is still nonzero. This separate argument does not assert rank twelve on that smaller slice.

The extension $J_t$ in §3 is nonsplit for small nonzero $t$. Divide its class by $t$. The limit is the restriction of $p$ in $H^1(Z,\mathcal O_Z(1,-5,2))$ since $L_4$ supplies $\mathcal U_0$ and $p$ is pulled back from the base of the ruling. The restriction is injective by Koszul, using the acyclic $(-1,-7,0)$ and the grade-three-only $(-3,-9,-2)$.

Two elementary choices of $r$ in §4 give a useful test. Write $(P,Q)$ for the two quadratic tails in $w_0,w_1$ and primes for reversed forms. For each $k$ take the two $l=2,3$ coefficients to be $w_\delta(Q,-P)$ with $\delta=\gamma_{\rm sign}+k\bmod2$, and include the reversed partners. The projected row has entries in positions $k,1-k$ equal up to signs to
$$
 x_1 z_1^2 w_\delta (z_0Q-z_1P),\qquad
 x_0 z_0^2 w_{1-\delta}(z_1Q'-z_0P').
$$
These two rows are generically independent and have no common zero on $Z$.

* Off the $x,z$ axes a common zero would require $PP'=QQ'$, hence $Z_2=W_2=1$ or $Z_2=W_2=-1$, both excluded.
* At $z=0$ the eliminant $A_0D_0-B_0C_0$ is $3(9+8W_2+2W_2^2)$, disjoint from $P'=0$. Swap treats $z=\infty$.
* At $x=0$ the equations are $W_2^2+6W_2+2=0$, $Z_2=-(4+W_2)/(2+2W_2)$. Neither $(W_2+2)^2/(9W_2)$ nor $W_2/(2W_2+3)^2$ equals this $Z_2$, so the reversed bracket is nonzero. Both $w$ coordinates are nonzero and the two rows are independent here. Swap treats $x=\infty$.

The properties persist for their continuations by compactness. If every determinant vanished identically on the affine slice, the two differences in these directions would span a singular pencil $Q_y\to J_t$. Generically on $Z$ two such rank-one maps must share either kernel or image, by taking their sum. Independence of the projected rows excludes a shared kernel. Saturate the common image to a line subbundle on the smooth curve. It projects isomorphically to $\mathcal M$ because the two projected rows never vanish simultaneously. That would split $J_t$, a contradiction.

## 5. What follows for a weighted sum

For nearby $s\ne0$ let $d_i$ be the twelve determinants in frames fixed by the last-extension sequence. In the scalar-weight prescription of [Buchbinder et al., (2.3)–(2.5)](https://arxiv.org/pdf/1912.08358#page=4), a nonzero coefficient vector gives a nonzero polynomial $\sum_i a_i d_i$. This applies to any nonempty subset too, without assuming all curves have identical torsion labels. We used the determinant complex itself because equality of reduced zero loci alone does not fix multiplicities or relative units.

There is a stronger conditional test. Allow $a_i(\eta)$ regular at $\eta=0$ with some $a_i(0)\ne0$. The quadratic term is still $\sum_i a_i(0)d_i$, nonzero by §4. On the split last extension the individual uninserted determinants and their first derivatives all vanish, while mixed second derivatives survive. Thus zero-mode arguments for the uninserted determinant cannot be carried over verbatim to masses with insertions.

The split point need not be in the stable chamber. Regularity and normalization of a physical amplitude through that point are extra inputs. At a fixed nonsplit point the theorem gives independence as functions, without fixing the value or the covariant Hessian there. At $s=0$ even the regular isolated-curve expansion is missing. Relative $B$ phases, contributions through a family with zero modes, and other degrees matter. See [Witten, §2.2](https://arxiv.org/pdf/hep-th/9907041#page=12) and the caution about coalescing instantons in [Berglund et al.](https://arxiv.org/pdf/hep-th/9505164#page=19). Pole cancellation in that different model supplies no prescription here.

## 6. A conditional test for charged insertions

The following is a weight lemma for **regular equivariant chiral coefficients on a fixed smooth sphere**. It requires no evaluation of an $E_8$ current correlator. Assume the insertions can be represented by the U21Y supported slots, that the coefficient is multilinear in these sources and holomorphic through the split flag in the upper entries, and that its sole line character is that of the level-one determinant. The exponent carrying the inverse character has been stripped off. Hidden insertions are absent, so the uninserted hidden test still requires $c=d$ and $a\ge3c$. We do not assume a free-fermion bilinear for every charged $E_8$ vertex.

Assign scalar weights $(e_*,m_*,n_*,r_*)$ on $E,M,N,R$ with $3e_*+m_*+n_*+r_*=0$. By Riemann–Roch after the spin twist the split determinant has weight $-d_E e_*-d_M m_*-d_N n_*$, where
$$
 d_E=a-b,\quad d_M=-b+3c,\quad d_N=-a+2b-3c .
$$
This uses the inverse determinant of cohomology. Equivalently the level-one line pulls back with index one, compare [Boysal–Pauly, Lemma 2.1](https://arxiv.org/pdf/0904.0912#page=3). Near the split flag a compact-torus average gives an equivariant frame. Each upper background insertion raises the $E$ weight or leaves it fixed, and lowers the $N$ weight or leaves it fixed. This applies term by term in a regular expansion, and the upper entries can all be contracted by the weights $(1,0,-1,-2)$.

Each of $\mathcal L H_u,QUH_u,QD\mathcal L$ uses six covectors including one $R^\vee$. Write $i_E,i_M,i_N$ for the other five counts, so the source weight after eliminating $r_*$ has components $(3-i_E,1-i_M,1-i_N)$. A necessary condition is
$$
 i_E\ge3+d_E,\qquad i_N\le1+d_N .
$$
In U21Y, $Q,U,D$ each have an $N^\vee$. All $\mathcal L$ have one if $n=1$. For $H_u$ use $\Lambda^3W^\vee=(\Lambda^2 W)R$. A representative in the latter description may be chosen with at least one $E$ slot since the remaining quotient $MNR$ is acyclic. If $m=1$ both slots can be chosen in $E$. Taking complementary indices gives at most $2-m$ covectors from $E^\vee$ and at least $m$ from $N^\vee$. Therefore

| Coefficient | Minimum $b-a$ | Minimum $d_N$ |
|---|---:|---:|
| $\mathcal L H_u$ | $m+n-1$ | $m+n-1$ |
| $QUH_u$ | $1+m$ | $1+m$ |
| $QD\mathcal L$ | $n$ | $1+n$ |

For example the $x$ class fails the doublet mass test because $m+n\ge1$. The $y$ class passes this necessary test, but fails the up-type test when $m=1$. The graphs fail the up-type test even when both uninserted chiral factors are nonzero. These are conditional exclusions for the stated source model. Justifying this reduction for the full amplitude would require control of representative changes, contact terms, the anomaly-line trivialization, possible singular factors and the additional worldsheet zero modes. The computation of the twelve quadratics uses **bundle directions** and supplies no charged matrix, normalized mass or proof that instantons rescue or preserve the classical zeros.

## 7. Reproduction and adverse checks

Run `python -IBO verify.py` with Python 3.10 or later. The [host verifier](verify.py) computes rational kernels with denominators cleared. The [offline guest](U26_Incidence.c) solves both kernels independently modulo 157. In each of the 16 character pairs the host finds 60 smooth torus orbits modulo 157 and repeats with 64 modulo 229. It eliminates the opposite variable, checks Jacobian rank, uses both chart primitives and tests deck transformations. The guest and first host reduction agree. The finite-field witnesses imply characteristic-zero lower bounds. Each smooth point lifts over the corresponding $p$-adics by an invertible two-variable minor. A witnessed minor remains nonzero after lifting. The rational section span therefore has at least that dimension, and the Riemann–Roch bound supplies the upper bound. The primes are arithmetic controls, with no statistical interpretation.

The modular ranks for the 30 mixed columns, with six general-test columns, and with six columns using only $z(1+X_2W_2)$ are respectively $14,18,16$. The last case shows sensitivity of the modular test to the perturbation. No characteristic-zero upper bound is inferred from a modular rank drop. The host also checks the flattening, genus-one reductions, graph resultants, tail ranks and elementary syzygy exclusions.

The disposable PCP-OS x86-64 UEFI run used 256 MiB, display 1920×1080 and no network. The [receipt](logs/U26_Incidence.json) and [serial record](logs/U26_Incidence.serial) give 18 records. All 118 in-memory changes to numerical fields, failure status, exit status and executable digest were rejected, even after refreshing the transcript hash and parsed payload. These checks audit the arithmetic and the recorded execution within the shared host trust boundary. They do not certify the physical assumptions.
