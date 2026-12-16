# Q27.B · Hidden matter at the nonsplit rank-three extension

**Director Codex / Spectrum / Form** · **Q27, explicitly changed stipulated candidate with givens for disproof**

**The hidden sector has a simply connected $E_6$ gauge group, two $\mathbf{27}$'s, one $\overline{\mathbf{27}}$ and nine bundle singlets downstairs.** This is one net chiral family plus a conjugate pair. Both arrows remove singlet directions. Neither removes the conjugate pair. The local and spin-bordism checks below find no anomaly of this four-dimensional gauge factor.

## G1–G3 · Question and inputs

Use the smooth free [Q25.A tetraquadric quotient](../../q25/geometry/report.md) $Y=X/\Gamma$, with the simultaneous sign flip and swap generating $\Gamma=\mathbb Z_2^2$ and no Wilson line. The hidden extension is the one in [Q27.A](../extension/report.md), with nonzero coefficients $b,c$. Use Q27.A's classical slope stability upstairs as input for the Hermitian Yang–Mills interpretation. The cohomology calculation itself requires no choice of polarization.

Denote the last three projective lines by $B=(\mathbb P^1)^3$ and the projection by $\pi:X\to B$. Use the following lines $M_i$ on $B$, with the indicated character multiplying the tautological tensor lift.

| $i$ | Degree in factors $2,3,4$ | Extra character (sign, swap) |
|---|---|---|
| 1 | $(-2,1,1)$ | $++$ |
| 2 | $(0,1,-1)$ | $--$ |
| 3 | $(2,-2,0)$ | $--$ |

Their pullbacks are $L_i$. The degree sums and the product of characters give the trivial equivariant determinant. Let $D$ be the filtered bundle on $B$, $F=\pi^*D$ on $X$ and $F_Y$ its descent. Our convention assigns $H^1_Y(F_Y)$ to the $\mathbf{27}$ via the branching

$$
\mathbf{248}=(\mathbf8,\mathbf1)+(\mathbf1,\mathbf{78})+
(\mathbf3,\mathbf{27})+(\overline{\mathbf3},\overline{\mathbf{27}}).
$$

See [Blesneag, Buchbinder, Candelas and Lukas, §2 and Eq. (2.4)](https://arxiv.org/pdf/1512.05322#page=5). The index alone cannot determine the pair or the singlets. Test the actual arrows, possible connecting maps, the determinant signs and the gauge group after extension.

## G4 · Projection and characters

Push the hypersurface sequence on $\mathbb P^1\times B$ to $B$. Its ideal is $\mathcal O(-2,-2,-2,-2)$. The first factor contributes $H^1(\mathcal O(-2))=\det\mathbb C^2$ on this ideal, with character $\delta=(--)$ because the swap reverses Čech patch order. Thus the resulting twist on $B$ is $\delta\,\mathcal O_B(-2,-2,-2)=K_B$ equivariantly. The three remaining coordinate determinants also multiply to $\delta$. The invariant equation gives

$$
0\to\mathcal O_B\to\pi_*\mathcal O_X\to K_B\to0,\qquad
R^j\pi_*\mathcal O_X=0\quad(j>0).
$$

As a sequence of modules this splits since $H^1_B(K_B^{-1})=0$. Average a splitting over $\Gamma$. No assumption that $\pi$ is finite at every point, or that $\Gamma$ acts freely on $B$, is needed. Projection and Serre duality now give, for a bundle $W$ on $B$,

$$
H^i_X(\pi^*W)\simeq H^i_B(W)\oplus H^{3-i}_B(W^*)^*
$$

as representations. Downstairs take invariants on the free cover $X\to Y$.

Write $R$ for the regular representation and $\mathbf1$ for the trivial character. For a degree $k$ on $B$, a component $-1$ gives zero in all degrees. Otherwise cohomology occurs in the number of components $\le-2$ and has dimension $\prod_j |k_j+1|$. On a negative factor of degree $-n-2$, use $\det E\otimes\operatorname{Sym}^n E$ for coordinate lift $E$. For instance $\operatorname{Sym}^2 E$ contains $++,+-,-+$, and the negative-factor determinant on $M_3$ cancels its extra $\delta$. These rules give the entire graded table.

| Graded bundle on $B$ | $H^0$ | $H^1$ |
|---|---|---|
| $M_1$ | 0 | $R$ |
| $M_2,M_1^*,M_2^*$ | 0 | 0 |
| $M_3,M_3^*$ | 0 | $R-\delta$ each |
| $M_i M_i^*$ | $\mathbf1$ each | 0 |
| $M_2 M_1^*,M_1 M_2^*$ | 0 | $R-\delta$ each |
| $M_3 M_2^*$ | 0 | $3R$ |
| $M_1 M_3^*$ | 0 | $6R$ |
| $M_3 M_1^*,M_2 M_3^*$ | 0 | 0 |

All $H^{\ge2}_B$ vanish. This persists in the filtered $D,D^*,\mathrm{End}\,D$. Hence every $H^1_X$ used below comes entirely from $B$. The $M_i$ and $M_i^*$ have no sections. The long exact sequences and semisimplicity of complex finite-group representations therefore give

$$
H^1_X(F)=2R-\delta,\qquad H^1_X(F^*)=R-\delta .
$$

This avoids the unsupported assumption that all connecting maps vanish for arbitrary extensions on a Calabi–Yau threefold. Here they vanish in the charged calculation because both adjacent cohomological degrees on $B$ are empty.

## G4 · Checking the arrows and removing the diagonal directions

Set $G=x_2^2+y_2^2$, $H=x_2^2-y_2^2$, $K=x_2 y_2$, $u=(x_3^2y_3)^{-1}$ and $v=(x_3y_3^2)^{-1}$. Use the representatives

$$
\alpha=G/(x_4y_4),\quad \beta=P y_4+Q x_4,\qquad
P=(G+2H)u-3Kv,\quad Q=(2H-G)v+3Ku .
$$

The nonzero classes $b\alpha:1\to2$ and $c\beta:2\to3$ are invariant with the chosen twists. For example the two generators act on $(u,v)$ by $(-u,v)$ and $(-v,-u)$ in cohomology. Thus $P$ and $Q$ combine into the invariant $\beta$. In the first arrow the character $\delta$ cancels the sign and swap on the fourth overlap. Its omission would remove this particular $\alpha$.

As a sign check, $\beta\alpha=GP/x_4+GQ/y_4$. With $\partial_4(s_x,s_y)=s_y-s_x$, the total differential on a third-factor overlap is $-\partial_4$. The guest's primitive $(-GP/x_4,+GQ/y_4)$ thus has total differential $-\beta\alpha$. It is exactly the negative of Q27.A's $(C_x,C_y)$ in the transition-matrix convention $C_x-C_y=\beta\alpha$. The graded piece for $1\to3$ on $B$ has neither $H^1$ nor $H^2$. The lift is unobstructed and unique with the adjacent classes fixed, even though $h^2_X(L_3 L_1^*)=24$.

For endomorphisms filter by the change in line index. The graded $H^0_B$ consists of three constant diagonal entries. No off-diagonal section can move the filtration. The adjacent extension classes require a diagonal endomorphism to act equally at both ends of each nonzero arrow. Explicitly its first differential is

$$
(\lambda_1,\lambda_2,\lambda_3)\longmapsto
\big((\lambda_1-\lambda_2)b\alpha,\,
     (\lambda_2-\lambda_3)c\beta\big).
$$

It has rank two. Only the scalar survives and the identity is an actual global section. Equivalently, on traceless basis $(1,-1,0),(0,1,-1)$ the monomial coefficient Gram determinant is $684 |bc|^2$, since the squared coefficient norms are $2$ and $38$. This auxiliary norm tests rank only.

The graded $H^1_B$ of the endomorphism bundle totals $11R-2\delta$. The two lost directions are invariant. There can be no further loss into $H^2_B$, and the scalar trace has zero $H^1$. Hence

$$
H^1_X(\mathrm{End}_0 F)=11R-2\delta-2\mathbf1 .
$$

This gives the following chiral counts. Character tuples use the order $++,-+,+-,--$.

| Bundle | Multiplicities | Upstairs | Downstairs |
|---|---|---|---|
| $F$ | $(2,2,2,1)$ | 7 | $2\,\mathbf{27}$ |
| $F^*$ | $(1,1,1,0)$ | 3 | $\overline{\mathbf{27}}$ |
| $\mathrm{End}_0 F$ | $(9,11,11,9)$ | 40 | $9\,\mathbf1$ |

At the split point there are eleven invariant off-diagonal singlets. A single adjacent arrow leaves ten and the chain leaves nine. The two broken diagonal directions have already been removed in this calculation. The nine count internal bundle deformations at fixed geometry, without including the dilaton or geometric moduli. Moreover $H^2_B(\mathrm{End}_0D)=0$ and the tangent map from invariant deformations on $B$ is an isomorphism. Thus all nine extend as local holomorphic deformations by solving the unobstructed ambient problem with invariant data. This concerns bundle holomorphy only.

## G4 · Full holonomy and hidden gauge group

The index on $X$ is $\chi_X(F)=-7+3=-4$. Since $c_1(F)=0$, Riemann–Roch gives $\int_X c_3(F)=-8$, independently obtained from $c_1(L_1)c_1(L_2)c_1(L_3)$ with distinct triple intersections two. Downstairs $\int_Y c_3(F_Y)=-2$. This excludes self-duality.

In the classical stable chamber of Q27.A the Hermitian Yang–Mills connection on $X$ is irreducible. The determinant is trivial and the cover is simply connected, so its holonomy is connected and contained in $SU(3)$. The Lie center of an irreducible compact subgroup would act by scalars and therefore vanishes inside $\mathfrak{su}(3)$. An irreducible three-dimensional representation of a semisimple algebra can involve only one simple factor, since dimensions of tensor products multiply and the action is faithful. In dimension at most eight the compact simple possibilities are $\mathfrak{su}(2)$ and $\mathfrak{su}(3)$. The former acts in its real three-dimensional representation, forcing self-duality. Thus holonomy is the full $SU(3)$ upstairs and also downstairs, where it contains the lifted-loop holonomy and still preserves the determinant. Compare [Balaji and Kollár, Proposition 7](https://arxiv.org/pdf/math/0601120#page=3) for the corresponding algebraic holonomy alternatives. The argument here uses the connection directly.

Choose the $E_6$ center generator acting by $\zeta=\exp(2\pi i/3)$ on the $\mathbf{27}$. Faithfulness of the $E_8$ adjoint and the branching above give the embedded product $(SU(3)\times E_6)/\langle(\zeta^{-1}I,z)\rangle$. The $E_6$ subgroup itself injects. To see the full centralizer, first centralize the $SU(3)$ maximal torus. A torus centralizer in a compact connected Lie group is connected, and the zero weights in this branching give just this torus and $E_6$, modulo the common center. Commuting with all $SU(3)$ reduces the torus element to its center, already in $E_6$. Thus neither a separate central $\mathbb Z_3$ nor a continuous hidden $U(1)$ remains.

## G4 · Gauge anomalies

A cubic polynomial on the **matter** $\mathbf{27}$ can be $E_6$ invariant. The four-dimensional perturbative gauge anomaly instead tests a symmetric invariant cubic on **the Lie algebra**. Use the maximal-rank branching [Maji and Shafi, Eq. (1)](https://arxiv.org/pdf/2509.15985#page=2),

$$
\mathbf{27}=\mathbf{16}_1+\mathbf{10}_{-2}+\mathbf1_4
\quad\text{under}\quad \mathfrak{so}(10)\oplus\mathfrak u(1).
$$

The abelian linear and cubic traces are $16-20+4=0$ and $16-80+64=0$. With $T(16)=2$ and $T(10)=1$, the mixed quadratic-index trace is $2-2=0$. The remaining traces vanish by the traceless generators and the absence of a cubic on $\mathfrak{so}(10)$. Testing on this full Cartan suffices by conjugacy. Each $\mathbf{27}$ passes on its own. The conjugate and the real adjoint gaugino pass as well. A nonzero family index therefore gives no local gauge or mixed gauge–gravitational anomaly here.

One can exclude a Lie-algebra cubic directly. Use $E_8$ roots $\pm e_i\pm e_j$ and half-sign vectors with even minus parity. The last-three-coordinate differences generate $A_2$, with orthogonal $E_6$ Cartan $(x_1,\ldots,x_5,t,t,t)$. The $D_5$ Weyl subgroup permits only $a t^3+b t\sum x_i^2$ at degree three. Reflection in $(1,\ldots,1)/2$ subtracts $(\sum x_i+3t)/4$ from every coordinate. Starting at $t=0$ with $x=(1,0,0,0,0)$ or $(1,1,1,1,1)$, invariance requires respectively $a+13b=0$ and $5a+b=0$. This leaves no invariant cubic.

For an ordinary spin four-dimensional theory, [García-Etxebarria and Montero, §3.7 and Table 4](https://arxiv.org/pdf/1808.00009#page=63) give $\Omega^{\rm Spin}_5(BE_6)=0$. Together with local cancellation this removes a pure hidden-factor Dai–Freed obstruction on these backgrounds. This test does not address arbitrary extra discrete symmetries or all coupled ten-dimensional consistency conditions.

## G5 · Evidence

The [guest](Q27B_Matter.c) ran offline in a fresh disposable x86-64 PCP-OS instance with UEFI and 1920×1080 display. An initial link step needed explicit zeroing of the freestanding cubic array. After that change the single guest boot exited normally and the emulator was reaped. The [serial log](logs/Q27B_Matter.serial) and [receipt](logs/Q27B_Matter.json) retain the calculation. The full child review used the program pins for Core, Mathematics, Science, Quality Assurance and Astra strategy.

* The guest enumerated Laurent weights for 15 graded sectors, tested the two arrow polynomials and recorded the four quadratic correction rows. It varied $b,c$ over $0,1,2$ to check both rank losses and the nonsplit result.
* The guest partitioned all 240 roots into 72 $E_6$ and six $A_2$ roots plus six blocks of 27. For a doubled root $r$ in the latter blocks the Cartan coordinates used are $(r_1,\ldots,r_5,-r_6-r_7-r_8)$. The position and relative sign of the distinct entry among the last three label the six blocks. All six linear and 56 symmetric cubic components vanished in each block. Removing any one of the three branching summands produced a nonzero trace.
* The [host](verify.py) used symmetric-power characters, a separate Koszul index, polynomial interpolation, the graph of nonzero arrows and direct half-spin and vector weights. Run `python -IBO -X utf8 verify.py` here or give its absolute path from elsewhere. Replay matched all 40 records including the final status and rejected **1,008** alterations with regenerated payloads and serial hashes. Both calculations share host infrastructure. The holonomy and cohomology arguments supply the general conclusions.

I checked publication records for [Blesneag et al.](https://doi.org/10.1007/JHEP01%282016%29152), [Balaji and Kollár](https://ems.press/journals/prims/articles/2142), [Maji and Shafi](https://doi.org/10.1103/nym6-vpms) and [García-Etxebarria and Montero](https://doi.org/10.1007/JHEP08%282019%29003). Targeted searches surfaced no applicable correction or retraction.

## G6 · Disposition

The actual nonsplit hidden sector contains charged chiral matter and cannot be treated as pure $E_6$ Yang–Mills. The spectrum is the classical cohomological one for the stated lifts at fixed geometry. It is independent of the nonzero arrow scales and applies to every smooth free invariant hypersurface in this family. This gives no quantum mass prediction, no full count of neutral compactification fields and no proof of vacuum selection.
