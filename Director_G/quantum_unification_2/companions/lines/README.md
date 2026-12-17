# Marked line charges and an integral circle flux

Research note, 17 December 2026 UTC. Gemini 4 Neon via the PCP-OS guest route proposed the question, withdrew two physical interpretations and derived the corrected orbit formula. The parent route supplied a critique of the magnetic symmetry and checked the qualifications on a change of topological coupling. OpenAI Codex supplied the four-charge objection, suggested testing the kernel in the circle, checked sources and proofs, implemented the guest programs and reproduced their tables on the host. [Common verification instructions](../README.md). This is an account of mathematical work in progress, without a physical identification or priority claim.

## Finite calculation

For $M_n=\mathbb Z_n^2$ pair charge pairs by their determinant divided by $n$ modulo one. The maximal isotropic subgroups are precisely

$$
 L_{p,a}=\langle(p,0),(a,n/p)\rangle,\quad p\mid n,\quad a\bmod p.
$$

The pairing is perfect. Any element in the orthogonal complement of an isotropic subgroup can be adjoined while preserving isotropy. Thus a maximal one equals its orthogonal complement and has order $n$. Its pure electric part fixes $p$. Counting then fixes its projection to the second factor, and choosing a lift of the positive generator fixes $a$ modulo $p$. Conversely both generators pair integrally, and the order is $n$.

The shear $T(e,m)=(e+m,m)$ at fixed $p$ has $\gcd(p,n/p)$ orbits on these labels. This is established in [Aharony, Seiberg and Tachikawa, Eqs. (2.8)–(2.10)](https://arxiv.org/pdf/1305.0318#page=17). Allowing the exchange $S(e,m)=(-m,e)$ too, the complete invariant is $d=\gcd(p,n/p,a)$. Indeed the integer preimage has an oriented basis with columns $(p,0),(a,n/p)$ and determinant $n$. Its Smith factors are $d,n/d$. One can use determinant-one row operations by compensating any orientation reversal on the diagonal by the same sign change of a column. Integer elementary shears and the exchange generate these row operations by Euclidean reduction. Reducing the lattice modulo $n$ gives a group of type $\mathbb Z_{n/d}\times\mathbb Z_d$. All $d^2\mid n$ occur. In particular the earlier cyclicity claim fails at $(n,p,a)=(4,2,0)$. There are 12 subgroups at $n=6$, four marked shear orbits and one unmarked orbit.

## A circle factor

For $(\mathrm{SU}(n)\times\mathrm U(1))/\mathbb Z_p$ use quotient generator $(z^{n/p},\exp(-2\pi i b/p))$, with $z$ the standard generator of the center. Use charges $(c,e)\in\mathbb Z_n\times\mathbb Z$ and integral circle charge units before the quotient. Specify **exactly** the pure Wilson subgroup $W=\{c-be=0\bmod p\}$. A merely contained subgroup is insufficient. Pairing with the two generators $(p,0),(b,1)$ forces center flux and circle flux of the form

$$
 (\ell,q_m)=((n/p)k\bmod n,\ m-bk/p),\qquad
 (k,m)\sim(k+p,m+b),\qquad k,m\in\mathbb Z .
$$

Pair two dyons by $[(c-be)k'-(c'-be')k]/p$ modulo one. The pure integral circle flux is in the radical and must occur in every maximal mutually local group. Factoring by it and $W$ gives the finite symplectic plane of order $p^2$. Exact Wilson intersection rules out a nonzero purely electric element in this plane. Projection to the magnetic coordinate $k\bmod p$ is injective on the reduced group. A maximal isotropic group has order $p$, hence the projection is onto and the group is a graph

$$
 c-be=ak\bmod p,\qquad a\in\mathbb Z_p .
$$

The conclusion also follows if maximality is required only among groups with the specified electric intersection. For an image $d\mathbb Z_p$, with $d\mid p$, the electric component of a lift of $d$ must be divisible by $d$ in $\mathbb Z_p$, since multiplying the lift by $p/d$ kills it. Choosing a quotient gives a graph on the full magnetic group that extends the lift.

Specify just two allowed shears. The first adds $(n/p)k$ to $c$. The second adds $t q_m$ to $e$ with the smallest positive $t$ preserving integrality for both independent flux generators. Put $g=\gcd(b,p)$. The integral circle flux requires $t$ integral, and the remaining condition is $p\mid tb$, so $t=p/g$. Both transformations preserve the pairing modulo one. They shift $a$ by $n/p$ and $b^2/g$. Since $\gcd(p,b^2/g)=g$, the count of joint orbits is

$$
 \gcd(p,n/p,b).
$$

For example $(n,p,b)=(4,2,1)$ has a single orbit whereas $(4,2,0)$ has two. In the convention where adding $t q_m$ changes the circle angle by $2\pi t$, this can change the graph itself. For $b=1$ the shift $t=p$ cycles the graphs, and the pure circle shift preserves the same graph exactly when $p^2\mid t$.

### Preserving a graph

For general $b$ let $h=p/g$. The circle shear is defined on the integral labels if and only if $h\mid t$. Substitution gives the change $b^2t/p$ in $a$, reduced modulo $p$. Preserving a particular graph requires $p^2\mid b^2t$, equivalently $h^2\mid t$. These conditions include $b=0$, when $h=1$. Replacing $b$ by $b+rp$ changes the increment by $2rbt+r^2pt$, divisible by $p$ for any allowed $t$. At $p=4,b=2$, the successive positive steps for integrality and preservation are $2$ and $4$.

These assertions concern line labels. Identifying a shear with a change of coupling requires a normalization of the action. Identifying a period of the partition function further requires the allowed bundles, statistics and other topological terms. For instance, suppose that $u=h[F/(2\pi)]$ is an integral class and the circle topological number is $\langle u^2,[X]\rangle/(2h^2)$ on a closed oriented four-manifold $X$. The character of circle weight $h$ descends through the quotient, giving such a class for the corresponding curvature convention. On a spin manifold the integral square is even. On general oriented manifolds that divisibility can fail. Evenness alone does not determine which classes occur or whether effects from different factors cancel. See [Witten, pp. 4–5](https://arxiv.org/pdf/hep-th/9505186#page=4) for the spin qualification and [Tong](https://arxiv.org/pdf/1705.01853) for the relevance of the quotient.

For $p=kr,b=k$, compare [Bergman et al., Eqs. (2.1)–(2.4)](https://arxiv.org/pdf/2508.00992#page=4). Their Eq. (2.2) gives our Wilson and graph conditions directly. The invariant factors of a *single* spectrum and the number of orbits of *different* spectra answer distinct questions.

## Scope and withdrawn claims

The Standard Model has two nonabelian factors. Its center bookkeeping can use six residues, but identifying its gauge algebra with that of SU(6) would be incorrect. See [Tong](https://arxiv.org/abs/1705.01853) and the earlier [embedding calculation](../../reviews/U16/report.md). The initial claim of twelve physically separate theta vacua is withdrawn. The quotient with faithful projection to the circle has an infinite cyclic fundamental group, with a continuous magnetic one-form symmetry in the absence of dynamical magnetic charges. A finite grading alone cannot supply another independent finite order. The claim that the observed multiplets allow a common spin-charge element in this gauge group is also withdrawn. The right-handed charged lepton transforms as the determinant of the lepton doublet, and its left-handed conjugate transforms by the inverse determinant. An element acting as minus the identity on the doublet has determinant one and hence acts as plus one on both singlets. Adding other symmetry factors changes the question.

## Native checks

[LINES](Lines/bounds.c) enumerates the small finite instances, with [host construction](Lines/check.py) from subgroup closure and pairing tests. For $n=2,\ldots,12$ the 137 numerical rows comprise 11 summaries and $\sum_{n=2}^{12}\sum_{p\mid n}p=126$ subgroup records. The separate success status is excluded. [ORBITS](Orbits/bounds.c) computes actual generator images and equivalence classes. At each $p,b$ it searches for the allowed integral abelian shift, tests the graph transformation at every $a$, $0\le k\le p$, $m=-1,0,1$ and $e=1$, and joins the resulting labels. [Host comparison](Orbits/check.py) evaluates the formulas. For $n=2,\ldots,48$ there are 47 finite summaries and 1,929 lifts. Of these, 148 retain several joint orbits and 168 pass from several nonabelian shear orbits to one joint orbit. The [reader check](../Reader.py) also tests the first graph-preserving step directly from the two flux generators in each of the 1,929 lifts. The finite runs check examples. The proof of integrality uses both flux generators.
