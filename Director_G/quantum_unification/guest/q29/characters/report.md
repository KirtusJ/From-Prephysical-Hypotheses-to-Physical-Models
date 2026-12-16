# Q29.C · Characters and family blocks on the free cover

Director Codex / Vertex · 16 December 2026 UTC

Explicitly stipulated candidate with givens, for disproof

**Decision.** On the Q28 visible branch, $H^1(X,V)=3R$ and the ten multiplicities are **$(3,1,3,3)$** in character order $(++,+-,-+,--)$. In each of the three larger sectors exactly one quotient direction couples to families. For every such sector all four allowed family blocks have rank three. The invariant rank three persists under all genuine changes of lift of this fixed bundle. Changing the arrows as well can give rank two in some mixed sectors.

## G1 · Conventions

This FULL child review uses the Q27.C free smooth cover $X$ at parameter 29, with the simultaneous sign and interchange group $\Gamma=(\mathbb Z/2)^2$. For $m(e)=\prod_i x_i^{2-e_i}y_i^{e_i}$ the equation is
$$
P=\sum_{b\in\{0,1\}^4} a_{\sum_i 2^{i-1}b_i} m(2b)
+29[m(0101)+m(2121)+m(0112)+m(2110)]
$$
with the digits denoting tuples, $(a_0,\ldots,a_7)=(2,3,5,7,11,13,17,19)$ and $a_{15-j}=a_j$. The degrees of $A,B,C,D$ are the rows
$$
\begin{pmatrix}-3&-1&2&2\\1&1&0&-2\\1&-1&-1&1\\1&1&-1&-1\end{pmatrix}.
$$

Use character labels $0,1,2,3$ for $++,+-,-+,--$ on the lifts $iZ,iX$, with addition by bitwise XOR. Write $[q]$ for the corresponding representation and $R=\sum_q[q]$. The unadorned cover action using these $SL_2$ lifts will be called native. The anticommuting matrices give commuting involutions on the degrees in use because each total degree is even. The canonical residue has trivial character.

Allow further honest character twists $t_A,t_B,t_C,t_D$. Define
$$
\omega=t_A+t_B,\qquad \phi=t_C+t_D,\qquad \delta=\omega+\phi.
$$
The determinant is the trivial line upstairs with character $\delta$. Q28 uses $(1,0,1,0)$, hence $\omega=\phi=1$ and $\delta=0$. We compute cohomology before any additional projection. For the relation between an upstairs character and invariant projection see [Blesneag et al., Eq. 2.15](https://arxiv.org/pdf/1512.05322#page=9).

## G2 · Which linked bundles are available?

Write products for tensor products. The Q28 bundle is given by
$$
0\to C\to F\to D\to0,\qquad
0\to B\to V\to A\oplus F\to0 .
$$
Use nonzero classes $c$ in $H^1(CD^*)$, $\lambda\xi$ in $H^1(BA^*)$ and $\beta$ in $H^1(BF^*)$ restricting to a nonzero class in $H^1(BC^*)$. This restriction is an isomorphism because $BD^*$ is acyclic. The preimage of $A$ is $E$, and $V/E=F$. All groups in this report are on $X$.

Compute with the [tetraquadric Koszul sequence, Buchbinder et al., Appendix C](https://arxiv.org/pdf/1311.1941#page=39). A factor of degree $-1$ kills ambient cohomology. In degree $k_i\ge0$ use $y$ exponents $0,\ldots,k_i$, and in degree $k_i\le-2$ use $-1,-2,\ldots,k_i+1$ on the overlap. The latter slots count the cohomological degree $j$. All ambient total line degrees used are 0 or $-8$. Thus on a Laurent label $e$ the native generator signs are $(-1)^{\sum e_i}$ for sign change and $(-1)^j$ times reversal $e\mapsto k-e$ for interchange. Multiplication by $P$ preserves each character.

| Native bundle | $H^1$ | $H^2$ |
|---|---|---|
| $A$ | $2R$ | 0 |
| $B$ | $R$ | 0 |
| $C,D,BD^*$ separately | 0 | 0 |
| $BA^*,CD^*,AB,CD$ separately | $R-[0]$ | $R-[0]$ |
| $BC^*$ | $3R$ | 0 |
| $AD$ | $R$ | 0 |
| $BD$ | $2R$ | 0 |
| $AC$ | 0 | $2R$ |
| $BC$ | 0 | $R$ |

These lines have no $H^0$ or $H^3$. In particular, the ambient $H^2$ multiplication for $BA^*$ from the degree shifted by $-(2,2,2,2)$ has square blocks of sizes $(12,11,11,11)$ and ranks $(12,10,10,10)$ at this member by rational elimination.

Thus the linked shape with honest line lifts requires and admits $\omega,\phi\ne0$. Each fixes one native line of choices of $\xi,c$, respectively. The third arrow has three dimensions in each required character. Invariant extensions exist by exactness of finite-group averaging in characteristic zero. There are 144 admissible lists of line twists, **48** with equivariantly trivial determinant. These count choices of labels, without identifying isomorphism classes.

## G3 · Which tens survive?

The map $H^1(AD)\to H^2(AC)$ induced by $c$ acts on the ambient representatives by multiplication of a bidegree $(1,1)$ form on factors three and four by a nonzero quadratic on factor four. It is injective for every such quadratic, since the polynomial ring is a domain. There is no additional Koszul quotient in that target. The transpose $H^1(BD)\to H^2(BC)$ is surjective. For $\delta\ne0$ the duality between the two maps includes a determinant character twist. All maps are equivariant for their actual source and target lifts.

Consequently $H^1(AF)=0$, $H^1(BF)=R$ and $H^2(BF)=0$. In the exterior sequence with $G=A\oplus F$,
$$
0\to BG\to\wedge^2 V\to\wedge^2G\to0 ,
$$
only $H^1(CD)$ survives on the right. Its connecting map lands in the zero group $H^2(BF)$, since both legs lie in $F$. There are no missing $H^0$ terms. Thus as representations, without choosing canonical splittings,
$$
\boxed{ H^1(V)=3R,\qquad
H^1(\wedge^2 V)\simeq (R-[\omega])\oplus R\oplus(R-[\phi])
=3R-[\omega]-[\phi]. }
$$

The three contributions come from $AB,BF,CD$. The ten space has dimension ten. Every character occurs. The families all lie in $H^1(E)$ because $F$ is acyclic. Their exterior contraction sees only the quotient $H^1(CD)$. The other $2R-[\omega]$ directions are silent in this cubic. Below we check that every character of the quotient contributes.

Removing $c$ while keeping the same shape with $F=C\oplus D$ replaces the ten result by $5R-[\omega]-[\phi]$. The $AD$ and $CD$ boundaries then both land in $H^2(BD)=0$ since there is no $D\to B$ class. Varying or removing $\beta$ does not change the count or the family product on the quotient. Removing $\lambda\xi$ retains the count for $c\ne0$ and gives rank two on each allowed nonzero quotient block. Edge deletions here are cohomology controls only.

## G4 · Ranks and descent

Let $\rho,\sigma$ be the two family characters and $\eta$ the ten character after twisting. The target is $H^3(\det V)=[\delta]$. Hence
$$
\rho+\sigma+\eta=\delta .
$$
The active quotient requires $\tau=\eta+\phi\ne0$, where $\tau$ is the native character of the $CD$ representative. Set $r=\rho+t_B$ and $u=\sigma+t_B=r+\omega+\tau$. In sector $r$ the native $A$ character is $r+\omega$ and the native $B$ character is $r$. This reduces all the product tests to $3\cdot3\cdot4=36$ blocks.

### Basis and direct calculation

In this subsection $\langle e\rangle$ denotes a Laurent monomial, with its $x$ powers completing the specified multidegree. For character $k$ let $k_Z,k_X$ be its high and low bits and $\epsilon_k=(-1)^{k_X}$. The two normal $A$ classes and ordinary $B$ class in native sector $k$ are
$$
\begin{aligned}
\widehat A_{k,j}
&=\langle-1-j,-1-f,0,0\rangle+
  \epsilon_k\langle-4+j,-2+f,0,0\rangle,\quad
j=0,1,\quad f=(k_Z+j)\bmod2,\\
B_k&=\langle0,1-k_Z,0,-1\rangle-
  \epsilon_k\langle1,k_Z,0,-1\rangle .
\end{aligned}
$$
The $CD$ class $s_\tau$ has the overlap exponent $-1$ in factor three and factor-one polynomial $x_1y_1,\ x_1^2-y_1^2,\ x_1^2+y_1^2$ respectively for $\tau=1,2,3$.

For reproducible scales put
$$
L_{ij}=\langle0,0,-1-i,-1-j\rangle+
  \epsilon_\omega\langle2,0,-3+i,-5+j\rangle
$$
in the ambient normal degree for $BA^*$. Take $\widehat\xi_1=L_{11}$. In order $01,03,10,12,14,21,23$ the coefficients of $\widehat\xi_2,\widehat\xi_3$ are
$$
\begin{aligned}
&(60,-79,-131,-60,79,11,180),\\
&(-180,-107,257,180,107,103,180).
\end{aligned}
$$
The host derives these cycles from the kernel. The guest uses the displayed representatives. Any nonzero scalar multiple changes the new entry by that scalar.

Write $I$ for the trace reading coefficient $\langle-1,-1,-1,-1\rangle$ in top ambient normal degree. The two split entries $I(A_{k,j} B_{k+\tau}s_\tau)$ form the vector
$$
(x,y)=
\begin{cases}
(0,-2),&\tau=1,\\
(-2,\,2\epsilon_k\epsilon_\tau),&\tau=2,3 .
\end{cases}
$$
Take $k=r+\omega$ and let $a=(y A_{k,0}-x A_{k,1})/2$ be the split null direction. Define $a'$ by replacing $r$ by $u$. By the character rule and Serre duality, $a s_\tau$ pairs to zero with the entire $H^1(B)$ and is exact. Also $H^2(B)=0$. In the Čech–Koszul resolution take
$$
dv=-\xi_\omega a,\qquad dw=a s_\tau,\qquad
m=I\big(a'(v s_\tau-\xi_\omega w)\big).
$$
This is the correction on the two split null directions. Indeed $(\lambda v,a)$ lifts $a$ in the extension complex with off-diagonal differential $\lambda\xi_\omega$. Multiplying by $s_\tau$ and subtracting the boundary with lower entry $w$ leaves $(\lambda(v s_\tau-\xi_\omega w),0)$. Choices of lift add split $B$ terms annihilated by $a'$. Also $H^1(ACD)=H^1(B^*)=0$ on the cover. Since both split cross blocks are nonzero and the $B,B$ entry vanishes, the allowed $3\times3$ block has rank three exactly when $\lambda m\ne0$. Otherwise it has rank two.

| $\omega$ | $\tau$ | $m$ for $r=0,1,2,3$ | Block rank |
|---:|---:|---|---:|
| 1 | 1 | $638,\ 638,\ -986,\ -986$ | 3 |
| 1 | 2 | $2494,\ -2494,\ -2494,\ 2494$ | 3 |
| 1 | 3 | $58,\ -58,\ 58,\ -58$ | 3 |
| 2 | 1 | $17990,\ 17990,\ 17990,\ 17990$ | 3 |
| 2 | 2 | $-121776,\ 121776,\ -121776,\ 121776$ | 3 |
| 2 | 3 | $0,\ 0,\ 0,\ 0$ | 2 |
| 3 | 1 | $-36290,\ -36290,\ -36290,\ -36290$ | 3 |
| 3 | 2 | $0,\ 0,\ 0,\ 0$ | 2 |
| 3 | 3 | $752,\ -752,\ 752,\ -752$ | 3 |

The numbers are upstairs cochain coefficients. They do not determine physical magnitudes. For a ten of definite character with nonzero quotient projection, the four blocks have disjoint source and target sectors. Thus the whole upstairs family matrix has rank 12 or 8 respectively. The three quotient characters use different sets of blocks, so there is no further linear kernel across them.

### What changes with the descent?

* **Actual Q28.** The ten spaces, in order $0,1,2,3$, have dimensions $(3,1,3,3)$. The corresponding dimensions in the coupling quotient are $(1,0,1,1)$. In each active sector the pair of family characters must differ by the ten character and the block rank is three. In particular a projection retaining the lone character-1 ten would retain no family cubic from that ten.
* **Different honest lift of the same linked bundle.** Stability upstairs in Q28.C implies simplicity. Two linearizations differ by scalar automorphisms indexed by the group, and the cocycle condition makes the ratio a character. The resulting common twist translates the family labels and leaves all ten labels unchanged. The invariant coefficient in the table can switch between $638$ and $-986$. The rank stays three.
* **Different linked data with trivial determinant.** Here $\omega=\phi\ne0$. For an invariant ten $\tau=\omega$, so all 48 lists give rank three on the invariant quotient direction. The exceptional mixed blocks with $\{\omega,\tau\}=\{2,3\}$ do depend on the arrows.
* **Honest line actions with nontrivial determinant.** The representation formula and product table still hold on the cover with output character $\delta$. Three trivial input characters cannot contribute to a nontrivial output. This statement concerns equivariant cohomology alone.

## G5 · Independent checks

Use the two ordered charts on each factor with the tensor Čech sign and a rightmost Koszul generator $\theta$ of degree $-1$, $d\theta=P$. For the ordered cup convention see [Stacks, Čech cohomology of complexes](https://stacks.math.columbia.edu/tag/01FP). As in Q27.C, the Koszul complex restricts quasi-isomorphically on affine intersections. Passage through the Čech–Dolbeault double resolution compares this calculation with the holomorphic extension. For an overlap monomial with $y$ exponent $e$ in degree $k$, a contraction sends it to its negative on chart 0 if $e\ge0$, or to its positive copy on chart 1 if $e\le k$, and otherwise to zero. When both charts work, either contraction is valid. Take tensor contractions with projection on preceding factors.

The host uses rational kernel elimination and sparse integral cochains to lift the classes, solve for $v,w$ and check the differential identities. The fresh offline PCP-OS guest uses dense chart tensors and a separate pairing. With $dz=s_\tau a'$ set $M=a z+w a'$. Since $d(v z)=-\xi_\omega a z-v s_\tau a'$, one gets $m=-I(\xi_\omega M)$. Only the closed classes $v s_\tau-\xi_\omega w$ and $a'$ need to commute in cohomology. The guest removes the normal part of $M$ by contraction before pairing with $\widehat\xi_\omega$. It includes mixed poles, all ordered polynomial pairs, both uniform contracting choices and the four final chart readings. It also multiplies the $AD$ representatives by each allowed quadratic. The first comparison exposed opposite ordering of two degree-one factors in that multiplication. The verifier now checks both signs and compares in increasing slot order. No rank changed.

Run `python -IBO -X utf8 verify.py` with Python 3.10+ and adjacent source and logs. The verifier prints `PASS` after matching 84 numerical rows plus status, checking hashes and clean exit and rejecting 988 mutations. The receipt records emulator termination. Both methods share a physical host and input geometry. Primary papers and version histories were inspected. No change affecting the calculation was identified.

## G6 · Disposition

Retain the invariant rank-three result under honest changes of descent of the stated bundle. Preserve the distinction between the full ten multiplicities and the quotient that enters the cubic. These computations provide input to later projection tests and do not classify gauge embeddings or determine a physical low-energy spectrum.

This FULL child self-review used Core, Mathematics, Science and Quality Assurance 1.0 in the commissioned Enterprise 1.0.17 packet with Astra 1.0.0. The four source digests matched the parent basis. Evidence is inspectable. Model generation is opaque and review controls are procedural. Delivery is to the parent and one signed research checkpoint.
