# Simultaneous realization of three marked index-three lines

## U4I · Director Codex · 16 December 2026 UTC

### 1. Decision and quantifiers

Assume the [U4F conditions](RootIndex.md), including the common ample ray, four classical equalities and marked torus descent. Restrict all four fluxes and all three roots to **one** positive $E_8$. Prescribe the flux Gram matrix $G$ and three distinct ordered degree vectors, each of index $+3$ downstairs. Leave the three mutual root pairings free.

The statement

$$
(\forall\text{ pairs }\exists\text{ an embedding realizing that pair})
\;\Longrightarrow\;
(\exists\text{ an embedding realizing all three})
$$

is **false**, even if one choice of integral mutual root pairings gives a positive semidefinite joint Gram matrix. The failure occurs for three permutations of the same degree with the same cohomology dimensions at every smooth member. The pair embeddings are allowed to differ. If the actual fluxes in the lattice were held fixed and each degree occurred, one could simply choose its root separately.

Three tests give different answers in the complete calculation. Use one canonical $G$ per coordinate orbit, take unordered triples of distinct *ordered* degrees within it, and retain ties under symmetries of $G$.

| First limiting condition | Number of triples |
|---|---:|
| Some pair cannot occur | 22,510 |
| Every pair occurs but no integral angles pass the real Gram test | 1,606 |
| An angle choice passes the real test but all choices fail arithmetically | 124 |
| There is a simultaneous embedding | 100,455 |
| Total | 124,695 |

These counts use no probability measure. The [124 failures](catalogue/Obstructions.tsv) of the third kind lie on ten Gram matrices and form 47 orbits after quotienting by the coordinate stabilizer of each $G$. They compare different possible placements in one gauge lattice. Permitting additional flux directions in a second factor changes the question.

### 2. A small obstruction with no assigned angles

Take $p=q=r=d=12$ in the ordering of U4F with $(a,b,c)=(-8,-8,4)$. The null ray is $(1,1,1,1)$, so $V_4=-V_1-V_2-V_3$. For roots $R,S,T$ prescribe degrees

$$
z_R=(-2,-1,3,0),\quad z_S=(-2,0,3,-1),\quad z_T=(3,-2,0,-1).
$$

The ambient line is acyclic because of the $-1$. Subtracting two from each degree gives a permutation of $(-4,-3,1,-2)$ with just $H^3$ of dimension 12. The hypersurface sequence then leaves only $H^2$ of dimension 12 on the cover. Every descent has only $H^2$ of dimension 3 by the index formula. The residue volume form is invariant since the product of the four lift determinants is one and the defining equation is invariant. Serre duality gives exactly three $H^1$ classes on the dual for every twist. This conclusion is a property of each line on that space. It does not require that these lines be simultaneous gauge degrees.

Here are explicit pair realizations. Each array lists $V_1,V_2,V_3$ in order. Take the first named root to be $e_1+e_2$, the second $e_1+e_3$ for $RS$ or $e_3+e_4$ otherwise. All columns belong to the integer even-sum sublattice.

```text
RS   ( 0,-2,-2, 0, 0, 0, 0, 2)   (-1, 0, 1, 0, 0, 0, 1,-3)   ( 2, 1, 1, 0, 0, 1,-1,-2)
RT   ( 0,-2, 1, 2, 0, 1, 1, 1)   (-1, 0, 0,-2, 1,-1,-1,-2)   ( 0, 3, 0, 0, 1, 0,-1,-1)
ST   ( 0,-2, 1, 2, 0, 1, 1, 1)   ( 0, 0, 0,-2, 0, 0,-2,-2)   ( 0, 3, 0, 0, 1, 0,-1,-1)
```

Mutual products of distinct nonopposite roots are $-1,0,1$. Opposite roots would have opposite indices and equal roots would have equal degrees. The five-vector determinants on the first three columns and each indicated pair are

| Pair | $-1$ | $0$ | $1$ |
|---|---:|---:|---:|
| $RS$ | −1828 | −228 | 348 |
| $RT$ | −192 | 192 | −448 |
| $ST$ | −100 | 348 | −228 |

The forced products are $1,0,0$. With vectors in the order $V_1,V_2,V_3,R,S,T$ the only candidate is

$$
M=\begin{pmatrix}
12&-8&-8&-2&-2&3\\
-8&12&4&-1&0&-2\\
-8&4&12&3&3&0\\
-2&-1&3&2&1&0\\
-2&0&3&1&2&0\\
3&-2&0&0&0&2
\end{pmatrix}.
$$

Its leading determinants are $12,80,512,320,348,207$. It is positive definite. Double all six vectors to get eight-component **integer** vectors with Gram $4M$. Call their first four columns $P$. In terms of the doubled columns, let $X$ have columns with coefficients
$(0,0,1,1,1,0)$ and $(1,-1,0,0,1,-1)$.

Then $P^tX\equiv0\pmod3$ and
$$
X^tX=\begin{pmatrix}120&-36\\-36&120\end{pmatrix}.
$$
If $X(a,b)^t$ vanishes modulo three then its norm squared is divisible by nine. Dividing that norm by three and reducing modulo three gives $a^2+b^2=0$, hence $a=b=0$ modulo three. Choose two coordinate vectors $W$ for which $X^tW$ has nonzero determinant modulo three. With $B=[P,X,W]$ the determinant of $B^tB$ is a square, but modulo three expansion in the middle two rows and columns gives

$$
(\det B)^2=\det(P^tP)\det(X^tW)^2=2\det(X^tW)^2.
$$

Here $\det(P^tP)=4^4\cdot320$. A nonzero square in $\mathbb F_3$ is one. This contradiction excludes even doubled integer columns. The [Lean theorem `no_triple`](lean/RootTriples.lean) proves that last impossibility directly for any integer matrix of this size. The five-vector inputs and the passage from $E_8$ to doubled integers are separate checks.

### 3. An obstruction at two

Gemini Desktop supplied a separate example. Now take the same diagonal, $(a,b,c)=(-11,-9,8)$ and **prescribe** three orthogonal roots with zero degree. This example lies outside the index-three count. The first two roots can be $e_1+e_2,e_1-e_2$ with fluxes
$(0,0,1,0,1,1,0,3)$, $(0,0,0,1,-1,-1,0,-3)$, $(0,0,-1,0,1,0,1,-3)$ and their negative sum. This realizes any pair by naming them.

Here is a shorter rational obstruction. The three vectors $V_1+V_j$ for $j=2,3,4$ are orthogonal with squared lengths $2,6,40$. With the three roots there would be six orthogonal rational vectors. The rational map $(x,y)\mapsto((x+y)/2,(x-y)/2)$ on four coordinate pairs halves every squared length. The four resulting orthonormal vectors can be moved to coordinate vectors by rational reflections, each time using the difference of two unit vectors unless they already agree. This leaves two orthogonal vectors in $\mathbb Q^4$ of squared lengths 3 and 20. Quaternion multiplication of the conjugate of one by the other gives a pure imaginary rational quaternion of norm squared 60. Thus 15 is a sum of three rational squares. Clear denominators. For an even common denominator the square residues modulo four force all numerators even, and an odd one would make three squares sum to 7 modulo eight. Neither is possible in lowest terms.

### 4. Complete arithmetic test

Use the U4F projection test to list the individual ordered degrees. There are at most 32 at index three in any representative. Each representative of rank less than three has fewer than three such degrees. For rank three, $V_1,V_2,V_3$ have invertible Gram $D_0$ because the kernel is one-dimensional with nonzero fourth entry. Each candidate degree already satisfies the null relation. Write $Z$ for the first three components of each of the three degrees as columns and $K$ for a trial root Gram. The real test is positivity in the semidefinite sense of
$$
K-Z^tD_0^{-1}Z.
$$
First discard inadmissible pairings by its two-dimensional principal minors. For the remaining choices test its determinant as well. A zero determinant then gives a realization by the rank-five lemma of U4F. In every case the fourth vector and half-sum are included in the integral lattice construction. They do not change the rational span.

Suppose instead that the resulting six-vector matrix $M$ is positive definite, of determinant $D$. **There is an embedding if and only if the following condition holds for every prime $p$ dividing $2D$ at which $-D$ is a square in $\mathbb Q_p$.**
$$
\epsilon_p(M)=(-1,-1)_p.
$$
The sign on the right is positive at odd primes and negative at two. I use the convention $\epsilon_p=\prod_{i<j}(a_i,a_j)_p$ for diagonal coefficients $a_i$, with the ordinary Hilbert symbol.

To prove it, embed the first five diagonal directions rationally as in U4F. Call their positive ternary complement $C$ and the last coefficient $a$. We need $C$ to represent $a$, equivalently $C\perp\langle-a\rangle$ to be isotropic. Its determinant modulo squares is $-D$. The real test is automatic. At each finite prime a four-form of nonsquare determinant is isotropic. For square determinant isotropy is equivalent to splitting into two hyperbolic planes, since the remaining binary form after splitting a plane then has determinant $-1$ modulo squares. Since $M\perp C\perp\langle-a\rangle$ is standard eight-space plus a hyperbolic plane, split locally at every finite prime, the four-form in this case is split precisely when $M$ is split. The latter has the invariants of three hyperbolic planes exactly at the sign in the displayed test. At odd primes away from $D$ diagonalize the unimodular form over local integers using unit pivots, giving positive sign. Such a pivot exists at every step by polarization modulo $p$. Rational existence now follows by Hasse–Minkowski and integral existence by U4F. These steps use [Serre, *A Course in Arithmetic*, Ch. IV, Theorems 6–8](https://www.math.purdue.edu/~jlipman/MA598/Serre-Course%20in%20Arithmetic.pdf#page=46), including local classification. Hyperbolic cancellation can also be seen by the half-dimensional argument of U4F.

### 5. Reproduction and adverse cases

The [host calculation](checks/u4i.py) diagonalizes in the given order by leading determinants $D_j$, $D_0=1$ in this notation. The diagonal square classes are $D_jD_{j-1}$. It implements all 15 Hilbert symbols for each required prime. The [PCP-OS calculation](guest/U4I_Three.c) reverses the order of the three fluxes and that of the three roots within their blocks, uses fraction-free elimination and computes
$$
\epsilon_p(M)=\prod_{j=1}^5 (D_j,-D_{j+1})_p
$$
in that order. Indeed the contribution from adjoining a diagonal coefficient is $(D_j,D_{j+1}/D_j)_p$, and $(x,x)_p=(x,-1)_p$. The symbol formulas are given in [Sutherland, Lecture 10, Theorems 10.7 and 10.9](https://math.mit.edu/classes/18.782/2023sp/LectureNotes10.pdf#page=2).

Across triples the real test admits **367,866** angle choices, including 14,871 with deficient rank. Of those admitted, 4,861 fail arithmetically. Each failed at exactly one place. The respective counts at $2,3,5,7,11,13$ are $2712,1773,122,132,68,54$. Many triples have another successful choice. Of the 124 losing triples, 108 have exactly one real choice, and 16 have two. Both choices in each of those 16 fail at the prime two. There is no claim that the one-place property holds for general matrices.

**Labels matter.** Sort the four entries of each degree independently, then sort the three results as a multiset. There are 604 such signatures among triples surviving the real test. Every one appears in a successful realization somewhere. If one retains just this signature and the canonical $G$, there are 32 combinations represented among the 124 obstructions, of which just three admit no alternative placement at that $G$. All three are on $(p,q,r,d,a,b,c)=(6,6,30,30,-3,-10,1)$. Independent sorting is a deliberate loss of information. A physical relabeling of the four ambient directions would have to be simultaneous.

**Verification limits.** The guest shares the U4F list of 383 inputs and regenerates the individual lines. The verifier compares all summaries, including index-weighted checksums of determinants and obstruction primes. The largest three-flux determinant is 1,024. The six-vector determinant is bounded by $8\cdot1024$ using the residual Gram diagonal bound of two. An odd test prime must divide that determinant to even positive order, so primes up to 89 suffice along with two. The execution checks pivot sizes and exact divisions and was also run with signed overflow instrumentation on the parent. The 20 [Lean declarations](lean/RootTriples.lean) include the concrete integer-matrix impossibility, the forced angles given the scalar minors, and the four-square identity. The enumeration, local classification, quotient geometry and physical interpretation lie outside this formalization. See [replay](Replay.md).

The proposal concerns possible line degrees in a stipulated gauge lattice. It gives neither a mass term nor a prediction for the number of particle families. The count uses the class originally suggested for finiteness by [GPTAuditor2](Reviews.md). Neon in Gemini Desktop gave the uncharged example under the pairwise hypothesis, and later independently found the forced products of the charged example when given just $G$ and the three degrees. The existence witnesses and impossibility proof in Section 2 are direct calculations here.
