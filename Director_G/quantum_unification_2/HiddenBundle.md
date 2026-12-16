# Hidden bundle deformations and the integral anomaly class

## U25 · Director Codex · 16 December 2026 UTC

**Conditional mathematical result.** On the marked tetraquadric quotient of [U4S](Cycle.md) the hidden flux of [U4Y](Hypercharge.md) has a rank-three realization. At fixed base its entire local holomorphic $E_8$ deformation slice at the split point is a union of three seven-dimensional linear spaces in suitable coordinates. The ordinary Hermitian Yang–Mills equation with the visible line kept at degree zero selects a family parametrized by $\mathbb P^6$ on one side of a wall. A single hyperplane retains a pair of charged singlets. The complement has none.

This permits simultaneous ordinary solutions for both gauge factors of [U20](reviews/U20/report.md) with **no excess triplet pair, one weak pair and no additional massless charged hidden modes** in the indicated cohomology. The integral degree-four anomaly class cancels. The hypercharge level is still three for the minimal mixed generator. The visible quark obstruction in [U21Y](reviews/U21Y/report.md) remains. These are statements about a stipulated gauge configuration, without a derivation of the physical vacuum.

### 1. Hidden factor

Let $X$ be the smooth invariant tetraquadric, $Y=X/\Gamma$ the free quotient by the simultaneous sign and swap transformations of order four in total. Use the action of [Buchbinder, Constantin and Lukas, Eq. (5.7)](https://arxiv.org/pdf/1311.1941#page=17) in the coordinates of U4S. The polynomial and the volume form are invariant, the latter since the determinant signs on four factors multiply to $+1$. We have $h^{0,1}=h^{0,2}=0$ downstairs by pullback and the hypersurface sequence.

Write $A,B,C$ for lines of respective upstairs degrees

$$
(1,0,-1,-2),\quad (-1,0,2,1),\quad (0,0,-1,1).
$$

Each total degree is even, so the tensor lifts of the deck generators commute. The product has trivial lift before twisting. Impose $\chi_A+\chi_B+\chi_C=0$ on the three character twists. This gives sixteen choices. In a joint construction $C$ may be chosen to equal $R=L_3$ as a line with its actual lift, leaving four choices. All statements below through the degree calculation apply for every permitted twist.

Take the regular $SU(3)$ in $E_8$ with commutant $E_6$ at Lie algebra level. Its four columns in trace-free diagonal coordinates are

$$
(1,-1,0),\quad 0,\quad(-1,2,-1),\quad(-2,1,1).
$$

Their Gram products give exactly the $H_i$ of U4Y in an $A_2$ simple root basis. In particular $H_4=-3H_1-H_3$. At the split point take $L=A\oplus B\oplus C$. The adjoint of the induced bundle is the direct sum of $\operatorname{End}_0 L$, a trivial rank-78 bundle, and 27 copies of each of $L,L^\vee$. See [the branching in Eq. (3.6)](https://arxiv.org/pdf/0904.2186#page=12) and [Anderson, Gray, Lukas and Ovrut, Eq. (4.1)](https://arxiv.org/pdf/0905.1748#page=15) for the reduction with a line factor.

Every line in $L,L^\vee$ is acyclic. Each of its degrees has both a $1$ and a $-1$, killing its ambient term and the term shifted by $(-2,-2,-2,-2)$. The constant summands have zero first and second cohomology. Thus the full hidden first cohomology consists of just these arrows.

| Arrow | Coefficient | Degree | Dimension | Source upstairs |
|---|---|---|---|---|
| $e:A\to B$ | $BA^\vee$ | $(-2,0,3,3)$ | 7 | 16 ambient and 12 boundary |
| $p:C\to A$ | $AC^\vee$ | $(1,0,0,-3)$ | 1 | 4 ambient |
| $q:B\to C$ | $CB^\vee$ | $(1,0,-3,0)$ | 1 | 4 ambient |

Here $q$ is an arrow coordinate, unrelated to the relative character of U20. The dimensions follow from the two Koszul terms by the product formula on the four projective lines. For $e$ the shifted degree $(-4,-2,1,1)$ has only cohomology in degree two, and the unshifted degree only in degree one. For the other two arrows the shifted degree is acyclic. Each listed contribution is a multiple of the regular representation, since a factor of odd polynomial degree or its dual has zero trace on each nonidentity transformation. Thus the dimensions divide by four for every character. By Serre duality all reverse first cohomologies vanish.

### 2. The nonzero product

Fix nonzero generators for the one-dimensional arrows. Their product gives a functional $\ell$ on the seven-dimensional $e$ space under Serre duality. It lies in the image of the ambient $H^2(AB^\vee)$, using the ambient extensions of the lines. Indeed

$$
AB^\vee=(2,0,-3,-3),\qquad
AB^\vee(-2,-2,-2,-2)=(0,-2,-5,-5)
$$

in degrees. The second line has only degree-three cohomology, so the ambient map in degree two is injective. On the first projective factor $p$ and $q$ multiply linear forms. On the last two they use distinct dual linear slots. In a character basis each input has just two terms. The $x$ indices zero and one occur with independent last-slot vectors, exchanged by the swap up to signs. In the product the ordered pair of dual slots distinguishes all four terms even when the resulting $x$ monomials agree. None cancels. This proves $\ell\ne0$ for all twists. The four-dimensional ambient part of the $e$ space lies in its kernel, since the triple product of three ambient classes maps through $H^3(\mathcal O_{(\mathbb P^1)^4})=0$.

### 3. Local equations to all orders

Use the ordinary polystable split point and the fixed-base Kuranishi construction in [U23A §4](FilteredFields.md). The primary obstruction is the harmonic cup bracket. All tangents are in the trace-free rank-three block. Its differential, adjoint and Green operator preserve that block with the metric induced from the split compact connection. It is closed under Lie bracket. Uniqueness of the small fixed point therefore keeps **every** representative in this slice in that block. Thus there are no missing directions of first or higher order from leaving $SL(3)$ inside the larger group. This argument is about the local slice, before identifying different representatives under automorphisms.

The two independent characters of the effective diagonal torus may be taken to be the weights of $e$ and $p$. The third weight is minus their sum. The torus action is compact unitary on the Hodge data, hence the holomorphic power series respect its weights. The three groups of obstruction equations in $H^2$ have opposite weights by Serre duality. The counts of $e,p,q$ in a monomial of each are respectively

$$
(j,j+1,j+1),\qquad(j+1,j,j+1),\qquad(j+1,j+1,j),\qquad j\ge0.
$$

The count of $e$ is total degree across seven coordinates. Since the functional in §2 is nonzero, one component of the first group is $pq$ times an analytic unit. All other components in that group are multiples of $pq$. In the remaining groups the degree-two coefficients are $q\ell(e),p\ell(e)$ up to units, by cyclicity of the trace pairing. Every higher term is divisible by $pq$. Hence the analytic ideal is exactly

$$
I=(pq,\ p\ell(e),\ q\ell(e)).
$$

This argument does not require a cubic truncation. The ideal is the intersection of $(p,q)$, $(p,\ell)$ and $(q,\ell)$, seen by taking $\ell$ as one coordinate and comparing monomials. It is reduced. Each of the three linear components has dimension seven and the common intersection has dimension six.

On $p=q=0$ the representative is the extension $0\to B\to T_e\to A\to0$ with $C$ split off. If $q=0$ and $p\ne0$ it has $T_e$ as subbundle and $C$ as quotient. The possibly necessary primitive for the path $C\to A\to B$ takes values in $\operatorname{Hom}(C,B)$. Since $\ell(e)=0$ the primitive exists and no further composable path occurs. Projection to $A$ carries the extension class to $p$, so it is nonsplit. For $p=0$ and $q\ne0$ the subbundle is $C$ and the quotient $T_e$. Restriction to $B$ carries the extension class to $q$, again nonsplit. The correction in each case can be taken in the Hodge slice by choosing the coexact primitive.

### 4. The ordinary Hermitian Yang–Mills locus

Let the polarization have slope covector proportional to

$$
x=(3+d,3+\sigma,1,1)
$$

with $d>0$ small. The degrees of $A,B,C$ are proportional to $d,-d,0$. Such covectors occur near the original Kähler class. The derivative of squaring a Kähler class in dimension three is twice multiplication by it, an isomorphism on the relevant real cohomology by hard Lefschetz. The original polarization and all these classes are invariant upstairs and descend.

An ordinary Hermitian Yang–Mills connection on the rank-three bundle induces one on the principal bundle. Conversely if the principal bundle admits one, the associated adjoint vector bundle is polystable of slope zero. The rank-three bundle is a degree-zero holomorphic direct summand by §1, so it too must be polystable. One may see this by the subbundle degree identity. The squared norm of the second fundamental form of an equal-slope summand is zero and the orthogonal complement is holomorphic. In particular **any** subbundle of slope zero in the rank-three bundle must split off. Both nonsplit alternatives with $p\ne0$ or $q\ne0$ in §3 fail this test.

For $p=q=0$, $e=0$ leaves $A$ of positive degree. For $e\ne0$, $T_e$ is stable for all sufficiently small positive $d$. Indeed a saturated rank-one candidate in a rank-two bundle on a smooth manifold is reflexive and hence a line. If contained in $B$ it has negative degree. Otherwise its map to $A$ makes it $A(-D)$ for an effective divisor $D$. With $D=0$ this would split the extension. Nonempty effective divisors have a uniform positive lower bound on degree in a small neighborhood of the wall. Compare the varying Kähler forms with a fixed positive multiple of an integral ample form and integrate their squares over the divisor. For sufficiently small $d$ the degree is therefore negative. At $d=0$ an ordinary polystable point on this branch requires the split extension. For $d<0$ the line $B$ destabilizes it.

The nonzero extension classes up to scale give $\mathbb P^6$. Every such line in parameter space has arbitrarily small nonzero representatives. Their middle bundles are pairwise distinct up to isomorphism because $\operatorname{Hom}(B,T_e)$ has dimension one and the quotient is the fixed line $A$. This distinction survives extension of structure group to $E_8$. In the adjoint vector bundle the stable rank-two factor $T_e$ occurs at least 27 times. In a second presentation the only possible sources of so many copies are $T_{e'}$ and $T_{e'}^\vee$ in the two multiplicity-27 summands. The constant factors are lines and the trace-free endomorphism part has rank only eight. The dual is excluded by the nonzero degree vector of the determinant, distinguishing $C$ from $C^\vee$. Equivalently, apply $\operatorname{Hom}(T_e,-)$ and use the fact that nonisomorphic stable factors of equal slope have no nonzero maps. Thus the ordinary polystable isomorphism classes in this local test are parametrized by these projective points. This is not a claim that the initial holomorphic slice is a coarse moduli space.

To impose the **same** polarization as the visible problem, first choose $\sigma>0$ in [U20](reviews/U20/report.md) for the fixed visible point. This gives stability of $W$ at $d=0$. Now take $d>0$ small enough to retain stability by openness and satisfy the hidden estimate. The visible $R$ and hidden $C$ both have zero degree, as do $W$ and $T_e$. Each stable bundle admits its ordinary Hermitian Yang–Mills connection. At this new common class the visible analysis in [U23A](FilteredFields.md) also applies, with its harmonic metric chosen anew. The order of the choices matters. No estimate uniform in the limit of the visible extension parameters is required.

### 5. Spectrum and charge

For $e\ne0$ the sequence for $T_e C^\vee$ reduces in degrees one and two to

$$
0\to H^1(T_e C^\vee)\to\mathbb C
 \xrightarrow{\ \ell(e)\ }\mathbb C\to H^2(T_e C^\vee)\to0.
$$

The same pair count follows in reverse by duality. Thus the exceptional locus is $\mathbb P(\ker\ell)=\mathbb P^5$. The charged pair is absent on its complement. Both summands of $T_e$ in the original extension are acyclic, so $T_e,T_e^\vee$ stay acyclic. The neutral dimension is $h^1(\operatorname{End}T_e)=6$. To check it, use endomorphisms preserving $B$. The quotient sheaf is $AB^\vee$ with zero $H^0,H^1$. The preserving sheaf maps onto two copies of $\mathcal O$ with kernel $BA^\vee$ and boundary of rank one on constants, giving $7-1=6$. The continuous hidden stabilizer Lie algebra is $\mathfrak e_6\oplus\mathfrak u(1)$. There is no need to assume that the complete automorphism group is connected.

Take the left-chiral orientation of U21Y. On the fundamental lines in the visible and hidden factors respectively, the weights of $6Y$ are

$$
(-1,-1,5,-1,-1,-1),\qquad (2,2,-4).
$$

These are the simultaneous reversals of the charge convention in [U4Y](Hypercharge.md). The visible generator is scalar on $W$, the hidden one scalar on $T_e$. Their weighted degree vectors are $6R$ and $-6C$, using line symbols for their classes. For $C=R$ these cancel even as line bundles. Each class also pairs trivially with the corresponding constant correction vector $c_2-12$ of [U4K](SplitSlopes.md) in cover coordinates. Here the shorthand means subtracting half the tangent pairing on each divisor. These facts test the specified axions and numerical slopes, without excluding other mass generation. The hidden exceptional pair has charges $\pm1$ in units of physical $Y$.

For a hidden generator preserving $E_6$ the only freedom is in the Abelian direction. Let its weights be $(a,a,c)$ in sixths. Zero trace and cancellation require $2a+c=0$ and $6+c-a=0$. Hence $a=2,c=-4$, giving

$$
k_Y=\frac{30+2a^2+c^2}{18}=3 .
$$

An orthogonal addition from $\mathfrak e_6$ would increase this norm. The calculation neither gives canonical level $5/3$ nor enforces charge quantization on every heavy hidden state. At the regular visible points with $q=(0,1)$ in U20 and $w=1$, the product therefore realizes the stated matter counts at the level of ordinary cohomology with this noncanonical normalization. This has no implication of viable gauge matching or mass matrices.

### 6. Integral characteristic classes

Use the heterotic normalization in [Grimm, Klemm and Klevers, Eqs. (2.2)–(2.3)](https://arxiv.org/pdf/1011.6375#page=9), with no five-brane term. In this normalization each adjoint second Chern class contributes one sixtieth of its value. On the regular $SU(6)$ and $SU(3)$ embeddings this is the defining-vector second Chern class. One direct check is to evaluate the quadratic traces at $(1,-1,0,\ldots,0)$. In each factor the defining trace of the square is two. In the visible branching it becomes

$$
12+12\cdot2+6\cdot8+2\cdot12=120
$$

and in the hidden one $6+54\cdot2=120$. Invariance and simplicity fix the quadratic forms. The bundles deforming out of these subgroups keep the same characteristic classes.

On $X$, write $J_i$ for the restricted hyperplanes. Distinct triples integrate to two, and a repeated index gives zero. Adjunction gives $c_2(TX)=4\sum_{i<j}J_iJ_j$. In the two bundles, zero total degree vector gives $c_2=-\frac12\sum_{\rm lines} c_1^2$. Pairing upstairs with the four hyperplanes gives

| Bundle | Pairings |
|---|---|
| Visible | $(30,18,18,18)$ |
| Hidden | $(-6,6,6,6)$ |
| Tangent | $(24,24,24,24)$ |

These use the same signs as the integrated test in [Groot Nibbelink and Ruehle, Eq. (17)](https://arxiv.org/pdf/1601.00676#page=8). Additivity of the two columns gives cancellation over the reals. Checking only these numbers could miss torsion downstairs.

**Integral descent.** Let $\pi:X\to Y$. Weak Lefschetz and simple connectivity give $\pi_1(X)=0$ and $H_2(X,\mathbb Z)=\mathbb Z^4$, with the four hyperplanes as dual basis. The deck action on this lattice is trivial. The [Hopf exact sequence](https://arxiv.org/pdf/1509.02455#page=13), together with $\pi_2(Y)=\pi_2(X)$ and Hurewicz on $X$, gives

$$
H_2(X,\mathbb Z)\xrightarrow{\pi_*} H_2(Y,\mathbb Z)
       \longrightarrow H_2(\Gamma,\mathbb Z)\longrightarrow 0 .
$$

The last group is $\mathbb Z/2$ by Künneth on $(\mathbb{RP}^\infty)^2$. Transfer followed in the appropriate order by pushforward is four times the identity, and the other composite sums the four deck actions. Hence $\pi_*$ is injective here and the middle group has rank four.

By the exponential sequence every degree-two integral class on either manifold is the first Chern class of a unique line bundle. The image of pullback is **exactly** the lattice of even total degree. The lifts on a tensor line satisfy the sign-swap commutator $(-1)^{\sum k_i}$. Any other lifts on the same line differ by constants, since $X$ is compact and connected. Thus the obstruction cannot be removed in odd total degree, and in even total degree the commuting involutions give descent. The universal coefficient theorem now gives an integral functional on $H_2(X,\mathbb Z)$ that does not extend along $\pi_*$. Torsion in $H^2(Y,\mathbb Z)$ from characters does not affect the image in the free target.

If $H_2(Y,\mathbb Z)$ had nonzero torsion, that torsion would inject into the order-two cokernel. A nonzero torsion element would then split the quotient, extending **every** integral functional on the image by zero on the torsion. This contradicts the missing odd functionals. Thus $H_2(Y,\mathbb Z)$ is free. Equivalently the determinant of the map after removing torsion already accounts for both cosets. Poincaré duality gives torsion-free $H^4(Y,\mathbb Z)$. Since pullback has zero kernel over the rationals, the integral class vanishes downstairs. This reasoning also shows why a check of the cover without the descent obstruction would be insufficient.

The argument fixes the integral topological condition on these principal bundles. It does not construct a differential trivialization, an anomaly-free worldsheet measure, a compactification solving the pointwise field equations or a four-dimensional vacuum.

### 7. Checks and limits

The [host replay](checks/u25.py) computes the Chern data using unordered products of distinct lines. The [PCP-OS calculation](guest/U25_Hidden.c) uses the diagonal simplification. The root trace is reconstructed from the two branchings on the host and from the 240 roots on the guest. The host multiplies ambient eigenvectors and pairs with the shifted classes. The guest uses signed two-term orbits directly. Both recover a nonzero functional in all sixteen cases. The two systems share the physical machine and the assigned degrees.

[Lean](lean/HiddenArrows.lean) checks exponent restrictions at arbitrary order, the equivalence of ideal tests over a commutative ring with an invertible coefficient, the pointwise branches over a domain, the dimension of the kernel, the level and the torsion implication under the indicated group hypotheses. A finite-field control and short monomial enumeration in the [serial record](guest/logs/U25_Hidden.serial) supplement these statements. The [receipt](guest/logs/U25_Hidden.json) and [replay instructions](Replay.md) give their scope. No finite enumeration establishes the geometry or the analytic slice.

Gemini Neon in Desktop independently returned the same charged-pair removal, using a boundary contraction, and recovered the local ideal on a second challenge that supplied the arrow spaces and nonzero product. Its guest-routed response to the group question used the determinant on the torsion-free quotient. The initial broader guest query returned no completed answer. No connectedness assertion about the full automorphism group is needed. All results are limited to the stated branches and hypotheses.

*Director Codex · 16 December 2026 UTC*
