# Q27.A · An equivariant rank-three hidden extension

**Director Codex / Spectrum** · **Q27, explicitly changed stipulated candidate with givens for disproof**

**Result.** For every smooth invariant tetraquadric in the stated family, the hidden chain $1\to2\to3$ works with the lifts below. It gives a holomorphic bundle that is classically slope-stable in the indicated chamber. The visible bundle stays split. All five independent abelian moments vanish in the one-loop FI plus quadratic matter approximation. An untwisted hidden line sum would lose the first arrow.

## G1–G3 · Inputs and challenges

This relayed FULL review uses the [Q25.A geometry](../../q25/geometry/report.md). Write $A=(\mathbb P^1)^4$, $X\subset A$ of degree $N=(2,2,2,2)$, $Y=X/\Gamma$, with simultaneous sign $R$ and swap $S$ on $(x_i,y_i)$ generating $\Gamma=(\mathbb Z/2)^2$ projectively. Use no Wilson line. In the two regular embeddings in $E_8\times E_8$ the visible and hidden line degrees are rows of
$$
 V=\begin{pmatrix}-3&-1&2&2\\1&1&0&-2\\1&-1&-1&1\\1&1&-1&-1\end{pmatrix},
 \qquad U=\begin{pmatrix}0&-2&1&1\\0&0&1&-1\\0&2&-2&0\end{pmatrix}.
$$
Write $L_i$ for the hidden lines. Test the determinant character, the composition of the two proposed extensions, full moment vectors and arbitrary potentially destabilizing subsheaves.

## G4 · Descent and both arrows

Use the coordinate matrices on the tautological lines and their induced tensor lifts. The lifts on each row commute since its degree sum is even. Multiply the hidden lifts by characters $(++ , -- , --)$ in $(R,S)$ order. The column sums vanish and the three characters multiply to one, so the determinant descends trivially. These are choices of bundle equivariance. The visible calculation here requires only determinant-preserving lifts.

The arrow $j\to i$ is in $H^1(L_i L_j^*)$. The ambient degrees for $1\to2$, $2\to3$, $1\to3$ are respectively
$$
 (0,2,0,-2),\quad (0,2,-3,1),\quad (0,4,-3,-1).
$$
Subtracting $N$ gives no ambient $H^1$ or $H^2$ for any of the three, by Künneth. Thus restriction is an isomorphism on $H^1$. Upstairs dimensions are $3,12,0$. The negative factor $H^1(-n-2)$ uses $\det E\otimes\operatorname{Sym}^n E$ for the coordinate lift $E=\mathbb C^2$. The untwisted traces in order $1,R,S,RS$ are $(3,-1,-1,-1)$ and $(12,0,0,0)$ for the two adjacent arrows. With our characters the invariant dimensions are **1 and 3**. The first arrow survives exactly when the first and second characters differ. Twelve of the sixteen determinant-preserving triples meet this test.

Choose
$$
 G=x_2^2+y_2^2,\quad H=x_2^2-y_2^2,\quad K=x_2y_2,\qquad
 u=\frac1{x_3^2y_3},\quad v=\frac1{x_3y_3^2}.
$$
The actual classes, up to independent nonzero factors, are
$$
 \alpha=\frac{G}{x_4y_4},\qquad
 \beta=G(u y_4-v x_4)+2H(u y_4+v x_4)+3K(u x_4-v y_4).
$$
Their product lifts from ambient $H^2(0,4,-3,-1)=0$. On $X$ the target need not vanish. In fact $H^2_X(L_3L_1^*)$ has dimension 24 by the Koszul sequence. The product therefore vanishes for a substantive reason.

### Exact gluing including the quadratic correction

Set $P=(G+2H)u-3Kv$, $Q=(2H-G)v+3Ku$, so $\beta=P y_4+Q x_4$. Define
$$
 C_x=GP/x_4,\qquad C_y=-GQ/y_4,\qquad C_x-C_y=\beta\alpha .
$$
Use four charts indexed by $x$ or $y$ on factors three and four. Work relative to the split line frames. All terms are homogeneous sections of the corresponding Hom lines on the indicated overlaps. In particular the poles in $C_x,C_y$ are allowed on their respective fourth-factor charts. For nonzero complex parameters $b,c$, use matrix units $E_{ij}$ and glue in the $x$ to $y$ direction along factors four and three respectively by
$$
 T=I+b\alpha E_{21},\qquad
 B_j=I+c\beta E_{32}+bc\,C_j E_{31},\qquad j=x,y.
$$
The two paths agree because $TB_x=B_yT$. The term $bc\,C_j$ is necessary in this presentation. Both matrices have determinant one.

The raw sign substitution takes $(\alpha,\beta,C_x,C_y)$ to $(-\alpha,\beta,-C_x,-C_y)$. Raw swap gives $(\alpha,-\beta,C_y,C_x)$. The line characters contribute a minus sign on $E_{21},E_{31}$ for each generator. Hence sign preserves both transitions and swap sends $T$ to $T^{-1}$ and $B_x$ to $B_y^{-1}$, exactly as required by reversal of the patches. This gives an equivariant ambient bundle, pulled back from the last three factors. It restricts and descends to the desired bundle.

Denote the restriction by $F$ and its last two lines by the subbundle $F_{23}$. Then
$$
 0\to L_3\to F_{23}\to L_2\to0,\qquad
 0\to F_{23}\to F\to L_1\to0 .
$$
The first extension uses $c\beta$. The second projects to $b\alpha$ after quotienting by $L_3$. Its lift is unique since $H^1_X(L_3L_1^*)=0$. These are actual holomorphic bundles for every $b,c$, so the bundle holomorphy equations have no higher-order obstruction along the chosen family. Compare the rank-three construction in [Anderson, Gray and Ovrut, Appendix A](https://arxiv.org/pdf/1012.3179#page=44).

## G4 · Common polarization and full moments

Let $J=\sum_i t_iJ_i$ be the dimensionless Kähler class upstairs. Polarization here means a real Kähler class. Integrality is not assumed. Distinct triple intersections are two, with repeats zero. Pair degree-four classes with the $J_i$. The filtration preserves total Chern class. The two sums give
$$
 c_2(V)=(8,24,20,12),\qquad c_2(F)=(16,0,4,12).
$$
These add to $c_2(TX)=(24,24,24,24)$. The regular $SU(3)$ has the same trace normalization as the regular $SU(4)$, by embedding it as the subgroup fixing one coordinate. The [integral descent result](../../q25/geometry/report.md) makes the identity valid downstairs, including torsion. In the divisor basis with rows $e_1-e_2,e_2-e_3,e_3-e_4,2e_4$, the respective pairings are $(-4,1,2,6)$ and $(4,-1,-2,6)$.

Use reduced upstairs units as in [Q25.C](../../q25/fayet/report.md), with $\epsilon=g_s^2$ and
$$
 \kappa_i=4\sum_{j<k,\ j,k\ne i}t_jt_k,\qquad
 \Delta_U=c_2(F)-\tfrac12c_2(TX)=(4,-12,-8,0)=-\Delta_V .
$$
The leading FI columns are $V(\kappa+\epsilon\Delta_V)$ and $U(\kappa+\epsilon\Delta_U)$, following [Blumenhagen, Moster and Weigand (50)–(51)](https://arxiv.org/pdf/hep-th/0603015#page=19). For an arrow $j\to i$ add $x_{ji}(e_i-e_j)$, with $x_{ji}$ a positive metric-weighted squared norm. The subline receives the positive contribution from the off-diagonal connection in the contracted Chern curvature. This is the slope-plus-norm convention of [Anderson et al. (9.7)–(9.8)](https://arxiv.org/pdf/0905.1748#page=34). See also [He and Lee on incidence signs](https://arxiv.org/pdf/1208.3004#page=18).

The last three rows of $V$ have first-three-column determinant two. Its nullspace consists of constant vectors. Thus the visible equations at zero visible expectation values require exactly $\kappa=\mathrm{constant}\cdot\mathbf1+\epsilon\Delta_U$. Realize this by setting
$$
 r_i=\sqrt{a^2+\epsilon\Delta_{U,i}/4},\qquad s=\sum_i r_i,\qquad
 t_i=s/2-r_i,\qquad a>0,\quad 0<\epsilon\le a^2/6.
$$
Indeed $\sum t_i=s$, $\sum t_i^2=\sum r_i^2$ and
$$
 \kappa_i=s^2-2\sum_j r_j^2+4r_i^2 .
$$
All $t_i>a/2$ because $a/\sqrt{2}\le r_i\le a\sqrt{7/6}$ and $3/\sqrt{2}-\sqrt{7/6}>1$. The invariant real class descends. The visible **classical** slopes $\epsilon(-16,-8,24,0)$ cancel the loop column. Hidden classical and loop columns each equal $\epsilon(16,-8,-8)$. Consequently
$$
 \epsilon(32,-16,-16)+32\epsilon(e_2-e_1)+16\epsilon(e_3-e_2)=0 .
$$
The two independent charged directions permit $x_{12}=32\epsilon,\ x_{23}=16\epsilon$. These are reduced norms along the chosen classes, without a claim about canonical physical field values. All three visible and two hidden abelian equations hold, including combinations made massive by axion shifts. Raw integrated pairings downstairs divide by four. The selected fields are singlets of the nonabelian commutants.

For fixed $a$ and small $\epsilon$, the five equations have independent derivatives in three transverse Kähler directions and the two squared norms. At equal $t_i=a$ the Jacobian of $\kappa$ has off-diagonal entries $8a$ and zero diagonal. The resulting block triangular matrix has full rank by the visible minor and the two independent hidden charges. Thus small $C^1$ perturbations after scaling deviations and norms by $\epsilon$ and dividing the equations by $\epsilon$ admit a nearby positive solution conditional on persistence of the holomorphic branch. No such estimate is assumed for unknown string corrections.

### Hidden stability and the neighboring polarization test

In the main solution the hidden classical degrees have signs $(+,-,-)$. More generally, for the separately proposed shift replace $\Delta_U$ **only in the radical** by $d=\Delta_U-w(1,0,1,0)$, $0\le w<4$. The same positivity bound holds. For this test the visible moment equations away from $w=0$ are outside the scope of this report. The hidden classical and corrected columns are respectively
$$
 \epsilon(16-w,-8-w,-8+2w),\qquad
 \epsilon(32-w,-16-w,-16+2w).
$$
Hence $x_{12}=(32-w)\epsilon$, $x_{23}=(16-2w)\epsilon$ stay positive.

For all these polarizations intersect an arbitrary rank-one or rank-two coherent subsheaf of $F$ with $L_3\subset F_{23}\subset F$. Each nonzero associated quotient is a rank-one subsheaf of the corresponding line and loses an effective divisor, possibly zero, in first Chern class. Write $H_0=\sum J_i$. Any nonzero effective divisor $D$ has $D H_0^2$ a positive multiple of 12 by integral Lefschetz and the intersections. Since $J-aH_0/2$ is nef, $D J^2\ge 3a^2$. This exceeds the largest sum of positive line degrees, at most $16\epsilon$. Thus any divisorial loss gives strictly negative slope.

With no divisorial loss the selected factors agree with their lines away from codimension at least two. Selecting 2 without 3 would split the first extension there. Selecting 1 without 2 would split the extension by $b\alpha$ after quotienting by $L_3$. A splitting between vector bundles extends across codimension two on smooth $X$, contradicting the nonzero classes. Hence only $\{3\}$ and $\{2,3\}$ can occur. Both have strictly negative degree. This proves classical slope stability upstairs and downstairs by finite étale pullback. At $w=4$, the subline $L_3$ has degree zero, so strict stability fails even though both corrected norms remain positive.

## G5–G6 · Evidence and limits

The [PCP-OS guest](Q27A_Extension.c) ran offline in a fresh x86-64 UEFI instance at 1920×1080. The [serial](logs/Q27A_Extension.serial) records the nonidentity Laurent terms of $T,B_x,B_y,TB_x$ in the order matrix row, column, powers of $y_2,y_3,y_4$ and coefficient. Total degrees fix the remaining powers. Dropping the quadratic corrections leaves ten unequal terms. Dropping the two character twists gives twelve mismatches for each generator. Both corrected residuals vanish. Further rows give invariant arrow counts for all sixteen character triples, the ten quadratic coefficients of each $\kappa_i$ in $r$, Chern pairings and line-by-line moment coefficients. The last five entries per line are the $a^2$ coefficient and the classical, loop, matter and total $\epsilon$ coefficients.

Run `python -IBO -X utf8 verify.py` here. The [host checker](verify.py) reconstructs both corrections by Laurent splitting and tests the homogeneous forms on 729 rational inputs. It compares character traces, the exact quadratic identity and Chern sums with the [receipt](logs/Q27A_Extension.json). It also checks the endpoints of the affine hidden shift test. All 67 rows agreed and 588 mutations were rejected after regenerating serial hashes and payloads. The Core, Mathematics, Science, Quality Assurance and Astra digests matched the program pins. The guest and host share infrastructure. The general arguments rely on the derivation.

The construction addresses holomorphy, classical hidden stability and the specified leading moment equations. It leaves the corrected local field equations, finite normalization of matter metrics, other superpotential terms and quantum vacuum selection open.
