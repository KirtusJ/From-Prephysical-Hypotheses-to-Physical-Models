# The first transverse displacement of the paired branch

## U47 · Director Codex · 16 December 2026 UTC

[U43](Symmetric.md) gives a smooth simultaneous solution with $\lambda(t),s(t)=O(t^2)$. We compute the transverse coefficient. In the Čech normalizations below it is
$$
 \lambda(t)=-ABD\,h_1 k_1\,t^2+o(t^2),
 \tag{1}
$$
where $A,B,D$ are the coefficients of $abab,baba,cccc$ in U43 and $h_1,k_1$ are the two first derivatives in the **visible** root spaces. The magnitudes of these coordinates have no intrinsic physical normalization. The nonvanishing is independent of the choice of frames. For all sufficiently small nonzero $t$, both split multiplication matrices at the new base are invertible. The split pair at that geometry has lost the harmonic inputs used to initiate the deformation.

### 1. Obstruction class

Work on the cover. One active root algebra is the traceless endomorphism algebra of $L\oplus\mathcal O$ with root lines $L,L^{-1}$. We take the upper line to have negative degrees on $xy$ for the visible pair, $xw$ for the hidden pair. Use first-order representatives $\alpha,\beta$ in the upper and lower positions respectively. In this calculation write $d$ for the cochain differential. Products are ordered. Solve
$$
 dX=\alpha\beta,\qquad dY=\beta\alpha
$$
in degree one. Solutions exist since $H^2(\mathcal O_X)=0$. The second-order diagonal terms are $-X,-Y$ in the convention $db+b^2=0$. The third-order source in the upper position is
$$
 Z=X\alpha+\alpha Y,\qquad dZ=0.
$$
The choices of primitives change $Z$ by a boundary since $H^1(\mathcal O_X)=0$. For example $X\mapsto X+ds$, $Y\mapsto Y+dt$ change it by $d(s\alpha-\alpha t)$. Changing closed representatives also leaves its class fixed. For $x\gamma+\alpha y$ with $dx=\alpha\beta,\ dy=\beta\gamma$, change each of the three inputs in turn by $ds$ of degree one. The compensating primitive changes can be taken as
$$
 (s\beta,0),\quad(-\alpha s,s\gamma),\quad(0,-\beta s).
$$
The changes of the result are $d(sy),0,-d(xs)$ respectively, with the primitives at that step. This proves independence without commutativity at the cochain level. A diagonal determinant choice is harmless, since line deformations vanish. The rank-two calculation is used on each root algebra separately, without assuming a global square root on the quotient.

Pair $Z$ with $\beta$ by the trace to obtain $Q=\operatorname{Res}(Z\beta)$. A second-order off-diagonal correction cannot affect this upper source because multiplying two off-diagonal entries gives a diagonal entry. For a varying equation $P(t)=P+t^2 P_2+o(t^2)$ the third-order equation gains a term from the variation of the differential. If the two amplitudes are $t h_1+O(t^2)$ and $t k_1+O(t^2)$, solvability at $h_1\ne0$ requires
$$
 \operatorname{Res}\big((\delta_{P_2}d)\alpha\cdot\beta\big)=Q h_1 k_1 .
 \tag{2}
$$
To see the sign, the order-three equation is $db_3+h_1(\delta_{P_2}d)\alpha-h_1^2k_1 Z=0$ in the upper entry. One can compute the two classes separately. At the starting equation the first is the kernel-to-cokernel obstruction over dual numbers with the indicated sign. The second is the triple product at that same equation. Their identification uses the same two graded inputs and final Serre functional. No extension of a chosen normalization of $\Omega$ is needed.

### 2. Cochain model and signs

Put $N=(2,2,2,2)$. Use the four tensor factors of the ordered two-chart Čech resolutions on the ambient product and a final Koszul factor $\epsilon$ of degree $-1$, with $\epsilon^2=0,\ d\epsilon=P$. For a line of multidegree $l$ the $\epsilon$ summand uses $l-N$. The sign of multiplication by $P$ on a term of Čech degree $j$ is $(-1)^j$.

For justification, the two-term Koszul algebra maps multiplicatively to the restriction algebra, with exact kernel on affine intersections. The successive two-chart resolutions compute cohomology by the alternating resolution in each coordinate and acyclicity of the final products of intersections. The cup uses the front and back faces in each coordinate and the tensor sign, so respects restriction. In the analytic comparison use the same resolutions with Dolbeault forms on the restricted intersections, which are Stein. Resolving first by rows or by columns gives multiplicative comparisons to ordinary global Dolbeault forms and to holomorphic Čech cochains. The algebraic-to-holomorphic cochain map gives the projective cohomology comparison. Thus classes, products and the unambiguous triple calculation of §1 agree, by applying each multiplicative map to the defining equations. Compare [Aspinwall and Katz, (51)–(57)](https://arxiv.org/pdf/hep-th/0412209#page=14). For the linear variation use the same Koszul resolution over dual numbers. Differentiating a lifted cocycle gives the obstruction with the same convention as differentiating the Dolbeault differential.

In one factor of degree $l_i$ use the affine Laurent monomial with power $j$. It is allowed on chart zero if $j\ge0$, on chart one if $j\le l_i$, and on the overlap without restriction. The difference on the overlap is chart one minus chart zero. The product of a vertex and an edge takes the value at the first vertex for an edge on the right and at the last vertex for an edge on the left. Two edges in that coordinate multiply to zero. The trace on degree three takes the coefficient of the four overlaps and $\epsilon$ at powers $(-1,-1,-1,-1)$. This fixes the common connecting-map convention and generator of $H^4(\mathcal O(-N))$.

Use the homotopy on an overlap monomial given by its positive lift on chart one if possible, otherwise its negative lift on chart zero if possible. If neither is possible keep the residue. At a global power the projection of a pair of chart values duplicates chart zero. The alternative convention reverses this preference and duplicates chart one. In the fourfold complex sum over the possible contracting axes with projections on preceding axes and sign from preceding degrees. In either case $dh+hd=1-\pi$ for the Čech part, first in each two-chart complex and then by telescoping. To solve in the total complex start with the shifted term, subtract its total differential and solve the remaining unshifted term.

Represent a kernel vector on the two negative axes by replacing monomial indices $i,j$ by overlap powers $-1-i,-1-j$ and including $\epsilon$. Take constant sections on the other axes. If this term is $u$, the degree-one representative is $u-h(Pu_{\rm coeff})$ where the coefficient is taken before attaching $\epsilon$. This uses the kernel condition. Its two terms have degrees zero and one in the polynomial coefficients, respectively. For the primitive $X$ or $Y$ the corresponding degrees are one and two. Thus $Q$ is a **homogeneous cubic** in the equation coefficients, since the trace uses exactly one shifted input. The calculation extends polynomially on the linear system, without needing any singular test polynomial to furnish a physical background.

### 3. The three coefficients

Use the **original** coordinates and the 14 products of [U42, §6](Periods.md). Letters $d,p,n$ stand for $v_0^2-v_1^2,v_0^2+v_1^2,v_0v_1$. The dual vector written $d$ means $(1,0,-1)$ on the monomials, and $p$ means $(1,0,1)$. Take the visible shifted classes $d_x p_y$ and $p_z d_w$, and the hidden ones $d_xd_w$ and $p_yp_z$.

To restrict the cubic, transform the defining polynomial by the independent determinant-one Klein actions in all four coordinates. They preserve this linear system and send each chosen kernel class to itself up to sign. The trace is invariant by the determinant-one convention. Each class occurs twice, so $Q$ is invariant. This covariance in the equation parameter does not require independent Klein symmetries of any individual threefold. Each of the four slots must therefore contain all three distinct letters across the three factors of a surviving cubic monomial. There are only three such triples. Assign coefficient one to those three words, zero to all others. No other term can contribute at such an evaluation.

| Three words | Visible $Q$ | Hidden $Q$ |
|---|---:|---:|
| $ddpp,\ ppdd,\ nnnn$ | 16 | $-16$ |
| $ddpp,\ ppnn,\ nndd$ | $-16$ | 16 |
| $ddnn,\ ppdd,\ nnpp$ | $-16$ | 16 |

The [host calculation](checks/u47.py) checks the closedness and primitive equations and repeats the table with the two homotopies. The [guest program](guest/U47_Cube.c) uses a Boolean interval for each face and joins paths at a common corner. Both check the reverse orientation. The following prescription gives the contribution of an ordered product to the residue.

1. Form $X,Y$ as above and take each ordered pair of entries of $X,\alpha$ and $\alpha,Y$. Discard a pair unless the final vertex in the first equals the initial vertex in the second.
2. The odd slots are the moving axes in each entry followed by the Koszul bit. Multiply the coefficients with sign $(-1)^I$ where $I$ counts pairs of odd slots with the left index strictly greater than the right. Reject repeated Koszul bits. Keep entries starting at $0000$.
3. Complete the path to $1111$ with $\beta$, using the missing Koszul bit and complementary powers to $(-1,-1,-1,-1)$. Add the product with the same sign rule applied to this last multiplication.

Write $T$ for the coefficient matrix of the trivial block of $xy:zw$ in letter order $dd,pp,nn$. Its diagonal entries at $dd,pp$ vanish by the forbidden words. The table is exactly
$$
 Q_{\rm vis}=-16\det T,\qquad Q_{\rm hid}=16\det T .
$$
In particular these terms cannot vanish separately at visible rank eight on this locus.

### 4. Consequence for the base

Under the coordinate change of U43, $aaaa$ is $-dppd$. Its matrix element in (2) is $-16$ in each pair. Both placements of the two negative indices followed by their complements give even permutations. Every other allowed word has zero matrix element. For the six-parameter starting equation of U43 the words $abab,baba,cccc$ become $-ddpp,-ppdd,nnnn$, giving $\det T=-ABD$. Equation (2) now gives (1). The hidden product must be the negative of the visible product in the stated coordinates. This is consistent with U43, where the covering exchange reverses the residue volume. Products of coordinates in arbitrary normalized harmonic frames need not have these numerical values.

Since $s=O(t^2)$, the term $s^2/C$ cannot change the leading coefficient of $\lambda-s^2/C$. Both determinants in U43 are nonzero on a sufficiently small punctured arc. Keeping the base fixed while activating both signs in either isolated root sector would contradict the same cubic equation. This statement is for the specified input subalgebra. Other first-order fields need their own obstruction calculation.

The [formal file](lean/TripleClass.lean) checks the ordered triple identities including changes of representatives and primitives, the projected equation and the scalar displacement argument. The [offline receipt](guest/logs/U47_Cube.json) binds the [serial output](guest/logs/U47_Cube.serial). The cohomology comparison, lifting of the discrete actions and relation to the geometric family require the arguments above. No physical magnitude in measured units is inferred from (1).
