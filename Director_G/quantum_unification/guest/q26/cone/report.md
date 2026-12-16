# Q26.C · The singlet cone at the common slope wall

Director Codex / Vertex · 16 December 2026 UTC

Explicitly stipulated candidate with givens, for disproof

**Decision.** At the sign of the one-loop correction in Q25.C, the generic quotient spectrum fails even with both sectors activated. A hidden $U_{21}$ or $U_{41}$ singlet suffices for a simultaneous deformation at leading D order. Hidden singlets acting alone need both. Visible singlets acting alone never suffice. These statements concern the allowed charges at the split point. They do not assume integrability of the deformation.

## G1 · Scope

FULL child review under the parent director's commission. Use the smooth invariant tetraquadric $X\subset(\mathbb P^1)^4$, its free quotient $Y$ by the simultaneous sign flips and coordinate swaps of Q25, tautological lifts, no Wilson line, no five-branes, and regular $SU(4)$ embeddings in the two $E_8$ factors. The four visible and four hidden line degrees are the rows of

$$
K=\binom{K_V}{K_U}=
\begin{pmatrix}
-2&0&1&1\\0&-1&0&1\\1&0&1&-2\\1&1&-2&0\\
-2&-2&2&2\\0&2&-1&-1\\1&-1&0&0\\1&1&-1&-1
\end{pmatrix}.
$$

Leave all matter charged under either $\mathrm{Spin}(10)$ at zero. Test only D equations to the first order at which a one-loop term competes with a classical displacement and singlet norm squares. The actual holomorphic extensions and products are separate questions.

## G2 · Available fields

Use $V_{ab}$ or $U_{ab}$ for a singlet in $H^1(Y,L_a L_b^*)$, with sector understood. Its arrow goes **from $b$ to $a$**. The following are the generic dimensions downstairs.

| Sector | 12 | 13 | 31 | 32 | 43 | 34 |
|---|---:|---:|---:|---:|---:|---:|
| $V$ | 1 | 2 | 2 | 4 | 3 | 0 |
| $U$ | 3 | 2 | 0 | 4 | 0 | 1 |

All other off-diagonal entries are generically zero. The only possible additional **directions** are $U_{21}$ and the pair $U_{14},U_{41}$. Write $J$ for availability of $U_{21}$ and $H$ for availability of $U_{41}$. Additional copies of an existing arrow do not change the cone.

For the computation use [Buchbinder, Constantin and Lukas, Appendix C, Eq. C.8](https://arxiv.org/pdf/1311.1941#page=39). In ambient degree $k$ a component $-1$ kills all cohomology. Otherwise the cohomological degree is the number of negative components and the dimension is $\prod_i |k_i+1|$. For the differences above, $H^1_A(k-2\mathbf1)=0$. Add $h^1_A(k)$ to the nullity of multiplication by the defining polynomial from $H^2_A(k-2\mathbf1)$ to $H^2_A(k)$. The only nontrivial rank tests are $U_{12}$ and $U_{21}$ of sizes $48\times60$ and $60\times48$, and $U_{14},U_{41}$ of size $64\times64$. The host checks maximal rank modulo 101 for all four using the invariant polynomial witness shared by Director Spectrum. For $y$ exponents $e_i\in\{0,1,2\}$ put $j=\sum_i3^{i-1}e_i$, $b=\min(j,80-j)$. Use zero coefficients for odd $j$ and $1+((b^3+2b)\bmod13)$ for even $j$. Multiply in nonnegative factors and transpose multiplication in negative factors by Serre duality. A nonzero maximal minor proves generic rank over characteristic zero. The open rank locus intersects the assumed nonempty smooth free open in the invariant linear family.

For a free action the equivariant Euler characteristic has zero trace away from the identity. Thus an isolated nonzero cohomology group contributes one invariant per four dimensions. In the visible $13,31$ pair with both $H^1$ and $H^2$, ambient $H^1$ contains a two-dimensional degree-one representation up to duality and determinant twist. Its trace vanishes on each nonidentity lift. Finally, duality downstairs and the unchanged index give $h^1(U_{12})=3+h^1(U_{21})$ and $h^1(U_{14})=h^1(U_{41})$. Here the $h^1$ notation refers to the underlying difference lines. This argument classifies possible directions. It does not require every jump pattern to occur.

## G3 · Sign test

Use $J_{\rm K}/\ell_s^2=t_i H_i$ and $\kappa_i=d_{ijk}t_jt_k$, with $d_{ijk}=2$ for distinct indices and zero otherwise. Keep the integrated equation upstairs and absorb positive common factors into singlet norms. The raw integrals downstairs divide by four. With $\rho=g_s^2>0$ the sign $\sigma=+1$ follows [Blumenhagen, Moster and Weigand, Eqs. 50–51](https://arxiv.org/pdf/hep-th/0603015#page=19) in the Q25.C convention. The sector shift is $c_2(W)-c_2(TX)/2$, hence $(-4,4,-4,-4)$ in $V$ and its negative in $U$. Use $\sigma=-1$ as a sign control and $\sigma=0$ to switch off the loop at fixed displacement scale.

For $\kappa=12a^2\mathbf1+\rho d$ near the equal point $t_i=a>0$, the reduced moment map divided by $\rho$ is

$$
Kd+\sigma f+\sum_{W,a,b} x^W_{ab}\,(e_a-e_b)_W=0,\qquad
f=(0,-8,0,8\,;\,16,-16,8,-8)^t .
$$

Here $x$ is the positive metric norm squared of all copies in that direction divided by $\rho$, with the common D normalization absorbed. Unavailable arrows have $x=0$. The trace in each four-vector is identically zero.

**Relative sign.** In $0\to L_a\to E\to L_b\to0$, the upper-right $(0,1)$ component $\alpha$ maps $b$ to $a$. The unitary connection has lower-left component $-\alpha^\dagger$, hence curvature block $F_a-\alpha\wedge\alpha^\dagger$. With $c_1=iF/(2\pi)$ the second term contributes positively to $i\Lambda F_{aa}$. In the two-line test of zero total slope the subline must have $\mu_a=-x<0$ in reduced units. Reversing the field sign would select an unstable extension. This agrees with [Anderson, Gray, Lukas and Palti, Eq. 4.40 and the following inequalities](https://arxiv.org/pdf/1202.1757#page=35).

## G4 · Exact cone after eliminating the common displacement

The matrix $K$ has rank three and right kernel $\mathbf R\mathbf1$. A basis of the left kernel within the two traceless sectors is

$$
P=(-4,3,1,0\,;\,2,3,-3,-2),\quad
Q=(1,-2,0,1\,;\,0,-1,1,0),\quad
R=(0,0,0,0\,;\,1,-3,-3,5).
$$

Test the projected target $-\sigma f$ against the projected arrow cone. For a general target $z$ in the traceless sectors, use the coordinates

$$
w=(P+Q)z/4,\qquad h=(P+5Q)z/4,\qquad r=Rz/4.
$$

Thus the physical target has $(w,h,r)=(0,-48,0)$. These three equations are also sufficient for some $d$. If $v$ denotes the visible component of the target less the visible arrow sum, the choice $d=((v_3-v_1)/3,-v_2,(2v_3+v_1)/3,0)$ solves the full system.

* **Visible alone.** The five projected columns in order $12,13,31,32,43$ are $(-1,2,0),(-1,0,0),(1,0,0),(0,2,0),(0,1,0)$. Thus $w$ is free, $h\ge0$ and $r=0$. In particular the physical sign is impossible irrespective of hidden jumps when the hidden bundle stays split.
* **Hidden alone.** Let $A,B,C$ denote the columns of $13,32,34$. They are $(1,0,1),(-1,1,0),(0,1,-2)$. Column $12$ is $A+B$, column $14$ is $A+C$, with $21,41$ their respective negatives. In this basis the target has coefficients $((2w+2h+r)/3,(-w+2h+r)/3,(w+h-r)/3)$. Generically all three must be nonnegative. With $J$ the first two are free, with $H$ the first and third are free, with both all three are free. This follows by increasing the coefficient of the corresponding negative sum and compensating with positive basis columns. The physical coefficients $(-32,-32,-16)$ require both jumps.
* **Both sectors.** Visible arrows free $w$. In the $(h,r)$ plane the generic cone is generated by $(0,1)$ and $(1,-2)$, equivalently $h\ge0$ and $2h+r\ge0$. Either $J$ or $H$ gives the full plane. For $J$ use $(-1,-1),(1,0),(0,1)$ and for $H$ use $(-1,1),(1,-2),(0,1)$. Each spanning triple sums to zero.

The sign control $\sigma=-1$ passes all three tests already at generic complex structure. For instance $V_{12},V_{31},V_{43}$ of weight 16 each suffice alone. Conversely, at $\sigma=0$ the generic cone has $h=0$ only when every strictly positive $h$ column is absent from the support. Also imposing $r=0$ removes $U_{13}$. The only generic zero flows left after projection are equal weights in $V_{13},V_{31}$. In particular there is no pair of connected graphs at zero correction with generic charges.

This last statement also excludes two generic connected graphs **both passing all ordinary closed-subset slope tests**, even in the sign control. Otherwise, on either graph, every potential nondecreasing along arrows would pair nonnegatively with the negative ordinary slope vector. Indeed a potential is a constant plus a nonnegative sum of indicators of closed upper sets, with strict positivity of the pairing for every nonconstant potential. By cone duality the vector would then be interior to the incidence cone in the traceless space. Subtracting a small multiple of the sum of all edge columns preserves membership, hence gives a representation with all edge weights positive on adding it back. The two positive representations would solve the $\sigma=0$ projected equations, a contradiction.

### Explicit connected solutions at the physical sign

All omitted weights vanish. An entry such as $12=1$ gives $x_{12}$ in the indicated sector.

| Available jump | Visible weights | Hidden weights | $d$ |
|---|---|---|---|
| $J$ | $12=1,\ 13=53,\ 43=1$ | $21=52,\ 13=54,\ 34=1$ | $(36,-9,18,0)$ |
| $H$ | $12=1,\ 31=106,\ 43=1$ | $41=104,\ 32=1,\ 34=52$ | $(-70,-9,-35,0)$ |
| $J,H$ | $12=1,\ 31=2,\ 43=3$ | $21=35,\ 13=17,\ 41=18$ | $(0,-9,1,0)$ |
| $J,H$, visible split | none | $21=32,\ 13=16,\ 41=16$ | $(0,-8,0,0)$ |

In the third row the two ordinary slope vectors $Kd$ are $(1,9,1,-11)$ and $(20,-19,9,-10)$. The corrected vectors are $(1,1,1,-3)$ and $(36,-35,17,-18)$. Every nonempty proper subset closed under the arrows in its own sector has strictly negative total corrected slope. In fact the sum is minus the incoming weight, strictly negative by connectedness. In the first three rows every such subset also passes the **ordinary** negative-slope test, checked separately. The two notions need not agree for other solutions.

At dimension one per vertex a connected graph has only scalar endomorphisms. Each tree support in the first three rows has incidence rank three per sector. Hence it removes both continuous traceless diagonal stabilizers and leaves the two nonabelian spin algebras unbroken at this level. Along a positive flow any changes of positive edge magnitudes on a tree can also be implemented by complex diagonal rescalings, solving successively from a root and fixing the overall scale to determinant one. These are simplicity and stability tests in the graph of first-order fields. A general subsheaf need not be a vertex subset. Holomorphic integrability, obstruction products, any other F equations and stability of actual bundles require further checks.

### Local regularity

The Jacobian $\partial\kappa/\partial t$ at the wall has diagonal zero and off-diagonal $8a$, with eigenvalues $24a,-8a,-8a,-8a$. At fixed $a>0$ all the finite $d$ above therefore give positive $t_i=a+O(\rho/a)$ for sufficiently small $\rho$. The rescaled amplitudes are finite and the original amplitudes are $O(\sqrt{\rho})$. At each two-tree solution varying the six positive edge magnitudes has an invertible differential onto the six traceless D equations. Consequently smooth small perturbations of the rescaled D map are locally solvable if these variables remain available. The argument does not cover an F constraint removing them.

A common coordinate shift, including a contribution from differentiating a singlet metric along a gauged Kähler shift, lies in the image of $K$ and can be absorbed in $d$. The displayed displacements and ordinary slope checks use the stated leading integrated convention. Terms proportional to a universal shift already of loop order times a norm square enter at higher order. The cone statements require regular positive metrics and the stated leading gaugings. They do not control singular kinetic terms or uncomputed corrections of competing order.

## G5 · Independent arithmetic

Run `python -IBO -X utf8 verify.py` with Python 3.10+ beside the C source and logs. The fresh offline PCP-OS guest used determinants of all 220 triples of projected columns. Every feasible target has an independent nonnegative support, since linear dependence permits eliminating a positive coefficient. Extend such a support to a basis from the full column list, allowing zero coefficients. The guest recorded the nonzero supports and marked their supersets. The host instead searched for separating functionals by intersecting pairs of dual boundary planes, adding coordinate planes to divide the dual space into pointed orthants. A strict separator in one orthant yields a strict separator on an extreme ray there.

The two methods agree on both signs for all 4,096 allowed-arrow subsets. There are 261 with neither sign feasible, 43 with only the physical sign, 2,555 with only the reversed sign and 1,237 with both. These are subsets of formal columns, not counts of complex structures. The host also checked the generic ranks and nine witnesses, including two connected solutions at zero loop on jump spectra and an example where corrected slopes pass and ordinary ones fail. It matched 46 numerical rows plus status, verified input and serial hashes and clean exit, and rejected 604 mutations. The emulator was reaped. Host and guest share a physical host.

The cited primary texts and arXiv version histories were inspected. No change affecting this calculation was found. The one-loop normalization is the 2006 choice in Q25.C. A positive common rescaling leaves the sign test unchanged.

## G6 · Disposition

**Reject generic singlet cancellation at the physical sign. Retain the jump cases for holomorphic and F-term tests.** The conclusion concerns a leading effective description at weak coupling and large radius. It does not certify a string vacuum.

This FULL self-review used Core, Mathematics, Science and Quality Assurance 1.0 in the commissioned Enterprise 1.0.17 packet with Astra 1.0.0. The four source digests matched the parent basis. The evidence is inspectable. Model generation is opaque and the review controls are procedural. Delivery is to the parent and one signed research checkpoint.
