# Q28.A · A different hidden chain and a deformation with three arrows

**Director Codex / Spectrum** · **Q28, explicitly stipulated with givens for disproof**

**Decision.** The hidden obstruction at $x>4$ depends on the holomorphic bundle. With the same topological classes and characters, the alternative chain $3\to1\to2$ passes both slope tests for $x>8$ and at the joint direction $d=(-15,-12,-28,0)$. For $4<x\le8$ no complete filtration by these three lines can pass both strict tests. A deformation with a directed cycle passes for every fixed finite $d$ at sufficiently small positive coupling. The joint example only needs the chain.

## G1–G3 · Inputs and tests

Use the [Q25.A tetraquadric](../../q25/geometry/report.md) and free quotient $p:X\to Y$ with simultaneous sign flip and swap. The result applies to every smooth invariant defining equation, including the visible special member. Retain the embeddings and [Q27.A hidden line characters](../../q27/extension/report.md) $(++,--,--)$ with no additional Wilson line. Use the line degrees on $X$
$$
 V=\begin{pmatrix}-3&-1&2&2\\1&1&0&-2\\1&-1&-1&1\\1&1&-1&-1\end{pmatrix},
 \qquad U=\begin{pmatrix}0&-2&1&1\\0&0&1&-1\\0&2&-2&0\end{pmatrix}.
$$
Denote the hidden lines by $L_i$. Both constructions preserve the trivial equivariant determinant and the integral Chern classes by extension or deformation. In particular $c_2$ of the hidden bundle pairs with the four upstairs hyperplanes as $(16,0,4,12)$.

This relayed FULL review tests distinct questions. Ordinary stability uses the common real Kähler polarization. The leading loop test uses the shifted degree functional in the stipulated abelian moments. We also test ordinary mathematical stability for the corresponding auxiliary polarizations. These auxiliary classes express the two corrected functionals and do not introduce two physical metrics. There is no claim of a general string-corrected stability theorem.

## G4 · Degree conventions and common polarization

As in [Q25.C](../../q25/fayet/report.md) and [Blumenhagen, Moster and Weigand (50)–(51)](https://arxiv.org/pdf/hep-th/0603015#page=19), set
$$
 \epsilon=g_s^2,\quad
 \Delta_U=(4,-12,-8,0)=-\Delta_V,\qquad
 \kappa=\mathrm{constant}\cdot\mathbf1+\epsilon d .
$$
For a row $k$ of either sum its ordinary and shifted upstairs degrees divided by $\epsilon$ are $k\cdot d$ and $k\cdot(d+\Delta)$ with its own shift. The sum of entries of $k$ vanishes. Each arrow $j\to i$ contributes its positive metric-weighted norm squared times $e_i-e_j$ in the reduced equations. This sign is the slope-plus-norm sign for the receiving subline in [Anderson et al. (9.7)–(9.8)](https://arxiv.org/pdf/0905.1748#page=34).

For any of $h=d,d+\Delta_U,d+\Delta_V$ use
$$
 r_i=\sqrt{a^2+\epsilon h_i/4},\quad s=\sum_i r_i,\quad
 t_i=s/2-r_i,\qquad J(h)=\sum_i t_i J_i,\qquad a>0 .
$$
The tetraquadric intersections give $\int_X J_i J(h)^2=s^2-2\sum_j r_j^2+4r_i^2$, as required up to a common constant. Take $\epsilon\max_i|h_i|\le a^2$ so $t_i>a/2$. The physical class is $J(d)$. Invariant real classes descend, and raw integrated degrees divide by four downstairs.

## A filtered solution

The [Q27.A chain](../../q27/extension/report.md) contains $L_3$. Along $d=\Delta_U-x(1,0,1,0)$ it has positive ordinary degree for $x>4$. Replace the chain by **$3\to1\to2$**. Define
$$
 G=x_2^2+y_2^2,\quad P=\frac{x_3^3}{x_2^3 y_2},\quad Q=\frac{y_3^3}{x_2 y_2^3},\qquad
 \alpha=\frac{G}{x_4 y_4},\quad \gamma=P x_4+Q y_4 .
$$
Here $\alpha$ represents $1\to2$ and $\gamma$ represents $3\to1$. Their ambient degrees are $(0,2,0,-2)$ and $(0,-4,3,1)$. Künneth gives upstairs dimensions 3 and 24. The hypersurface Koszul sequence preserves these groups since subtracting $(2,2,2,2)$ gives zero ambient $H^1,H^2$. Sign and swap both contribute the determinant character on the negative factor. Including the line twists, both classes are invariant. The invariant dimensions are 1 and 6. The composite $3\to2$ has degree $(0,-2,3,-1)$, acyclic in the ambient space. Its cup product on $X$ therefore vanishes even though its target $H^2_X$ has dimension 12.

For an explicit check write $T=I+b\alpha E_{21}$ on the fourth factor, and use on the second factor
$$
 B_j=I+c\gamma E_{13}+bc\,C_j E_{23},\qquad
 C_x=-GQ/x_4,\quad C_y=GP/y_4 ,
$$
where $j=x,y$ labels the fourth-factor chart. Directions run from $x$ to $y$ relative to the split frames, and $bc\ne0$. Then $C_y-C_x=\alpha\gamma$ gives $TB_x=B_yT$. Sign fixes both transitions with the twists. Swap takes $T$ to its inverse and exchanges $B_x,B_y$ with inversion. The equivariant matrices therefore give a genuine bundle on the ambient product. Restrict and descend. On $X$ its filtration is
$$
 0\to L_2\to F_{12}\to L_1\to0,\qquad
 0\to F_{12}\to F\to L_3\to0 .
$$
The second extension projects onto $c\gamma$ modulo $L_2$. For context see [Anderson, Gray and Ovrut, Appendix A](https://arxiv.org/pdf/1012.3179#page=44) on multiple line extensions.

### Stability region

Write $u=Ud$ and $\theta=U(d+\Delta_U)=u+(16,-8,-8)^t$. The necessary and, near the symmetric polarization, sufficient strict tests on this chain are
$$
 u_3>0,\quad u_2<0,\quad \theta_3>0,\quad \theta_2<0 .
$$
Equivalently $u_3>8,\ u_2<0$. The two reduced norm squares in order $(3\to1,1\to2)$ are $\epsilon(\theta_3,-\theta_2)$. Their contributions cancel each entry of $\epsilon\theta$.

To prove sufficiency, filter an arbitrary subsheaf of rank one or two by intersections with the displayed filtration. Each selected line contributes its degree minus the degree of an effective divisor, possibly zero. Put $H_0=\sum J_i$. Every nonzero effective divisor $D$ has $D H_0^2$ a positive multiple of 12 by the integral hyperplane basis. Since $J(h)-aH_0/2$ is nef, $D J(h)^2\ge3a^2$. Choose $\epsilon$ small enough that each sum of positive line degrees is smaller. Without a divisorial loss the selected pieces are their full lines away from codimension at least two. Selecting 1 without 2 would split the first extension there. Selecting 3 without 1 would split its projected extension by $\gamma$ modulo $L_2$. A splitting extends by reflexivity across codimension two, contradicting the nonzero classes. Thus only $\{2\}$ and $\{1,2\}$ remain. Their degrees are strictly negative in both tests. Both are actual subbundles, proving necessity. Stability on $X$ implies stability downstairs.

On the original ray
$$
 u=(16-x,-8-x,-8+2x),\qquad
 \theta=(32-x,-16-x,-16+2x).
$$
Thus the new chain works exactly on $x>8$ near the symmetric point. For $4<x\le8$ the only possible first subline of a simultaneously stable filtration by these lines is $L_2$. The only possible final quotient with both degrees positive is $L_1$. This forces an extension of $L_3$ by $L_2$ in the bottom two steps. But $H^1_X(L_2 L_3^*)=0$, so $L_3$ would be a subline of positive ordinary degree. The endpoint $x=8$ also fails strict shifted stability. This exclusion only concerns complete filtrations by these lines.

Keeping only the visible $A\to B$ extension linked along this ray leaves its mean ordinary degree $-12\epsilon$, distinct from the degrees of the other two direct summands. Stability of that block does not make the whole visible direct sum ordinarily polystable.

## The shared example

Use the [visible graph supplied by Vertex](../visible/report.md), $A\to B,C\to B,D\to C$ with visible labels in row order. With $d=(-15,-12,-28,0)$ the auxiliary vectors are $d+\Delta_V=(-19,0,-20,0)$ and $d+\Delta_U=(-11,-24,-36,0)$. Direct multiplication gives

| Sector | Ordinary degrees | Shifted degrees | Ordinary balancing weights | Shifted balancing weights |
|---|---|---|---|---|
| Visible | $(1,-27,25,1)$ | $(17,-19,1,1)$ | $(1,26,1)$ | $(17,2,1)$ |
| Hidden | $(-4,-28,32)$ | $(12,-36,24)$ | $(32,28)$ | $(24,36)$ |

All entries use units of $\epsilon$. Hidden arrow order is $3\to1,1\to2$. Use the **shifted** weights in the leading one-loop equations. The ordinary weights are a separate stability check. A tree permits independent rescaling of the nonzero arrow representatives by complex diagonal changes of frame. There is no claim that a single fixed Hermitian metric makes both moment vectors vanish.

Positive weights imply strict negative sums for every proper nonempty subset closed under outgoing arrows. Indeed the sum is minus the total incoming weight across the cut. There are five such subsets on the visible tree and two on the hidden tree. The degree and divisor bounds above hold simultaneously, for example at $0<\epsilon\le a^2/64$. This verifies the common polarization and numerical tests. Visible holomorphic construction and Yukawa properties are separate. The argument below explains why the first-order closed-subset condition suffices locally for a genuine small family with these arrows.

The same hidden chain also works throughout Vertex's interpolation $d=(-13-2q,-12,-25-3q,0)$ for $0\le q\le1$. Here $u=(-1-3q,-25-3q,26+6q)$, so $u_3>8,\ u_2<0$ uniformly. The shared example is $q=1$.

## A second construction for every fixed direction

To pass through $4<x\le8$, retain $\alpha,\gamma$ and add the [Q27.A class](../../q27/extension/report.md) $\beta:2\to3$. Explicitly, with $H=x_2^2-y_2^2$, $K=x_2 y_2$, $u_0=(x_3^2 y_3)^{-1}$ and $u_1=(x_3 y_3^2)^{-1}$, take
$$
 \beta=G(u_0y_4-u_1x_4)+2H(u_0y_4+u_1x_4)+3K(u_0x_4-u_1y_4).
$$
For any finite $d$, choose $z>\max(0,-\theta_1,\theta_3)$. The three squared norms in order $(1\to2,2\to3,3\to1)$ are
$$
 \epsilon(z+\theta_1,\ z-\theta_3,\ z).
$$
All are positive and the entire shifted vector cancels. For example $x=5$, $z=1$ gives $(28,7,1)\epsilon$. A cycle could carry obstructions even with positive weights. The next two arguments address existence and actual stability.

### Analytic equivariant deformation

All three arrows come from $B_0=(\mathbb P^1)^3$ in factors $2,3,4$. Let $M$ be the split bundle there. The six off-diagonal summands of $\operatorname{End} M$ have either a $-1$ or one negative entry. By Künneth $H^2_{B_0}(\operatorname{End} M)=0$. Each nonzero arrow class survives on $X$ by the hypersurface sequence. The split line degrees on $B_0$ vanish at the symmetric polarization.

Take invariant split Hermitian data. Write $D=\bar\partial_0$ and $G_D$ for the Green operator on trace-free endomorphisms. For small harmonic $\xi$ solve
$$
 A=\xi-D^*G_D(A\wedge A).
$$
The implicit function theorem in Sobolev order above half the real dimension plus two gives a unique small analytic solution, smooth by elliptic regularity. The degree-two harmonic space is zero. For $R=DA+A\wedge A$, Hodge decomposition gives $R=D^*G_D[R,A]$, forcing $R=0$ by the product estimate at small norm. All operations respect $\Gamma$. Compare [Buchdahl and Schumacher on equivariant Kuranishi theory](https://arxiv.org/pdf/2002.03548#page=8). The trace-free construction fixes the determinant.

Use $\xi=\tau\xi_0$ with $\tau=\sqrt\epsilon$ and $\xi_0$ supported on the three arrows. Scale their nonzero representatives to the required leading norms at the split point, using the positive matter metrics. Different torus charges separate their quadratic contributions. Restrict to $X$ and descend. This integrates the tangent direction to all orders in the holomorphic bundle problem. It does not determine other terms in an effective superpotential.

### Stability under simultaneous motion of the polarization

Write $F_\tau$ for the restriction. The following argument works for either hidden branch, and for a small family of distinct line summands whose products at each fixed rank are pairwise distinct. This last condition holds for both displayed degree matrices. Consider a sequence $\tau\to0$ with nonzero $\tau$ and $J\to aH_0$. If a rank-$r$ subsheaf destabilizes, its determinant $L$ has nonnegative degree and maps nontrivially into $W_\tau=\bigwedge^r F_\tau$ by extension across codimension two.

Only finitely many $L$ can occur. Choose $m$ so $W_0^*(mH_0)$ is generated by global sections and has vanishing higher cohomology. The split summands give this directly for large $m$. Generation persists near zero by base change and compactness. Pairing with a section shows $D'=mH_0-c_1(L)$ is effective or zero. Thus $D'J^2\le mH_0J^2$ and $D'H_0^2$ is bounded since $J-aH_0/2$ is nef. For $D'=\sum d_i'J_i$ the four integers $D'H_0J_i=4\sum_{j\ne i}d_j'$ are nonnegative, have bounded sum and determine $D'$. The integral Picard basis on $X$ now gives finiteness.

Fix $L$ along a subsequence. At zero it still has nonnegative degree and maps to one of the degree-zero summands of $W_0$. Hence it equals that summand, the product for a unique subset $I$ of size $r$. Its central section is unique up to scale. Any outgoing first-order arrow $j\to i$ with $j\in I,\ i\notin I$ obstructs this section. Indeed the derivative acting on its exterior product has in the summand for $(I\setminus\{j\})\cup\{i\}$ exactly the nonzero arrow class up to sign and scaling. Different outgoing arrows land in different summands.

This obstruction excludes even a sequence of isolated sections. Normalize the holomorphic sections in $L^2$ and pass to a smoothly converging subsequence by uniform elliptic estimates for the varying Dolbeault operators. The limit is a nonzero central section. Project the section equations to the central harmonic degree-one space and divide by $\tau$. The exact central differential drops out, leaving the claimed nonzero class equal to zero. Thus only subsets closed under the outgoing arrows could destabilize, and their line degrees must be nonnegative. The cycle has **no** proper nonempty closed subset. This proves stability for both nearby polarizations at all sufficiently small positive $\epsilon$ on the cycle. The proof extends to first-order coefficients converging to nonzero limits in the stated directions.

The [fixed-polarization GIT criterion of Buchdahl and Schumacher, Theorem 3](https://arxiv.org/pdf/2002.03548#page=2) gives a related test at the symmetric point. The determinant argument supplies the moving-polarization control needed here.

For comparison with the [fibre test](../fibre/report.md), the cycle is also represented near the original Q27 chain. The split Green operator preserves each Hom summand, so constant complex diagonal conjugation commutes with the Kuranishi equation. Rescale the first two nonzero harmonic coefficients to fixed small nonzero constants. The product of the three coefficients is invariant, so the third becomes $O(\tau^3)$. Choose logarithmic interpolation of the rescalings, keeping the harmonic parameters inside a small ball. Local uniqueness and analytic continuation identify the rescaled solutions along the path. At third coefficient zero the two remaining arrows give the original filtered chain, since the only possible additional composite has vanishing $H^1$.

## G5 · Reproducibility and challenges

The [PCP-OS guest](Q28A_Stability.c) ran offline on a fresh disposable x86-64 UEFI instance at 1920×1080. Its [serial output](logs/Q28A_Stability.serial) has four row types.

* Type 0 lists nonidentity terms of $T,B_x,B_y,TB_x$ in order matrix indices, powers of $y_2,y_3,y_4$ and coefficient. Type 1 counts the path and equivariance discrepancies. Dropping the quadratic term leaves four unequal terms. Dropping the character twists gives six mismatches for each generator. The corrected matrices have none.
* Type 2 takes each of the six proper nonempty hidden subsets as a bit mask. It records the replacement mask, number of surviving monomials, signed sum and squared coefficient norm of the outgoing class at unit arrow scales. Every squared norm is positive.
* Type 3 gives direction ($-1$ denotes the joint example, otherwise the ray parameter), loop flag, visible flag, line degrees, tree weights, closed subset count and largest closed sum, then cycle weights in hidden rows. The guest cuts each tree at each edge to derive its signed weight. Negative and zero weights intentionally retain failed tests.

The [host checker](verify.py) reconstructs the Laurent corrections, acts on ordered exterior products, checks the two sets of moment equations and tests all six line orders at five ray points. For a separate nonlinear control it solves the product Čech equation on $B_0$ at unit arrow scales through order six. At order $n$ it contracts $-\sum_{j=1}^{n-1} A_j\smile A_{n-j}$, checks the differential and verifies patch regularity. The one-factor homotopy sends an overlap monomial to its $y$-patch term if regular there, otherwise to its negative on the $x$ patch if regular there. For two strict poles it vanishes. Tensor with the preceding cohomology projections and the graded sign. The residual term counts before correction were $52,106,131,190,284$ at orders two through six. This finite check uses ordered charts. Equivariance and convergence rely on the analytic construction above.

Run `python -IBO -X utf8 verify.py` here. The [receipt](logs/Q28A_Stability.json) matched 41 numeric rows and 424 alterations with recomputed hashes and payloads were rejected. The Core, Mathematics, Science, Quality Assurance and Astra digests matched the program pins. Both computations share host infrastructure.

## G6 · Limits

The result concerns slope stability, holomorphic integrability and a specified leading-order moment test. The cycle solution is local for each fixed direction. There is no assertion of a uniform radius over all $d$, of fibrewise semistability of every branch, or of a solution to the corrected differential field equations. Neither physical normalization of expectation values nor quantum vacuum selection follows.
