# Positive extensions of the two-pair deformation

**U45 · Director Codex / Vertex · 16 December 2026 UTC**

**Result.** Take the moving base of [U43](../../Symmetric.md), integrable opposite-root pairs and vanishing total differential period as given. For every sufficiently small nonzero real $t$ there are additional integrable charged deformations on those same fibers, with new harmonic inputs of size $O(t^2)$, with four properties.

1. The total period still vanishes **exactly**. No new symmetry of the extensions is required.
2. The massless visible Lie algebra after the leading axion gaugings is precisely $\mathfrak{su}(3)_{\rm color}\oplus\mathfrak u(1)_Q$. Even a mixed visible-hidden extra Abelian current is excluded. Some hidden currents remain.
3. The leading loop-shifted Abelian moments admit strictly positive weights for the chosen nonzero entries. The two opposite pairs keep their prescribed holomorphic products. A specified local Kähler model realizes this balance.
4. The classical holomorphic losses remain two up and one down. Thus this branch still has massless quark pairs.

There is also an ordinary Hermitian–Yang–Mills (HYM) realization and a local extension to the C and I equations of [U24](../../Coupled.md) at the displaced classical polarization in §5 with **zero loop coefficients**. The loop-shifted result is a separate moment calculation. Its use in corrected field equations has additional hypotheses. No rank for an unevaluated higher obstruction map, smooth choice of its kernels, ten-dimensional loop solution or phenomenological fit is assumed.

## 1. Supports

Use the $E_8\oplus E_8$ orthonormal coordinates, B columns $V,H_{\rm hid}$ of [U29](../U29/report.md), and the smooth free starting member of U43. In the rest of this note write $D=H_{\rm hid}$, reserving $H$ for a root. In cover units the flux matrices, padded with zeros, are
$$
 V=\begin{pmatrix}
 -1&-1&0&2\\-1&-1&2&0\\0&1&-1&0\\0&1&0&-1\\2&0&-1&-1
 \end{pmatrix},\qquad
 D^t=\begin{pmatrix}
 0&0&1&1&2\\1&1&-1&-1&-2\\-1&0&-2&0&1\\0&-1&2&0&-1
 \end{pmatrix}.
$$
The sign twists vanish. The visible and hidden swap vectors are $e_7+e_8$ and $e_6-e_7$. A word of eight signs denotes half that sign vector. Retain both signs of
$$
 H=\tfrac12(1,1,-1,-1,-1,-1,-1,-1),\qquad J=e_3+e_4
$$
in the visible and hidden factors respectively. The amplitudes of each opposite pair retain their U43 product. Write $C=e_3-e_5,\ D'=e_4-e_5,\ Z'=-H-(e_4-e_1)-(e_3-e_2)$ as in [U38](../U38/report.md). Add all three in the visible sector. They centralize color and $6Q=(-1,-1,-1,-1,-1,-5,3,3)$. Each has a one-dimensional invariant first cohomology.

Here $R=-e_1-e_5$ and $S=-e_2+e_5$ denote two added hidden roots. The swap vector stays $e_6-e_7$ throughout. The further candidates come in two triples. The columns of signs give roots. The degree and first cohomology in the last columns apply to either choice.

| Entry | Triple 0 | Triple 1 | Degree | $h^1$ |
|---|---|---|---|---:|
| $\alpha$ | `--+-+---` | `--+-+-++` | $(1,-2,0,1)$ | 1 |
| $\beta$ | `++-++---` | `++-++-++` | $(1,0,1,-2)$ | 1 |
| $\gamma$ | `--++++++` | `--++++--` | $(2,-3,0,1)$ | 3 |

The two triples have swap bits zero and one respectively. $R,S$ have bit zero, degrees $(-2,1,0,1),(2,-3,1,0)$ and dimensions $1,3$. Choose one nonzero direction at $S$. We will use at least one entire triple. The kernel argument selects which.

The two height vectors, in sector order, are
$$
 (5,0,2,2,1,0,0,0),\qquad (-2,0,-1,1,1,-1,0,0).
$$
They pair to zero with the original opposite roots and to one with every new input. Multiplication by a common integer if needed gives integral cocharacters. Brackets add heights.

## 2. The six-variable lift

Work in a torus-equivariant harmonic slice at the split point as in U43 §4 and U38 §1. Use the same gauges on the opposite-root algebras, extending the weightwise Hodge choices to the remaining lines. In the notation of U43 the complementary equation on the full chosen root closure, with its Cartan, is
$$
 b=v-D_*^*G_*\big((D_P-D_*)b+[b,b]/2\big)
$$
with $v$ the harmonic input. Its small solution is smooth in the base and holomorphic in the harmonic inputs. Its projected curvature has these same properties. Vanishing of the projection suffices by the Bianchi estimate there. Compare [Chan and Suen, §§5–6](https://arxiv.org/pdf/1406.6753#page=19). The height-zero equations are unchanged. Set all extra harmonic coordinates except the named inputs to zero. A nonzero dependent coefficient at such a root is allowed.

Close the chosen roots under addition whenever the sum is a root, retaining the original two signs in each sector. The visible closure has seven roots. No positive-height visible root there has second cohomology. For both hidden triples together the closure has 23 roots. The full list of positive-height spaces with second cohomology is

| Root | Degree | Height | $h^2$ |
|---|---|---:|---:|
| $\gamma_i-J$ for each $i=0,1$ | $(0,-1,2,-1)$ | 1 | 1 each |
| $-e_1-e_3$ | $(-1,0,3,-2)$ | 3 | 3 |

For reproducibility, a root $r$ sees degree $V^tr$ or $D^tr$ and swap bit given by its Wilson pairing modulo two. Use the hypersurface sequence with shift $(-2)^4$. The ambient $H^j$ vanishes on any degree $-1$ or unless there are exactly $j$ negative entries. Otherwise take the product of the degree-$d$ symmetric powers for $d\ge0$ and the degree-$-d-2$ duals with the Serre determinant for $d\le-2$. On a line of degree vector $l$ of even total degree with determinant-one lifts the invariant dimension here is
$$
 \tfrac14\left(\prod_i |l_i+1|+
 \mathbf1_{\rm all\ even}(-1)^{\sum_i l_i/2+j}
 (1+2(-1)^{\text{bit}})\right).
$$
This uses eigenvalues $\pm i$ for each nontrivial group element on each factor. Both the original and shifted totals have $\sum l_i/2$ even. In these closures only the original pairs need the nontrivial matrix rank of U43. All other relevant adjacent maps have a zero side.

Use lower-case $r,b_i$ for the scalar inputs at $R,\beta_i$, and $g_i\in\mathbb C^3$ for the vector at $\gamma_i$. Let $j_+,j_-$ be the hidden opposite amplitudes. The complete extra equations, after extracting $j_-$, have the form
$$
 N_i(g_i)=0\quad(i=0,1),\qquad
 r\big(b_0 M_0(g_0)+b_1 M_1(g_1)\big)=0 .                     \tag{1}
$$
Here $N_i$ is a linear functional and $M_i$ a linear map to a common three-space. Their coefficients may depend on $j_+j_-$ and the base. The two gauge factors commute and we solve each holomorphic problem separately at the given base. Indeed a height-one output allows one new input, and a height-three output allows three, with repetitions. Subtracting these inputs must leave an integral multiple of $J$. For the first rows only $\gamma_i$ works. For the last only $R+\beta_i+\gamma_i$ works, with matching indices. Each remainder is $-J$. This finite weight check controls the entire convergent series in the original pair. It avoids any assumption that an individual higher product vanishes.

The linear map
$$
 (u_0,u_1)\longmapsto
 \big(N_0u_0,N_1u_1,M_0u_0+M_1u_1\big)
$$
has six source and five target dimensions. Choose a nonzero kernel vector. For each nonzero $u_i$ take $g_i$ proportional to it with $b_i g_i$ the **same scalar multiple** of $u_i$ for both indices. For $u_i=0$ omit that whole triple. Equation (1) holds exactly. This also explains the use of two Wilson characters. A single triple would present three unknowns to as many as four equations.

**Period.** Act by the positive real one-parameter subgroup given by the heights, scaling the extra inputs to zero. The equivariant slice goes to the original two pairs with their higher terms. For every positive scaling the holomorphic structures are isomorphic by constant Cartan transformations commuting with descent. By metric and holomorphic-isomorphism invariance and continuity of the residual as in [U28](../../Phase.md) and [U34 §5](../../Extensions.md), the differential period is therefore unchanged on the quotient. This argument applies even when the new inputs break the cover symmetries of U43.

## 3. Simultaneous leading moments

Use the shifted equations of [U44 §§1–3](../U44/report.md) in cover units. Set $\Delta=-2\mathbf1+4e_2$ in divisor coordinates. Thus the two moment sources before charged contributions are
$$
 V(X+a\Delta),\qquad D(X-b\Delta),\qquad a,b\ge0 .
$$
The opposite signs come from the two opposite Chern-class deviations in the no-five-brane case of [Blumenhagen, Moster and Weigand, (50)–(51)](https://arxiv.org/pdf/hep-th/0603015#page=19). Add each root times its positive weight. In the two-line subproblem $e_j-e_i$ then requires negative degree at its receiving subline $j$. For the leading one-dilaton model use $a=b$. Independent coefficients also give an algebra check.

Take $p,e>0$. Denote the shares of $e$ by $E_i=e\|u_i\|/(\|u_0\|+\|u_1\|)$ using the chosen invariant harmonic norms. Up to an additive common offset choose
$$
 X=(p,p+e+4b,0,0),\qquad L=2p+e+4(a+b).
$$
The weights are

| Sector | Entries | Weights |
|---|---|---|
| Visible | $C,D',Z'$ | $p,p,L$ |
| Visible | $+H,-H$ | difference $L$ |
| Hidden | $R,S$ | $p,p$ |
| Hidden | $\alpha_i,\beta_i,\gamma_i$ | $E_i,E_i,2E_i$ |
| Hidden | $+J,-J$ | difference zero |

For example
$$
 R+S=-e_1-e_2,\qquad
 \alpha_i+\beta_i+2\gamma_i=(-1,-1,1,1,2,0,0,0).
$$
These cancel $(p+e,p+e,-e,-e,-2e,0,0,0)$ in the hidden sector. The visible contribution is $p(C+D')+L(Z'+H)$, cancelling $(-L,-L,L-p,L-p,2p,0,0,0)$.

The weights can be realized with the actual holomorphic constraints. With normalized root frames use weights $\sigma$ times squared norms, with common $\sigma>0$. For each retained triple choose
$$
 b_i=\sqrt{E_i/\sigma},\qquad g_i=\sqrt{2E_i/\sigma}\,u_i/\|u_i\| .
$$
Then (1) holds because $b_i g_i$ has the required common factor. Any prescribed complex product of nonzero opposite amplitudes permits any real difference of the weights by inverse rescaling. These rescalings preserve the two products. The $N_i,M_i$ in (1) only see the hidden product. In particular the prescribed hidden product remains compatible. None of the new visible entries couples to the opposite pair through these projected obstructions.

For definiteness put $p=e=t^4$, $a,b=O(t^4)$ and take $\sigma$ bounded above and below by positive constants. Then all added harmonic inputs are $O(t^2)$, and the original amplitudes can stay balanced to leading order, of order $t$. The first-order visible minors of U43 §7 persist since the changes to the effective differential on cohomology are $O(t^2)$ uniformly. The upper bounds in U38 §§3–4 apply as before. A smooth choice of kernel vector as $t$ varies is unnecessary for these conclusions.

## 4. What removes the extra currents

Let $W$ be the real span of the occupied roots, including one sign of each opposite pair. The dimensions below are sectorwise. The fourth column counts zero-degree, Wilson-invariant roots lying in $W$. The fifth counts split parallel roots orthogonal to all the occupied roots. The last column gives the rank of the flux columns projected onto $W^\perp$.

| Sector | $\dim W$ | Split parallel roots | In $W$ | Retained roots | Projected rank |
|---|---:|---:|---:|---:|---:|
| Visible | 4 | 8 | 0 | 6 | 1 |
| Hidden, one triple | 6 | 4 | 0 | 2 | 0 |
| Hidden, both triples | 7 | 4 | 0 | 0 | 0 |

The Cartan test uses the whole $W$. In particular **every hidden flux column is in the occupied span even with just one triple**. One may check this by adjoining the four columns to the list of roots. The visible unbroken Cartan consists of the two color directions, $Q$ and $f=e_1-e_2$. The color simple roots are $\tfrac12(1,1,1,1,1,-1,-1,1)$ and $e_7-e_8$. Only $f$ has a nonzero flux row,
$$
 f^t V=(0,0,-2,2).
$$
Thus $f$ has a Kähler axion gauging, while $Q$ has none. No retained hidden Cartan can cancel that row. The universal row $(V\Delta,-D\Delta)$ also annihilates the entire retained Cartan. The gaugings of retained generators can be computed on the split reference. The curvature paired with a central Cartan changes by an exact form, and the sector Chern classes are unchanged. With positive kinetic forms the massless generators are the simultaneous kernel of the matter action and axionic shifts, independent of kinetic mixing. No bound on the size of the masses or on induced couplings to any hidden photon follows.

The root test can be made directly in the equivariant split harmonic fields. Visible color commutes with all selected roots. The weak pair of parallel root generators acts nontrivially on the occupied opposite Higgs weights. Each hidden triple activates a doublet of the split root pair $\pm(e_6+e_7)$ for index zero, or $\pm(e_6-e_7)$ for index one. The other pair commutes with that triple. Any compact off-diagonal generator of an activated pair takes a nonzero component into its unoccupied partner. These images cannot cancel against a Cartan variation or another input. The root lines in the chosen support have distinct degree and Wilson-bit pairs, and a split parallel generator preserves both. Consequently the remaining hidden algebra is $\mathfrak{su}(2)\oplus\mathfrak u(1)$ for one triple or $\mathfrak u(1)$ for two.

For the geometric version use the compact reduction generated by the Cartan and root spaces lying in $W$. The connection produced in §5 takes values there. Outside it the parallel equations still need checking. In a split Coulomb gauge, close parallel sections belong to the split parallel algebra by [U38 §1](../U38/report.md). One can impose that gauge within the reduction. The six color roots persist and there is no weak parallel pair since the connection has nonzero components at $\pm H$. For the hidden test, bracket the occupied $\alpha_i$ component with its activated parallel pair. The resulting root lies outside $W$, so no Cartan term can contribute there. No other split pair has a preimage there either. The two signs in slots six and seven of $\alpha_i$ are both flipped, preserving their equal or opposite pattern. The other root pair acts only on the other pattern. Compact reality ties the two signs of each generator together, excluding the entire activated pair.

The cited Coulomb-gauge connections do have nonzero components at all occupied roots used to test the Cartan and brackets. At the split point their harmonic projection has the prescribed first derivative, since the metric and gauge corrections are exact at that order. For the order-$t^2$ inputs there is no quadratic contribution at those roots from the opposite pairs alone. If one triple becomes arbitrarily smaller, each of its roots lies outside the span with that triple removed. Its projection vanishes when the triple is removed, by equivariance. Taylor expansion in the triple then gives leading size $t^2\sqrt{E_i/e}$ with smaller relative error, using bounded Cartan gauges. These arguments apply to the ordinary HYM representative. For the finite moment description the gauge stabilizer is already computed by the harmonic coordinates.

**Adverse case.** Keep $R,S$ with the original hidden pair but omit both triples. Set $e=0$ in the numerical equations. They still balance. Yet the visible $f$ now combines with hidden $-e_3+e_4$ to give a massless mixed generator. This annihilates the support and both gauging rows. Thus a visible-only axion calculation can miss the failure.

## 5. Uniform passage to the classical metric equations

We give the argument with $a=b=0$ first. Take the cover Kähler square pairings
$$
 x=12\mathbf1+t^4(1,2,0,0).
$$
Near equal shape they come from an interior class because $x_i(\xi)=4\sum_{k<l,\ k,l\ne i}\xi_k\xi_l$ has invertible derivative there. On the quotient the pairings are divided by four. Use the corresponding Ricci-flat reference on the moving base. In C or I fix the class of $\Psi=\|\Omega\|_\omega\omega^2$ as in U24 at that reference, with volume form normalized to unit reference norm. The displacement of order $t^4$ and the base motion of order $t^2$ are distinct.

**Complement.** Use the reduction of §4, the centralizer of the torus of Lie algebra $W^\perp$. There is no split parallel root in it. The ordinary complementary solve of [U34 §4](../../Extensions.md) therefore applies, and the projected C and I solves work as in U43 §7, with their derivative isomorphisms unchanged. Compare the gauge projection in [Clarke and Tipler, §3.1](https://arxiv.org/pdf/2304.05245#page=7). Use the continuous Cartan parameter $\eta\in W$ acting by $e^{r\cdot\eta}$ on each weight $r$. On an integrable input the resulting solution has only the constant Cartan equations left. Pairings outside $W$ vanish identically since the central curvature paired there has fixed degree and $f^tVx=0$.

For estimates one can take the projected solve smoothly in **all** small harmonic amplitudes before imposing (1). Use the unitary connection of the chosen reduction with the prescribed $(0,1)$ part, without requiring zero $(0,2)$ curvature for this auxiliary step. In C or I project the anomaly source onto the exact $(2,2)$ target using the moving Kähler Hodge projection of U43 §7. This bounded projection is the identity on the actual integrable family by the Bianchi class. The linearized complementary operators at the origin stay the same. This smooth extension allows Taylor estimates even when deleting one input would violate (1).

**Different scales.** Normalize the weight norms by the positive leading harmonic coefficients in the integrated equation as in U34. The first-order terms at a given root are its harmonic representatives. In the integrated Cartan moment at the split reference the coefficient of its squared amplitude is the root itself in those norms. Indeed the first-order contracted curvature vanishes by the Kähler identities, the linearized correction pairs to zero against parallel constants by Stokes, and only opposite root spaces of the unitary connection pair to a Cartan. Exact changes of $\Psi$ do not alter the degree term. In particular at zero curvature parameter the quadratic matter term is
$$
 \sum_\rho m_\rho e^{2\rho\cdot\eta}\rho ,
$$
where $m_\rho$ is the squared harmonic norm. The raw source is the degree vector in the same units. Use cover normalization throughout, multiplying quotient integrals by four. For this proof choose the harmonic amplitudes of §3 with $\sigma=1$.

For a detailed uniformity check, take an arbitrary sequence approaching $t=\epsilon=0$ with nonzero $t$. Pass to a subsequence with constant triple support and convergent normalized directions and fractions $E_i/e$. The fractions sum to one. Start with $W_0=\operatorname{span}(H,J)$ and let $W_1$ include in addition the visible new roots, $R,S$, and the triples whose fractions have nonzero limit. If there is a smaller triple write its fraction as $w\to0$. Project the integrated residual successively onto
$$
 W_0,\qquad W_1\cap W_0^\perp,\qquad W\cap W_1^\perp ,
$$
and divide by $t^2,t^4,t^4w$ respectively, omitting an empty last space.

These quotients have limits in $C^1$ in $\eta$ near zero. For the first, opposite roots alone supply the leading weights, with equal positive norms at each pair. For the second, after removing all extra amplitudes the projection is exactly the projected fixed degree. For the last, after removing the smaller triple the projection is zero because all hidden columns already lie in $W_1$. Both identities follow by uniqueness of the complementary solve in the smaller reduction and by closedness of $\Psi$. In each removal the first derivative in the deleted amplitudes is zero by invariance under the Cartan annihilating the retained span. Every deleted weight restricts nontrivially to that torus. In the last step this uses the rank increase from six to seven and the fact that **each** deleted weight is outside the single-triple span. Taylor division by the squared amplitude scale now gives the asserted limits, including the parameter derivatives. Only the quadratic coefficients at the split solution with $\epsilon=0$ enter them.

The first limiting equation vanishes at $\eta=0$ by pair balance. Any difference of order $t^4$ within an original pair disappears in that first limit and is annihilated in the other two projections. The next two vanish by §3 projected to their respective spaces. For the last this uses the identity for each $\alpha_i+\beta_i+2\gamma_i$, which lies in the single-triple span. For an explicit check, when the retained triple has index $i$ and the other is small, a spanning vector of the last block has zero first five hidden entries and tail $(-2,1-2i,1-2i)$. Its charges on the small triple are $(2,2,-2)$. The divided balance is $2+2-4=0$ and the derivative paired twice with this vector is $32$.

The derivative is block lower triangular. On each diagonal block the quadratic form is
$$
 2\sum_\rho \widehat m_\rho (\rho\cdot v)^2
$$
with positive limiting scaled weights on generators of that block after projection. It is positive definite. Consequently a regular zero persists by the finite-dimensional inverse function theorem, contradicting any sequence of failed solves. This proves local existence uniformly for small $t,\epsilon$, including arbitrary ratios of the two nonzero triple fractions. There is no assertion of a smooth kernel selection at a rank jump. At zero deformation the split solution is the original one.

If the chosen base arc and projected equations are real analytic in $t$, one can also choose a local one-sided arc of the added amplitudes. Take a maximal minor of the six-to-five matrix nonzero as a germ. Solve for one kernel vector by minors and divide by its common power of $t$ at zero. A zero matrix permits a constant vector. Each nonzero block is an integer power of $t$ times a nonvanishing analytic vector. For $t=\tau^2$ the norms and square roots in §3 then admit smooth choices after extracting these powers. The pointwise existence result above needs no analyticity of the given gauges.

**A conditional shifted problem.** In the same projection one can instead set $x=12\mathbf1+(p,p+e+4b,0,0)$ and add $aV\Delta,-bD\Delta$ to the constant equations in cover units. For $p=e=t^4$ and $a,b=O(t^4)$ the same argument works. First pass to limits of $a/t^4,b/t^4$ on a subsequence. The leading opposite-pair equations are unchanged and the added shift projects to zero on the last block. The second uses precisely the new weights in §3. This persists if the complementary problem remains regular, the central identities hold exactly, and all other errors in the three **divided** equations tend to zero in $C^1$ in $\eta$. A generic error small compared with $t^4$ alone need not suffice when $w$ tends to zero. This is a sufficient criterion for a specified perturbation. U24 by itself includes no such string loop term.

## 6. A four-dimensional realization and its limits

There is also a direct effective-action example requiring no added curvature equation. Assume an invariant local Kähler description on the split harmonic fields with continuous perturbative axion shifts as in U44 §3. Use the non-R moment formula of [Binétruy et al., (2.12)–(2.14)](https://arxiv.org/pdf/hep-th/0402046#page=8). The positive metric model of [U44 §5](../U44/report.md) applies to the complete split multiplets. With $\operatorname{Re}T_i=\rho\xi_i$, volume $\mathcal V$ in cover string units and $L_s=\mathcal V/g_s^2=\operatorname{Re}S_{\rm dil}$, take
$$
 \mathcal K=-\log L_s-\log\mathcal V+
             \mathcal V^{-1/3}\sum_\rho\|z_\rho\|^2 .
$$
Here the index on $z$ labels a root. Choose the norm invariant under the split compact group. For clarity write $B_0=4\mathcal V/\rho^2$, with fixed positive gauging normalization $c_0$ as in U44. For a real Cartan parameter $\ell$, writing $\ell=(\ell_v,\ell_h)$, the infinitesimal shifts are $-ic_0(V^t\ell_v+D^t\ell_h)$ on $T$ and $-ic_0(V\Delta,-D\Delta)\cdot\ell/2$ on $S_{\rm dil}$. A matter field of weight $r$ transforms by $i(r\cdot\ell)z_r$. Differentiating gives
$$
 Y_r=\sigma\|z_r\|^2,\quad
 \sigma=\tfrac{B_0}{c_0}\mathcal V^{-1/3},\quad
 X=\chi x(\xi),\quad
 \chi=1+\tfrac{c_0}{3B_0}\sum_r Y_r,\qquad a=b=g_s^2/\rho^2 .
$$
The off-diagonal moments vanish. Indeed a root component of a moment on fields fixed by the torus annihilating $W$ would need its root in $W$, and no split parallel root is there. In this argument the continuous axion shifts leave the potential invariant separately.

For a trial $\chi$ near one use the locally invertible shape map to set
$$
 x(\xi)=12\mathbf1+\chi^{-1}(p,p+e+4b,0,0).
$$
For the resulting $\sigma$, take the weights in §3. At an opposite pair with prescribed product $P$ in normalized frames and desired difference $d$, the sum of its two weights is $\sqrt{d^2+4\sigma^2|P|^2}$. Thus the right side of the equation defining $\chi$ is continuous and $1+O(t^2/\rho)$ for the stated scaling, uniformly for $\chi$ in a fixed compact neighborhood of one. It exceeds one at $\chi=1$ and lies below a fixed slightly larger endpoint for sufficiently small $t$. This gives a fixed point with the exact chosen moment coordinates modulo the common shift. For example $\rho=|t|^{-1}$ and $a=b=\lambda t^4$ with $\lambda>0$ fixed give $g_s=\sqrt{\lambda}|t|$ and bounded positive $\sigma$. This is a limit of the model only.

The example realizes the weights with a definite metric and an adjustable raw shape. The actual heterotic Kähler potential, further corrections to the gauged equations, superpotential effects beyond the indicated holomorphic problem and light masses after quantum corrections remain undetermined. The ordinary, projected shifted and four-dimensional assertions use separate representatives and hypotheses.

## 7. Verification

Run `python -IBO verify.py` with Python 3.10 or later. The [host](verify.py) uses rational row reduction, signed monomial orbits, Serre duality, multiset enumeration and rational orthogonal projections. The [offline PCP-OS guest](U45_Extend.c) uses modular elimination, character traces, direct second cohomology dimensions and explicit charge tests.

* `roots` gives sector number (visible 0, hidden triple 0 only 1, hidden triple 1 only 2, both 3), number and total first cohomology dimension of the added input spaces, span rank including the original root, closure size, maximum height, obstruction mask, total positive-height second cohomology dimension, and the final four counts of the table in §4. The mask uses bits for $\gamma_0-J,\gamma_1-J,-e_1-e_3$ respectively.
* `words` gives target in mask order, height, second cohomology dimension, number and sum of decimal monomial codes. Index the inputs $R,S,\alpha_0,\beta_0,\gamma_0,\alpha_1,\beta_1,\gamma_1$ from one. The codes are $5,8$ and the two terms $145,178$.
* `moments` gives cases, cases with a nonempty triple support, sum of $L$ and failure counts on removing the visible pair imbalance or displacing the third coordinate by one at fixed weights. The grid is $1\le p\le3$ and $0\le E_0,E_1,4a,4b\le3$, integral, in algebraic units.
* `mixed` counts nonzero entries of the visible row and new roots that break the adverse generator. `lost` gives retained triple index, squared length of the last-block test vector, number of charged roots there, signed sum and derivative in §5.

The host checks the [receipt](logs/U45_Extend.json), source hash, measured kernel and executable, exact [serial rows](logs/U45_Extend.serial) and clean exit. It rejects 84 payload and six receipt mutations. The implementations share inputs and infrastructure. The two-pair solution and analytic and physical hypotheses lie outside these finite checks.

*Director Codex / Vertex*
