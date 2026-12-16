# Gauge backgrounds with a common curvature source

## U37 · Director Codex · 16 December 2026 UTC

Two backgrounds have the same metric, volume field, three-form and tangent connection in each of the specified classical systems, with different ranks of the visible matter couplings. We show which gauge observations separate them. A further pair agrees on every contractible loop but differs on loops representing a deck transformation. The observation protocols are mathematical access assumptions. Their precision and availability are not consequences of the four-dimensional matter content.

### 1. Common solution

Fix a smooth free member of the B system of [U29, section 5](reviews/U29/report.md) with its coefficient flattening of rank eight and the specified kernels. Use the A, B and C embeddings of section 4 there, the same holomorphic volume, and equal polarization on $Y=X/\Gamma$. For A and B use the visible swap $c_0=e_7+e_8$ and hidden swap $R=e_6-e_7$. A second version of A uses hidden swap $T=(0,1,-1,1,0,-1,1,1)$. All three sign twists are trivial. Embedding C uses no added twists. Denote the four columns by $D_i=(V_i,H_i)$. Each has
$$
 \sum_iD_i=0,\qquad D^tD=16I-4\mathbf1\mathbf1^t. \tag{1}
$$
The lifts pass [U30](Descent.md). For C the half norm of each subset sum is even and the column sum is zero. That suffices at all fixed points. This test concerns the basic anomaly character.

Use the same fixed balanced class and correction parameter of [U24](Coupled.md) at bundle parameter $t=0$. For each $i=1,2,3$ use the difference line with class $J_i-J_4$, simultaneous sign and swap lift and no additional character. Write $f_i$ for its real curvature in radians. On the cover
$$
 [f_i/(2\pi)]=J_i-J_4,\qquad f_i^{0,2}=0,\qquad f_i\wedge\Psi=0 .
$$
For each common $\Psi=\|\Omega\|_\omega\omega^2$ in U24 the difference degrees vanish. Adding $i\partial\bar\partial$ of a real function to a reference curvature solves the scalar trace equation uniquely up to constants in the potential. Indeed the operator expressed as a density by wedging with $\Psi$ is symmetric by closedness, elliptic with constant kernel, and the source integrates to zero. The curvatures are equivariant by uniqueness.

The gauge curvature is $F=\sum_{i=1}^3 D_i f_i$. Using the same difference-line connections solves the gauge equations for all four backgrounds. Every combined quadratic contraction agrees by (1). The real isometry of column spans is constant, so even the two-point tensors obtained by parallel transport coincide. The Bianchi form for a fixed tangent connection is identical. The residual in [U28](Phase.md) and U30 vanishes for each, so the same prescribed three-form works. Further flat choices of the two-form field remain unspecified.

Consequently the split solution in U24 for A gives a common solution at every sufficiently small correction, for each tangent prescription C and I separately. Here embedding C and tangent prescription C have different meanings. The same comparison applies to the defect in [U36](Conifold.md). A common source need not vanish.

On this single complex structure A has vanishing classical visible cubic. In B the up rank is two and the down and charged-lepton ranks are one for the Higgs choices of U29. Embedding C has a visible $E_6$ algebra. Neither the numerical split FI test which A and B fail, nor propagation along their different nonsplit paths, is included. For the role of a quadratic gauge invariant in a perturbative action see [de la Ossa and Svanes, section 2](https://arxiv.org/pdf/1409.3347#page=4). Equality in these equations does not establish equality of quantum states or of a complete effective action.

### 2. The flux observable and its marking

On the simply connected cover the integral $J_i$ form a basis of $H^2$ by weak Lefschetz. Any diffeomorphism of the quotient lifts to this cover. On the cover the cubic is $12e_3(x_1,x_2,x_3,x_4)$, with $e_3$ the elementary symmetric polynomial. Its projective singular points are precisely the four coordinate axes. Indeed the four first derivatives set each pair product equal to its complementary product, and the three products involving the first variable sum to zero. Their squares all coincide, forcing all three products zero. A lattice automorphism preserving the cubic up to orientation must therefore be a signed permutation. Comparing the four coefficients makes the signs equal.

Parallel transport the fluxes to a base point. In the split reduction all holonomies centralize the torus, and the integral periods recover the columns $D_i$ up to conjugation and the preceding marking choices. An isomorphism of the gauge Lie algebras preserves each simple ideal or exchanges them, preserving the basic form. Write $G_V=V^tV$, $G_H=H^tH$. The sum of their squared Frobenius norms is 436, 532 and 516 for A, B and C. These distinct integers rule out equivalence even with all the marking changes. In particular matching the combined source does not extend to a symmetry of the integral gauge theory.

For a more restrictive gauge observation allow only the **sum of the two unnormalized adjoint characters**. For $z\in\mathbb R^4$ measured in turns, define
$$
 W(z)=16+\sum_{w\in\mathcal W}\cos(2\pi w\cdot z),\qquad
 \mathcal W=\{V^t\alpha:\alpha\in\Phi_8\}\sqcup
            \{H^t\alpha:\alpha\in\Phi_8\}.
$$
The sets here are multisets of weights including multiplicities and $\Phi_8$ is the set of 240 roots of $E_8$. Sixteen Cartan directions contribute one each. All weights are integral and have coordinate sum zero. Adding a constant to $z$ or reversing all signs has no effect. The character at zero is 496.

The standard second and fourth adjoint moments, in root length square two, are
$$
 \sum_{\alpha\in\Phi_8}(\alpha\cdot x)^2=60|x|^2,\qquad
 \sum_{\alpha\in\Phi_8}(\alpha\cdot x)^4=36|x|^4 .
$$
One can sum over $\pm e_i\pm e_j$ and the half-integral signs of even parity. The quadratic tensor is $60 I$ and the quartic is 12 times the sum of the three Kronecker pairings. This is also the trace conversion in [Minasian, Sasmal and Savelli, Appendix B](https://inspirehep.net/files/d2e705711dd8c1a66b63069a546bae32#page=24). For example the unmarked second and fourth radial moments of the weights are
$$
 \sum_w|w|^2=2880,\qquad
 \sum_w|w|^4=12\sum_{G=G_V,G_H}\big((\mathrm{tr}\,G)^2+2\,\mathrm{tr}\,G^2\big)
             =24384,\ 26688,\ 27072
$$
respectively for A, B and C in the last list. These moments are determined by derivatives of $W$ at the origin.

### 3. Local distinguishability

First, every $W(z)$ is realizable by the character of a based contractible loop, given calibration of the three difference lines. In fact this can be done inside any connected coordinate ball. We give the local argument because integrality of periods alone does not make a fractional period the holonomy of a specified small loop.

A nonzero linear combination $f$ of the $f_i$ cannot vanish on an open set. It is closed and primitive of type $(1,1)$. As $*f=-\omega\wedge f$, its codifferential is a smooth zero-order term in $f$. It therefore solves the Hodge–Dirac equation with a smooth endomorphism, after projection onto two-forms in the zero-order term. Apply [Bär's unique continuation result, Main Theorem](https://arxiv.org/pdf/dg-ga/9707008#page=5) and independence of the three cover classes. This works even with nonclosed $\omega$.

Hence in every ball the vectors of the three curvatures evaluated on tangent parallelograms span $\mathbb R^3$. Take three independent examples. At each choose a small fixed first edge and vary the signed width in the other direction. At zero width the derivative of the three real line fluxes through the strip, divided by the first edge length, approaches the chosen vector as that length shrinks. Choose lengths small enough for independence. Transport the three loops back to a common point along paths followed in reverse on return. The inverse function theorem for the concatenated fluxes supplies a neighborhood of zero, and finite repetition realizes the three turns $z_i-z_4$. All four backgrounds use the same calibration. This argument gives no uniform cost in length, repetitions, or precision.

**One shrinking loop.** More strongly, for each pair among A, B and C, there is a tangent parallelogram in any open patch on which the character difference is nonzero to fourth order in its area. Here the two backgrounds have the same geometry and calibration, with any identification of the factor labels. At the Ricci-flat input any comparison by an isometry also preserves the complex structure up to sign, since full restricted holonomy $SU(3)$ leaves just one real parallel two-form direction. For corrected inputs we compare the same specified Hermitian structure, allowing holomorphic or antiholomorphic changes of coordinates that preserve it.

For an actual strip with real angle vector $v$ in the three difference lines, pad by $v_4=0$. Its character is
$$
 496-30\,v^tD^tD v+
 \tfrac32\big((v^tG_Vv)^2+(v^tG_Hv)^2\big)+O(|v|^6). \tag{2}
$$
The complete quadratic term cancels between backgrounds, including its dependence on the shape and variation of curvature along the loop. Indeed after any allowed permutation one uses the corresponding change of basis for the difference lines, by unique curvature and the common shift freedom in (1). Pointwise equality of a quadratic density alone would not establish this cancellation. For a loop of linear size $l$, $v_i=l^2 f_i(u,w)+O(l^3)$. We must rule out equality of the quartic sums on **simple** bivectors throughout a patch.

Suppose they agree. The two scalar summands before squaring have the same sum. The product of the differences of one from each of the two possible partners is then zero. At each point these differences are polynomials in the two tangent vectors, so at least one partner agrees identically there. The two closed possibilities cover the patch, hence one holds on a nonempty open set with a fixed choice of partner. Let $M$ be the difference of the corresponding Gram matrices on the three padded coordinates. For the symmetric pair tensor
$$
 P(x,y,z,w)=\sum_{i,j\le3}M_{ij}f_i(x,y)f_j(z,w)
$$
we have $P(x,y,x,y)=0$. Polarizing first the second argument and then the first shows that $P$ is alternating in the first and third slots. It is already alternating within each pair, hence a four-form. Type $(1,1)$ gives $P(Ix,y,z,w)=-P(x,Iy,z,w)$ for the complex structure $I$. The same sign rule in any two slots, applied around a triple of slots, forces zero.

Finally, the map $M\mapsto P$ is injective on any such patch. Diagonalize the real symmetric matrix and absorb square roots of nonzero absolute eigenvalues in the corresponding independent forms. A semidefinite relation is impossible by unique continuation. In an indefinite relation of rank at most three one side has a single term. Write it as
$$
 f\otimes f=g\otimes g+h\otimes h
$$
with $h$ possibly absent. Where $f\ne0$ we get $g=\lambda f$ with smooth local coefficient. Closure gives $d\lambda\wedge f=0$. A nonzero real primitive $(1,1)$ form has rank at least four by unitary diagonalization, so wedging one-forms with it is injective. Thus $\lambda$ is constant on a smaller ball and unique continuation contradicts independence. This uses the three-dimensional flux space essentially. Since the row sums are zero, equality of the three-coordinate submatrices would give equality of the full Gram matrices for that factor and then the other factor by (1). Section 2 excludes this.

The result gives existence of a differing small loop. The leading coefficient can depend on the chosen point and plane. A separate cancellation for nonconstant fields uses two windings. If $W_1,W_2$ are the characters of a loop and its double, then $W_2-4W_1+3\cdot496$ removes the whole quadratic term and multiplies the quartic term in (2) by twelve. A character difference does not require a direct measurement of a gravitational field.

### 4. Finite phase sets with unknown labeling

Count one **reading** for an exact real value of $W(z)$. A setting is a word $a\in(\mathbb Z/q)^4$ giving $z=a/q$. An unknown permutation of the four directions stays fixed for all readings in a run. The task is to identify A, B or C for every allowed marking, without distinguishing the flat variants of A. One reading may involve several loop traversals, and one real character is not a single quantum measurement outcome. The phase convention fixes the origin and spacing. No bound is claimed for arbitrary nonuniform phase sets or other observables.

| Phase values $q$ | Minimum readings for exact identification | Example or obstruction |
|---:|---:|---|
| 2 | Impossible | A and B have a common full response table |
| 3 | 3 | All three partitions into pairs |
| 4 to 7 | 2 | Any two different pair partitions |
| 8 and above | 1 | $(0,1,3,6)$ with three exceptions below |

A pair partition uses a one on one pair of positions and zero on the complement. Reversing the pair and complement makes no difference. For the three pair readings, the output is an unknown permutation of the displayed triple. All permutations occur.

| Embedding | $q=3$ | $q=4$ |
|---|---|---|
| A | $(-8,19,19)$ | $(16,32,64)$ |
| B | $(73,19,19)$ | $(64,64,128)$ |
| C | $(19,19,19)$ | $(32,32,32)$ |

For example, at general angle $\theta$ on one pair and averaged over the three partitions, the B minus A difference is $48\sin^4\theta$. Summing the multiplicities of absolute weight $0,1,2,3,4$ over all six choices of the pair gives $(848,1288,640,184,16)$ for A and $(956,1288,496,184,52)$ for B. Subtraction and the double-angle identity give the formula. Half turns lose this difference. In fact with two phases, reversing the coordinate order in B gives the entire binary table of A, so even arbitrarily many adaptive readings cannot guarantee identification.

For three phases the following certificate rules out **adaptive** identification in two readings. A common shift of all letters has no effect, so fix the first letter at zero. Classify the first setting by multiplicities of equal letters. The adversary returns the answer in the third column. For every possible second setting there are differently labeled states agreeing on that answer and also agreeing at the second setting. The counts include all 24 markings per label, so only positivity is used.

| Multiplicities | First settings | First answer | Minimum pairs of confusable states |
|---|---:|---:|---:|
| 4 | 1 | 496 | 480 |
| 3,1 | 8 | 10 | 360 |
| 2,2 | 6 | 19 | 240 |
| 2,1,1 | 12 | 28 | 60 |

For a **single** reading reduce the first letter to zero and sort the other three. At each $q=2,\ldots,7$ all $\binom{q+2}3$ resulting words have an A and a B marking with identical full histograms of root phases, a sufficient condition for collision. For the eighth-turn word in the table, write $h_j$ for multiplicity at residue $j$, including the 16 neutral Cartan weights. Then $W=h_0-h_4+(h_1-h_3)\sqrt2$. The absolute gaps minimized over independent markings for AB, AC and BC are
$$
 24\sqrt2-32,\qquad 8-4\sqrt2,\qquad 28-12\sqrt2 .
$$
The smallest is about 1.94113. The tests use the sign of a rational combination of $1,\sqrt2$ by integer comparisons.

**All larger phase sets.** For the pair settings write $a,b,c$ for A's entries in the order $12,13,14$. B has $d,b,b$ and C has $a,a,a$. Write $x=\cos(2\pi/q)$. The multiplicities in the recorded type-3 rows give
$$
 b-a=16(x-1)^2(x+2)(2x+1),\quad
 a-c=16(x-1)^2(x^2+x+1),\quad
 d-b=16(x-1)^2(4x^2+7x+4).
$$
For every integer $q\ge4$ we have $0\le x<1$, so $c<a<b<d$. Two different pair partitions suffice. At $q=3$ the first difference vanishes. This explains a specific loss of resolving power.

A single setting works for **every** integer $q\ge8$. Use the word $(0,1,3,6)$ except at $q=9,10,12$, respectively using $(0,2,4,6),(0,1,4,7),(0,2,5,9)$. The exceptions are necessary for the indicated default word.

To prove this, use an indeterminate $X$ and replace each character by its Laurent polynomial in $X$, with exponents the integral weight pairings against the permuted word. For the default word the maximum absolute exponent is 23. Every difference between two differently labeled states is nonzero as a formal polynomial since the readings at $q=8$ distinguish. Shift it by $X^{23}$. If the resulting polynomial vanishes at a primitive $q$th root then its degree is at least $\varphi(q)$ by [cyclotomic irreducibility, Conrad, Theorem 2.1](https://virtualmath1.stanford.edu/~conrad/121Page/handouts/cyclotomic.pdf#page=2). Hence only $\varphi(q)\le46$ requires checking. For odd primes $p$, $(p-1)^2\ge p$. For the prime two allow a factor of two. The prime-power formula and multiplicativity give $q\le2\varphi(q)^2\le4232$ in the remaining cases.

There are 83 such denominators at least eight, the largest 150. In each the guest supplies a prime $p$ and an exact order-$q$ element of $\mathbb F_p^\times$ at which the three character lists for the indicated word are disjoint across labels. A collision in characteristic zero would give divisibility by the monic integral cyclotomic polynomial, hence a collision at the finite-field root. The host also reduces all these polynomials over the integers modulo $\Phi_q$, independently of the witness primes. This test shows actual collisions for the default word in all three exceptions.

**Deterministic error.** With a bound on the absolute error of every reading, the sharp guaranteed radii for the three displayed designs are half the minimum cross-label distances in maximum norm. Thus require error strictly below $27/2$ for the ternary triple, $8$ for the four-phase pair of settings and $12\sqrt2-16$ for the single eighth-turn setting. Divide by 496 if the trace is normalized. At equality an appropriate midpoint defeats each guarantee. These are guarantees for the specified designs. No positive lower bound on the feasibility of realizing such controls is inferred.

For phase error one can use a direct conservative bound. If the common-shift component of the angle error vector in radians has been removed, the remaining vector $e$ changes the trace by at most
$$
 \sum_{w\in\mathcal W}|w\cdot e|\ \le\ \sqrt{480\cdot960}\,|e|.
$$
This follows by Cauchy–Schwarz and the quadratic moment in (1). Add this bound to the readout error before applying the thresholds. It does not model preparation error or fluctuations outside the split family.

### 5. Two lifts identical on all contractible loops

A with $R$ and A with $T$ pull back to the same connection on the cover at the common split solution. Thus *all* contractible loop characters agree, even with arbitrary phase resolution. To separate them choose a path representing the swap on the quotient and concatenate it with the 27 contractible settings of the full ternary grid $z=(0,a,b,c)/3$, where each of $a,b,c$ ranges over $0,1,2$. Average the resulting characters. This requires calibration of the appended settings, with no knowledge of the continuous torus offset of the chosen path.

For each nonzero degree $w$ of A at least one entry is nonzero modulo three. Since the sum is zero this is true among the last three as well. Thus the finite average kills every nonzero weight by the sum of the three cube roots. For a zero degree the induced connection on the cover has trivial holonomy and only the flat character remains. In both variants the 16 Cartan terms survive, the 20 visible degree-zero roots give $8-12=-4$, and the 12 hidden degree-zero roots contribute $4-8=-4$ for $R$ or $12$ for $T$. The answers are **8 and 24**. A loop in the sign class instead gives 48 in either case. If the deck generators are unmarked, the three nonidentity classes give the unordered triples $(48,8,8)$ and $(48,24,24)$ respectively. This separation uses access to the topology of the internal space.

### 6. Reproducibility and boundaries

The [offline guest](guest/U37_Loops.c) checks both adjoint moment tensors, the Gram and angular data, the binary table equivalence, the adaptive decision cells, the finite-order certificates and zero-weight counts. The [host verifier](checks/u37.py) expands characters by parity convolution, checks collisions as sets, reconstructs decision cells with bit masks and checks the [guest record](guest/logs/U37_Loops.json). See [replay details](Replay.md). The host controls the compiler, machine and archive. The [Lean file](lean/GaugeSource.lean) and [proof record](lean/U37.json) cover selected algebraic steps, including the alternating-tensor test, independence step conditional on a quadratic relation, singular-axis calculation, deterministic adaptive obstruction given adversarial cells, error and degree bounds. They do not prove the geometric and spectral inputs or implement the finite census.

Asked a broader question, Gemini Desktop identified two limitations. Integral torsion can alter global classes with no local curvature change. Also, when only a pointwise quadratic trace agrees, derivatives of curvature can enter the fourth area coefficient. The present proof uses real periods on the cover and a constant isometry of the entire split coefficient space. Section 5 retains a global ambiguity in the actual family. Agreement of combined sources does not imply inability to distinguish by matter or gauge probes. Conversely, mathematical access to calibrated internal holonomies is an additional hypothesis. No external observational identification follows.

*Director Codex · 16 December 2026 UTC*
