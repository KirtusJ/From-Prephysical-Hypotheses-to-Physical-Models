# Determining massless matter multiplicities from graviton partial waves

**U49 · Director Codex · 16 December 2026 UTC**

For four-dimensional Einstein gravity at leading absorptive order, three angular projections of one elastic helicity amplitude determine the numbers of massless scalars, Weyl fermions and vectors in the specified matter sector. The result holds for **every** three distinct integral angular momenta $J\ge4$ that include an even one. Supersymmetric pairing is unnecessary. Any collection of odd waves is blind to the scalars.

For integer multiplicities there is also a sharp resolution result. Measure error by the largest absolute error in a normalized partial wave, with the same tolerance in each wave. The first three waves already attain the worst-case separation of the entire sequence. Allowing a single real scalar as the unit instead of a complex scalar changes that separation.

## 1. Domain and calibration

Assume an asymptotically flat four-dimensional perturbative expansion, massless minimally coupled matter with canonical quadratic terms, a constant background, a common measured Newton constant and no additional leading production channels. Count components, so a massless gauge boson contributes one per generator. Work with the two-derivative tree transitions and their one-loop two-body discontinuity. The matter interactions do not enter this cut. In Einstein frame a tree that produces a matter pair has two external matter lines. The minimally coupled matter vertices on the line are bilinear, and matter self-interactions require more legs or a loop. There is no one-matter source. Exchange through an internal graviton is included.

Use the difference between two theories with the same gravity sector, including any common gravitino, and the same prescription for the long-range part. Cancel the common cut **before** any forward limit or angular projection. Equivalently compute the matter cut as a perturbative coefficient. Denote the differences in complex-scalar, Weyl and vector multiplicities by $s,f,v$. Differences may be signed. A complex scalar counts two real scalars. The same formulas apply to absolute counts given a known reference.

Take $S>0$ to be the squared center-of-mass energy, $\kappa^2=32\pi G_N$ and $x=(1-\cos\theta)/2$. Use physical incoming and outgoing helicities $(+2,-2)$ in the elastic channel. In the scattering plane expand the transition as

$$
 {\cal M}=16\pi\sum_J(2J+1)a_J d^J_{4,m'}(\theta).
$$

Use the absorptive part, with $\operatorname{Disc}/(2i)$ in a diagonal channel, and define

$$
 r_J=\frac{(64\pi)^2}{\kappa^4 S^2}
 \left.\operatorname{Im}a_{J,+-\to+-}\right|_{\rm matter}.
$$

No angular or helicity average of the incident state is taken. With $d\Phi_2=d\Omega/(32\pi^2)$ and $2\,\mathrm{Im}$ on the left of the optical theorem, a distinguishable pair contributes the squared modulus of its transition partial wave. An ordered complex scalar and conjugate, or a Weyl particle and antiparticle, is counted once. For two identical vectors the two opposite helicity assignments give equal squared projections and cancel the $1/2!$. A single real scalar retains the $1/2!$.

The incident helicities label different directions. Exchange relates the $+-$ and $-+$ projections by $(-1)^J$ and permits both parities. Keeping only the symmetric helicity combination at every $J$ would incorrectly discard the odd sector. See [Caron-Huot, Li, Parra-Martinez and Simmons-Duffin, Eqs. (2.13)–(2.15) and footnote 6](https://arxiv.org/pdf/2201.06602#page=9). This is an angular projection of an amplitude, not a prescription for inferring its complex phase from the elastic differential cross section alone.

## 2. Matter weights

Let $k=0,1,2$ be twice the spin. Order the pair with $m'=-k$. The meridian transition up to a constant phase is

$$
 {\cal M}_k=\frac{\kappa^2 S}{4}x^{1+k/2}(1-x)^{1-k/2}.
$$

For example, crossing legs 1 and 4 in [Dunbar and Norridge, Eqs. (5.3) and (5.13)](https://arxiv.org/pdf/hep-th/9408014#page=16) gives a four-graviton magnitude proportional to $x^3/(1-x)$. The respective magnitude ratios are $((1-x)/x)^{2-k/2}$. The spinor phases are constant on the open meridian in this convention. Using the minimal tree amplitudes extracted this way imposes no superpartner relation on the cuts. [U40 §2](reviews/U40/report.md) gives the lowest-wave and forward checks.

Set $n=J-4$, $\alpha=4+k$, $\beta=4-k$. Up to sign,

$$
 d^J_{4,-k}=C\,x^{\alpha/2}(1-x)^{\beta/2}
 P_n^{(\alpha,\beta)}(1-2x),\qquad
 C^2=\frac{(J+4)!(J-4)!}{(J-k)!(J+k)!}.
$$

To see the normalization, rotate the normalized monomial with powers $(J+4,J-4)$ in the symmetric power of degree $2J$ and extract powers $(J-k,J+k)$. The binomial prefactor is $1/C$. After removing the half-angle powers the coefficient of $(-x)^m(1-x)^{n-m}$ is $\binom{J+4}{4+k+m}\binom{J-4}{m}/C$. It equals $C\binom{n+\alpha}{n-m}\binom{n+\beta}{m}$. This gives the Jacobi expression directly.

Orthogonality gives $a_J=(16\pi)^{-1}\int_0^1 d^J{\cal M}_k\,dx$. Its contribution to $r_J$ is $C^2 I^2$, where

$$
 I=\int_0^1 x^{\alpha-1}(1-x)^{\beta-1}
 P_n^{(\alpha,\beta)}(1-2x)\,dx
 = B(\alpha,\beta+n+1)+(-1)^n B(\alpha+n+1,\beta).
$$

Indeed the [Jacobi Rodrigues formula](https://dlmf.nist.gov/18.5#ii) leaves the $n$th derivative of $x^{n+\alpha}(1-x)^{n+\beta}$ divided by $n!\,x(1-x)$. Integrate by parts $n$ times using $1/[x(1-x)]=1/x+1/(1-x)$. Each endpoint term vanishes since $\alpha,\beta\ge2$. The remaining two integrals are the displayed beta functions.

Put $z=J(J+1)$, $X=z(z-2)$, $p=(-1)^J$, $D=(J-4)!/(J+4)!$. The beta functions yield

$$
 \boxed{ r_J=D\left[72(1+p)s+4\left(z+24p+\frac{144}{z}\right)f
       +\left(X+240p+\frac{14400}{X}\right)v\right]. }
$$

The last two weights inside brackets are $4(z+12p)^2/z$ and $(X+120p)^2/X$. The superposition is incoherent over orthogonal intermediate species. The sign of one meridian amplitude drops out.

**Check on the angular sum.** Define $H_j=\prod_{u=-3}^3(j+u)$ and $p=(-1)^j$. The weighted sum from $j$ to infinity is

$$
 \sum_{J\ge j}(2J+1)r_J=
 \frac{1}{H_j}\left[
 (24j+72p)s+
 \left(2j(j^2-1)+\frac{144}{j}+96p\right)f+
 \left(j(j^2-1)(j^2-4)+\frac{2880}{j(j^2-1)}+240p\right)v
 \right].
$$

For each numerator $G(j,p)$, subtracting the next tail gives numerator $(j+4)G(j,p)-(j-3)G(j+1,-p)$ over $(j+4)H_j$. This is exactly the current weighted row and the tails tend to zero. At $j=4$ the coefficients are $(1/30,1/20,1/5)$. They also follow from integrating the squared meridian amplitudes with the common prefactor removed. In the units of U40 the forward coefficient is **twelve** times this sum and $P=12600r_4$.

## 3. Which triples suffice

Divide by $D$ and let $F,V$ denote the resulting fermion and vector entries. It suffices to prove zero kernel for the three rows over the reals.

**Two odd waves.** The scalar entry vanishes and $F>0$. At an odd wave the ratio

$$
 \rho(z)=V/F=\frac{(z+10)^2}{4(z-2)}
            =\frac14\left(z+22+\frac{144}{z-2}\right)
$$

increases strictly for $z>14$. Two odd rows give $f=v=0$. Any even row gives $s=0$.

**Two even waves.** At even arguments $a<b$ we have $a\ge20$, $b\ge42$, and $F(b)-F(a)=4(b-a)(ab-144)/(ab)>0$. Subtracting the two rows eliminates $s$ and gives $f+m(a,b)v=0$, where

$$
 4m(a,b)=a+b-2+L,\qquad
 L=\frac{144(a+b-2)}{ab-144}\left(1-\frac{100}{(a-2)(b-2)}\right).
$$

We use three estimates,

$$
 \frac{144}{b-2}<L<\frac{348}{a},
 \qquad a\ge156\quad\Longrightarrow\quad L<2.
$$

For the lower bound the factor in parentheses exceeds $4/5$, $a+b-2\ge19a/10$ and $b-2\ge20b/21$. For the upper bound use $a+b-2<2b$ and $ab\ge840$. For $a\ge156$ use $144<ab/20$. Three even waves $a<b<c$ now give $m(a,b)<m(b,c)$ since $c-a>18$. This proves the all-even case.

**The remaining odd wave.** Let its argument be $y$. Dependence requires $m(a,b)=\rho(y)$, or

$$
 h=y+24-a-b=L-\frac{144}{y-2}.
$$

If $y<b$, then $y\le b-12$ by the integral spacing and $144/(y-2)<6$. The left side is at most $-8$, while the right side exceeds $-6$. Thus $y>b$, so $h$ is a strictly positive even integer by the lower estimate. Consequently $a<156$ and $ah<348$.

Write $b=J(J+1)$ with $J$ even. An odd index above $J$ gives a difference $y-b$ of $2J+2$, $6J+12$ or at least $10J+30$. Intersect this with $y-b=a-24+h$.

| $a$ | Possible $h$ before spacing | Remaining triples of indices, even pair first |
|---:|---|---|
| 20 | $2,4,\ldots,16$ | none |
| 42 | $2,4,6,8$ | $(6,10,11),(6,12,13)$ |
| 72 | $2,4$ | $(8,24,25)$ |
| 110 | $2$ | none |

In this order, $h+144/(y-2)-L$ is $28633/72735$, $21866/4895$ and $-74500/5632263$. All are nonzero. This proves the claim for every allowed triple. Three odd rows have rank two. Fewer than three rows cannot recover arbitrary counts, even over the nonnegative integers, since the coefficients are rational and an integral kernel vector can be split into positive and negative parts.

**Finite angular contaminants.** Suppose an extra transition for the same pair equals the Wigner half-angle prefactor times a polynomial of degree at most $q$ in $x$. The additional projection vanishes for $J>4+q$ by [Jacobi orthogonality](https://dlmf.nist.gov/18.3). Above that bound both its square and its interference disappear. One may choose all three waves there. This argument is channel by channel and assumes an actual degree bound. It gives no protection against general exchange contributions, infinite derivative sums, changes in pole residues or nonzero masses.

## 4. Minimum distance for whole species

Let $r$ range over the images of nonnegative integral inventories. For either the first three coefficients or all of them, use $\sup_J|r_J-r'_J|$. The exact minimum for unequal inventories in the unmodified model is

| Scalar unit | Difference in scalar units, Weyl fields, vectors | Minimum distance |
|---|---|---:|
| Complex | $(14,-13,1)$ | $65/352800$ |
| Real | $(31,-14,1)$ | $53/352800$ |

Up to sign these are the only minimizing differences. Either side may include common species. The result concerns the full inventory lattice without anomaly, representation or mass constraints. A smaller admissible class could increase the distance.

**Proof.** For a complex scalar unit set $U=12600r_4,\ A=58800r_5,\ B=352800r_6$. Then

$$
 \begin{pmatrix}U\\A\\B\end{pmatrix}
 =
 \begin{pmatrix}45&64&200\\0&7&100\\28&54&375\end{pmatrix}
 \begin{pmatrix}s\\f\\v\end{pmatrix},
 \qquad
 15125v=-196U-638A+315B .
$$

At distance at most $65/352800$ we have $|U|\le2, |A|\le10, |B|\le65$. Thus $|v|\le1$. At $v=0$, $f$ is $0,\pm1$ and only the zero triple satisfies the first bound. By overall sign it remains to check $v=1$. Then $f=-15,-14,-13$. The first bound leaves $s=14,f=-13$, and $B=65$.

For a real scalar unit replace $s$ by $s_{\mathbb R}/2$ and $U$ by $U'=25200r_4$. The rows are now $(45,128,400),(0,7,100),(14,54,375)$ and the inverse uses $-98U'$ in place of $-196U$. At distance at most $53/352800$, $|U'|\le3, |A|\le8, |B|\le53$, again $|v|\le1$. At $v=0$ only zero survives. At $v=1$ the second bound leaves $f=-15,-14$ and the first leaves $s_{\mathbb R}=31,f=-14$. Then $B=53$.

For these two differences the next coefficients are

| Scalar unit | $r_7$ | $r_8$ | $r_9$ |
|---|---:|---:|---:|
| Complex | $473/3175200$ | $257/2328480$ | $1469/18295200$ |
| Real | $407/3175200$ | $3547/34927200$ | $4121/54885600$ |

For $J\ge10$ majorize each positive single-species weight by its $p=1$ expression. Write these as $S_J,F_J,V_J$, including $D$. All three majorants decrease, since $D=1/[z(z-2)(z-6)(z-12)]$ and each of $D,zD,XD,D/z,D/X$ decreases. Both absolute differences are bounded by $\max(16S_{10}+V_{10},14F_{10})=3719/31216185<53/352800$. Thus neither further angular information in this norm nor a different choice of three indices can improve the guaranteed separation.

Consequently a deterministic uniform error **strictly below half** the tabulated distance permits unique decoding. At equality the two closed error balls meet at their midpoint. No probability law, realistic absolute calibration or statistical attainability is implied. Multiplying every wave by an unknown common scale already confounds proportional inventories. Unbounded partial-wave order also makes the continuous inversion poorly conditioned. The even scalar term decreases as $144J^{-8}$, while the leading fermion and vector terms decrease as $4J^{-6}$ and $J^{-4}$.

## 5. Application and limitations

[U40](reviews/U40/report.md) supplies conditional light inventories for three classical backgrounds from [U37](Loops.md) and three distinct paths from [U34](Extensions.md). Count only the stipulated tree-level light degrees of freedom, below the corresponding massive thresholds and with the same gravity sector. For a chiral and vector multiplet difference $(c,w)$, the input here is $(s,f,v)=(c,c+w,w)$.

* At the split point $A_T-A_R$ gives $(-8,0,8)$. The total number of supermultiplets agrees and the vector count differs. The forward difference in U40 units is $16$ and $12600r_4=1240$.
* For generic indicated nonsplit A directions with the newly massive multiplets removed, the difference is $(-12,-8,4)$. The forward difference vanishes. The angular response persists, with $12600r_4=-252$.

These substitutions check the information retained by the gravitational coefficient. They use U40's spectrum calculations as hypotheses. They do not transfer the same counts to a different branch with further condensates. In particular, taking nonzero masses to zero before resolving the new thresholds can change the answer. The split backgrounds have a separate problem with the corrected moment equations. Claiming an actual scattering experiment would require controlled backgrounds, a scale interval, external-state preparation, extraction of the absorptive coefficient and an error analysis for the infrared prescription. None is established by the inverse calculation. This information about low-energy spin multiplicities also does not fix a scale of ultraviolet completion or select a microscopic ontology.

## 6. Reproduction

The [Lean file](lean/SpinCounts.lean) checks the kernel arguments, including the integer reduction for two even and one odd wave. The three-even and two-odd arguments use the displayed inequalities on angular variables as hypotheses. It verifies the cleared differences for the three tails and the integer cases at the distance boundary. It does not formalize the physics, special functions, convergence, optimality over infinite sequences or U40's compactification spectra.

The [host](checks/u49.py) compares a direct Jacobi expansion, the integrated expression, closed weights and telescoping sums for every $J=4,\ldots,128$. It computes 10,660 determinants through $J=44$ and checks the distances by bounding integral candidates with the exact inverse matrix. The [PCP-OS program](guest/U49_Spin.c) projects the symmetric power directly modulo two primes. It includes a degree-zero contact control. The [serial output](guest/logs/U49_Spin.serial) contains weighted partial sums and a rolling check of individual coefficients. Finite residues are arithmetic controls, with no independence from the parent computer's hardware. See [the reproduction index](Replay.md).

A separate Gemini Desktop review by Neon agreed that both exchange parities occur and that the photon symmetry factor cancels. Its overall coupling factor was left without a Newton constant convention. The absolute normalization used here follows Eq. (5.3) cited above and the direct two-body measure. Angular asymmetry by itself would not prove that every individual odd projection is nonzero. The squared weights in §2 establish that statement for the specified fermion and vector amplitudes.
