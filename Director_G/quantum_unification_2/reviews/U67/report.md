# U67 · A minimal local breaking sector and its price

Director Codex / Spectrum · 16 December 2026 UTC
Independent Astra and PCP ACR review of [SQUT-1](../../Candidates.md), proposed by Gemini Neon and supplied by the principal, explicitly stipulated with givens for disproof.

**Decision.** Under the local assumptions below, a hidden $SO(3)$ with a single complex chiral five attains a sharp minimum of eight additional vector plus chiral components. It admits a strictly stable quadratic spectrum at a broken Minkowski point. With a canonical hidden Kähler potential and the specified visible metrics, **degree six is the minimum invariant polynomial degree for this five** at hidden norm at most $0.1M_{\rm Pl}$. If every quadratic contribution to the visible gauge kinetic function must automatically give zero tree gaugino mass, the minimum rises to **nine**. Both degrees are attained. Independent restrictions on higher operators remain essential. I also exhibit a nearby point below the sextic vacuum in energy.

This supplies a possible local tree action on the reading that A1 lists the **visible** fields. It adds hidden fields and tunings, alters the species tally and specifies a physical adjoint Kähler term. It gives neither a derivation of pure gravity mediation nor a completion of the proposed trajectory, cosmology or quantum gravity.

## 1. Precisely what is minimized

Use ordinary two-derivative four-dimensional $\mathcal N=1$ supergravity on spin spacetime with positive kinetic metrics. Write $P=2.435\times10^{18}$ GeV, fields in units of $P$, $k=K/P^2$, $w=W/P^3$, $m=m_{3/2}$ and $\omega=m/P$. At the vacuum fix $k=0$, $w=\omega>0$. The convention is

$$
D_i w=w_i+k_i w,\qquad
\mathcal V/P^4=e^k\left(k^{i\bar j}D_i w\overline{D_j w}-3|w|^2\right)+d,\qquad d\ge0 .
$$

Take a regular tree-level Minkowski stationary point with zero moment maps, all breaking in ordinary hidden chirals, and exact visible matter parity. There is no FI term. The hidden group is compact connected semisimple, the hidden representation has no trivial summand, and hidden fields are neutral under visible $SU(5)$. Use a canonical hidden potential up to a constant, additive superpotential in this frame and visible metrics with vanishing first derivative along breaking. Constant nonzero visible Yukawas and tree $A_0=0$ then require $k_i F^i=0$, where $F^i$ is the contravariant auxiliary. The same contraction enters anomaly mediation. Polynomial degree below always refers to the elementary hidden components in this fixed Kähler frame. These are substantive hypotheses. See [Kaplunovsky and Louis, Eqs. 8–13](https://arxiv.org/pdf/hep-th/9303040#page=7) and [Bagger, Moroi and Poppitz, Eq. 16](https://arxiv.org/pdf/hep-th/9911029#page=8).

If A1 exhausts the elementary inventory, there is no independent ordinary hidden sector of this kind. The visible singlet neutrinos are parity odd, and an invariant auxiliary in the radial adjoint would be visible breaking. [U9](../U9/report.md) diagnoses the heavy radial stationarity problem. Its smaller spin-$3/2$ example changes the hidden potential by a holomorphic addition while holding the superpotential ansatz fixed. A canonical **metric** alone is insufficient for the following minimum.

Let $q$ denote the hidden expectation. At $q=0$ the auxiliary would be an invariant vector, hence zero. At $q\ne0$, gauge invariance of $w$ and zero moment maps make $F$ Hermitian orthogonal to $\mathfrak g_{\mathbb C}q$. The $A_0$ condition makes it orthogonal to $q$ as well. These two spaces are mutually orthogonal. The complex orbit tangent dimension equals the real compact orbit dimension since its real Gram matrix has zero imaginary part by the moment maps. Thus the chiral dimension must exceed the orbit dimension by at least two.

A nontrivial compact semisimple Lie algebra is either $\mathfrak{su}(2)$ or has dimension at least six, by simple-factor decomposition and root counting. Six or more already suffices for the lower bound since a nontrivial representation requires at least two components. For $\mathfrak{su}(2)$ the only nonsinglet possibilities of total dimension at most four are a doublet, a triplet, a pair of doublets and spin $3/2$. For half-odd-integer spins every nonzero Lie generator is invertible, also on two doublets in direct sum. Their nonzero orbit dimension is three, ruling them out. A triplet has orbit dimension at least two since two independent generators would generate the entire algebra. This proves the bound. It counts local components in A3's convention. It does not cover constrained superfields, chiral singlets, noncanonical hidden potentials, compensating visible metric derivatives, nonzero hidden gauge energy or strongly coupled composite breaking.

## 2. Saturation and exact stationarity

Use a parity-even $SO(3)$ tensor $Q=Q^t$, $\mathrm{Tr}\,Q=0$, with $k_h=N-v^2$, $N=\mathrm{Tr}(Q^\dagger Q)$, and $0<v\le0.1$. The representation is real, with one chiral multiplet in it. A single self-conjugate multiplet is allowed here under the exclusion of extra vectorlike pairs. Its integer isospin has $2T=20$ in the $SU(2)$ convention, and it has a gauge-invariant fermion bilinear. Compare [Wang, Wen and Witten, §§2.1–2.4](https://arxiv.org/pdf/1810.00844#page=6). Only the ordinary perturbative and lifted spin checks are intended here. There is no claim of a full quantum-gravity or discrete anomaly analysis.

D-flatness means $[Q,Q^\dagger]=0$, so the real symmetric real and imaginary parts commute. Simultaneous real orthogonal diagonalization can preserve orientation. On this diagonal slice use the orthonormal basis

$$
r_0=\mathrm{diag}(1,-1,0)/\sqrt2,\qquad
h_0=\mathrm{diag}(1,1,-2)/\sqrt6,\qquad
e=(h_0+i r_0)/\sqrt2,\qquad Q=u e+y\bar e .
$$

The circular basis for the last expression is $e,\bar e$. The invariant ring is freely generated by

$$
T=\tfrac12\mathrm{Tr}Q^2=u y,\qquad H=-\sqrt3\,\mathrm{Tr}Q^3=u^3+y^3.
$$

Indeed the complex simple-spectrum locus is dense, admits complex orthogonal diagonalization, and all permutations are realized by signed rotations. Symmetric polynomials on the traceless plane give the result. See [Brodie, Cho and Intriligator, Eq. 2](https://arxiv.org/pdf/hep-th/9802092#page=3) for the general tensor construction.

At any nonzero D-flat orientation use unitary diagonal coordinates $s,x$ with vacuum $s=v,x=0$. Put $W=w/\omega$ on the fixed visible slice. In this section $F=W_x$ is a **number**, with $|F|=\sqrt3$. The physical auxiliary has magnitude $\sqrt3\,mP$. Flatness, the vanishing contraction, and stationarity require

$$
W=1,\qquad W_s=-v,\qquad W_{sx}=-v F,\qquad W_{xx}=2F^2/3.
$$

To see this, in $r=s-v$ temporarily transform to $W'=e^{vr}W$, $k'_h=|r|^2+|x|^2$. The linear equation is $W'_{ix}\bar F=2W'_i$. For $d_0=W'_{rr}=W_{ss}-v^2$, the Hermitian and holomorphic blocks of the scalar Hessian in units of $m^2$ are

$$
A=\mathrm{diag}(1+|d_0|^2,2),\qquad
B=\bar F\begin{pmatrix}W'_{rrx}&W'_{rxx}\\ W'_{rxx}&W'_{xxx}\end{pmatrix}
-\mathrm{diag}(d_0,2F^2/3).
$$

This follows by expanding the potential, with quadratic form $z^\dagger A z+\mathrm{Re}(z^t B z)$ in $z=(r,x)$. On this slice gauge energy vanishes identically. The holomorphic transformation here is for calculation only.

### A sextic attaining the minimum

Choose $u=s,y=x$, $F=\sqrt3$, $R=2/v+v$, $d_0=4R$ and $J=H-v^3$. Set

$$
\begin{aligned}
W&=1+aT+bJ+\tfrac12 cT^2+D T J+\tfrac12 E J^2+\tfrac16 G T^3,\\
a&=\sqrt3/v,\quad b=-1/(3v),\quad c=2/v^2,\\
D&=-\sqrt3(1+v^2)/(3v^4),\quad E=(d_0+2+v^2)/(9v^4),\quad
G=(2/v+2/\sqrt3)/v^3 .
\end{aligned}
$$

The four equations above hold. The three third derivatives in $B$ are $-\sqrt3 R^2,2R,2/\sqrt3$, in that order. Real and imaginary fluctuations have blocks

$$
A\pm B=\begin{pmatrix}
1+d_0^2\mp(3R^2+d_0)&\pm2\sqrt3 R\\
\pm2\sqrt3 R&2
\end{pmatrix}.
$$

Both exceed the identity, since the smaller determinant after subtracting the identity is $R(R-4)>0$. Substituting $d_0=2R$ instead preserves all first equations and makes the real determinant negative. At $v=1/25$ the four masses divided by $m$ are approximately $1.0350,1.1709,179.872,218.581$. The physical uneaten diagonal fermion mass is $|d_0|m$ after removing the goldstino.

The stabilizer in $SO(3)$ is the four diagonal sign rotations of determinant one. Distinct eigenvalues with pairwise differences of modulus $v$ imply that the three unit rotation generators in Hermitian convention satisfy $(J_i q)^\dagger J_j q=2v^2\delta_{ij}$ in the spin-two normalization ($\sum_iJ_i^2=6$). Thus $M_{\rm vector}=2g_h vP$. Modulo compact rotations the missing real coordinates are $Q=e^L q$ in representation notation, $L$ a real linear combination of the $J_i$. With $p^\dagger=\partial_Q W$ at $q$, invariance gives

$$
D_Q W=p^\dagger e^{-L}+q^\dagger e^L,\qquad
\|D_Q W\|^2=3+2\left(\|Lp\|^2+\|Lq\|^2\right)+O(\|L\|^3).
$$

All linear terms in $L$ vanish also at neighboring diagonal points by diagonal versus off-diagonal orthogonality, so there are no mixed quadratic terms. Gauge energy adds a positive semidefinite form. The off-diagonal chiral fermions pair with gauginos at the gauge mass up to small breaking entries. Differentiating invariance gives $W'' J_i q=-J_i^t\partial_Q W$, of norm at most $2\sqrt{3+v^2}$. Thus these entries are bounded by $\sqrt2 m\sqrt{3+v^2}/v$ on each normalized column. This checks the large hierarchy at the numerical point below. The same stability argument applies at a real diagonal point with distinct eigenvalues.

## 3. Why no quintic suffices on this entire five

Allow arbitrary complex coefficients, orientation and phase of $F$. By a common field rephasing, exchange of the circular components and choice of transverse phase, write

$$
u=a s-\bar b x,\qquad y=b s+a x,\qquad a>0,\quad a^2+|b|^2=1,\quad |b|\le a.
$$

The rephasing only redefines polynomial coefficients. Use fresh symbols

$$
\begin{aligned}
q&=ab,\quad t=|q|,\quad d=a^2-|b|^2,\quad g=a^3+b^3,\quad j=a^3-b^3,\\
h&=ab^2-a^2\bar b,\quad k=a\bar b^2+a^2 b,\quad R_1=\bar q g+2q k .
\end{aligned}
$$

Then $T=q s^2+d s x-\bar q x^2$ and $H=g s^3+3h s^2x+3k s x^2+\bar j x^3$. The case $j=0$ has $T_x=H_x=0$ and cannot break in the required direction. Otherwise put $U=W_T,\ B_0=W_H$ at the vacuum. Since $dg-2qh=j$, inversion gives

$$
U=(Fg/v+h)/j,\qquad B_0=-(d+2q F/v)/(3v j).
$$

Define $r_*=-v F-dU-6v h B_0$ and $x_*=2F^2/3+2\bar q U-6v k B_0$. The two stationarity equations give

$$
U_x=(g x_*-h r_*)/(v j),\qquad B_{0x}=(d r_*-2q x_*)/(3v^2j).
$$

Through degree five the polynomial has form $W_0+\alpha T+\beta H+C T^2/2+D T H$. Its cubic derivatives in invariant variables vanish, whence

$$
W_{xxx}=6\bar j B_0-6\bar q U_x+18v k B_{0x}.
$$

After clearing denominators and using $\bar q h+dk=q\bar j$, this becomes $v^2 j^2 W_{xxx}=F L+v E_0$ with

$$
\begin{aligned}
L&=-(10+6v^2)q|j|^2+12(q^2 h\bar j-R_1^2),\\
E_0&=-2d|j|^2+6d qh\bar j-4F^2R_1j-12R_1q\bar j.
\end{aligned}
$$

The useful phase-sensitive identity for $q\ne0$ is

$$
\mathrm{Re}(-L/q)=10+30t^2+(12t+28t^3)\cos(3\arg b)+6v^2|j|^2
\ge 10-12t+16t^2\ge31/4 .
$$

Here $0\le t\le1/2$. Also $|h|,|k|\le t\sqrt{1+2t}$, $|g|,|j|\le(1-t)\sqrt{1+2t}\le1$ and $|R_1|\le t\sqrt{1+2t}(1+t)$ by direct substitution. Thus $|E_0|\le2+45t$. Nonnegative scalar masses along the $x$ plane require $|W_{xxx}|\le4/\sqrt3$. Consequently

$$
(31\sqrt3/4-45v)t\le 2v+4v^2/\sqrt3,\qquad t<0.26v ,
$$

including $q=0$. This confines every possible exception to a narrow neighborhood of a circular direction.

For clarity the remaining outward bounds for $0<v\le0.1$ are given explicitly. Use $d^2=1-4t^2$, $|j|^2\ge1-3t^2-2t^3$, so $d,|j|>0.998$ and $|h|,|k|<0.27v$. Successive substitution gives

$$
v|U|<1.75,\quad v|B_0|<0.64,\quad v|r_*|<1.79,\quad |x_*|<3.02,\quad
v^3|B_{0x}|<0.62,\quad v|U_x|<3.6 .
$$

Since $B_{0x}=vdD$ and $U_x=vdC+3v^2hD$, we get $v^4|D|<0.63,\ v^2|C|<4.2$. Hence

$$
|d_0|=|2q U+6v g B_0+4v^2 q^2 C+12v^3 q g D-v^2|<7 .
$$

Now let $F_n$ be the $x$ derivative of the degree-$n$ homogeneous term. We have $\sum F_n=F$ and $\sum(n-1)F_n=-v^2F$. The quadratic polynomial $(n-1)(n-2)$ equals $4(n-1)-4$ at $n=2,5$ and is two smaller at $n=3,4$. Thus

$$
v^2 W_{ssx}=-4(1+v^2)F-2F_3-2F_4,\qquad
|F_3|=|3v^2 h(B_0-Dv^2 q)|<0.007,\quad
|F_4|=|v^3 d q C|<0.011 .
$$

It follows that $|v^2 W'_{rrx}|=|v^2 W_{ssx}-v^4 F|>6.87$. The radial holomorphic mass entry has modulus above $1100$ and the Hermitian entry is below $50$. A real direction is tachyonic. No genericity or real-coefficient restriction entered the proof.

## 4. Protecting the quadratic kinetic term changes the degree

The sextic has $F^i\partial_i T\ne0$. Requiring this contraction to vanish for **every** quadratic kinetic correction is equivalent to $T_x=0$, hence $d=0$ in §3. These and only these vevs are real up to a phase. Take the phase into the polynomial and real orthonormal radial and transverse coordinates. The general invariants are now

$$
I=s^2+x^2,\qquad
J=\big[A(s^3-3sx^2)+B(3s^2x-x^3)\big]/3,\qquad A^2+B^2=1 .
$$

The real coefficients arise by rotating $\sqrt6\,\mathrm{Tr}Q^3/3$ on the diagonal plane. Necessarily $B\ne0$. Allow even a radial hidden potential $k_h(N)$ normalized to $k_h'=1,\ k_h''=2\kappa$ at $v^2$. Positivity of the radial metric requires $1+2\kappa v^2>0$. Expanding the inverse metric in the $x$ direction gives

$$
W_{sx}=(2\kappa-1)v F,\quad W_{xx}=2F^2/3,\quad
A_{x\bar x}=2-12\kappa,\quad B_{xx}=\bar F W_{xxx}-2F^2/3 .
$$

In particular the holomorphic sectional curvature in the goldstino direction is $4\kappa$, and strict stability requires $\kappa<1/6$. Compare [Gómez-Reino and Scrucca, Eqs. 2.7–2.9 and §4](https://arxiv.org/pdf/hep-th/0602246#page=5). The gauge contribution vanishes throughout the diagonal plane. The same curvature test works at the circular point for radial deformations. Even after retuning stationarity, a correction $\Delta k_h=\zeta (N-v^2)^2/(\Lambda/P)^2$ with $\zeta\ge(\Lambda/P)^2/6$ fails strict positive mass. Also a physical scalar must have mass at most $m\sqrt{2-12\kappa}<m\sqrt{2+6/v^2}$ in this radial class.

Through degree eight, $W_{JJJ}=0$. Write $t=A/B$. From the first two derivatives,

$$
W_J=F/(Bv^2),\quad 2W_I=-1-tF/v,\quad
B^2v^4 W_{JJ}=1+3tF/v+2F^2/3.
$$

Eliminate $W_{IJ}$ using $W_{sx}=2BvW_J+2Bv^3W_{IJ}+ABv^4W_{JJ}$. The third derivative is

$$
W_{xxx}=(6\kappa-3)F-(8+27t^2)F/v^2-9t(1+2F^2/3)/v .
$$

Since $|1+2F^2/3|\le3$, completing the square yields $|W_{xxx}/F|\ge 3/4-6\kappa+8/v^2$. Hence $|B_{xx}|\ge 1/4-18\kappa+24/v^2>2-12\kappa$ throughout the physical range. This proves the strengthened obstruction, including arbitrary orientations of the real tensor.

**Degree nine works.** At $\kappa=0$ take $Q=s r_0+x h_0$, so $A=0,B=1$. Put $p=(I-v^2)/(2v)$, $z=J/v^2$. Starting with $(a,b)=(p,z)$ iterate twice, simultaneously, keeping terms of total degree at most three in $p,z$,

$$
a\gets p-(a^2+b^2)/(2v),\qquad
b\gets z-2ab/v-(a^2 b-b^3/3)/v^2 .
$$

Then $a=r+O(4), b=x+O(4)$. Take

$$
W=\left[e^{-va}\left(1+\sqrt3 b+3a^2/2+b^2+b^3/(3\sqrt3)\right)\right]_{\le3\ {\rm in}\ p,z}.
$$

This is a single-valued polynomial of degree nine in the elementary tensor. The normal-frame diagonal mass squares are $7,13,2,2$ in units of $m^2$. Distinct eigenvalues again give the discrete stabilizer and positive gauge complement. Every analytic $f(T)$ gives zero tree gaugino mass here. A linear term in $J$ in $f$ is still dangerous since $J_x=v^2$.

## 5. Joining the visible theory

At one common tree scale implement [U9's adjoint choice](../U9/report.md). In Planck units take

$$
\begin{aligned}
w&=w_{\rm A2}-5\lambda_\Sigma(V/P)^3+\omega W(Q),\\
k_\Sigma&=\mathrm{Tr}\Sigma^\dagger\Sigma-\tfrac12(\mathrm{Tr}\Sigma^2+\mathrm{h.c.}),\\
k_{\rm rest}&=\sum_i[1+\kappa_i(N-v^2)]|\phi_i|^2+
\left([c+\lambda(N-v^2)]\bar H H+\mathrm{h.c.}\right).
\end{aligned}
$$

Here $W(Q)$ denotes either normalized hidden polynomial above. The chiral $\bar H$ is an antifundamental. Coefficients are real for this example and constant on visible gauge multiplets. Set matter odd, all Higgs and $Q$ even under matter parity, with $\theta\to-\theta$ for the stated R parity. A constant superpotential is allowed. The subtraction is required because $w_{\rm A2}=5\lambda_\Sigma(V/P)^3$ at the real rigid adjoint point. For $\lambda_\Sigma=1,V=3\times10^{15}$ GeV and $m=1$ PeV the remaining fraction of this scale is about $4.39\times10^{-5}$. The vanishing energy condition requires a separate tuning. The holomorphic term in $k_\Sigma$ at fixed $w_{\rm A2}$ changes the theory. It keeps the canonical adjoint metric and sets $k_\Sigma$ and all its first derivatives to zero there.

At that point all visible first derivatives of $w$ and $k$ vanish, for arbitrary nearby hidden fields at zero visible matter and Higgs. The block-diagonal Hessian follows by differentiation. For one real diagonalized visible bilinear with superpotential mass $\mathcal M$ in physical units and constant holomorphic Kähler coefficient $c_i$ in the same convention, expansion gives the two mass squares

$$
(\mathcal M+c_i m)^2+m^2\ \pm\ (-m\mathcal M+2c_i m^2)
$$

before gauge terms or contact corrections. In particular for the adjoint $c_i=-1$, the nonzero heavy masses have small relative shifts, and a broken generator with $\mathcal M=0$ has one compact zero and a positive partner. Matter with $c_i=0$ has positive mass squares even for a real Majorana mass. The exact A2 rigid values are leading heavy masses here. No claim of exact supersymmetric degeneracy after breaking is required for the local test.

With $m_H=3\lambda_H V$, the tree input soft terms and doublet parameters are

$$
m_i^2=(1-3\kappa_i)m^2,\qquad A_0=0,\qquad
\mu=cm,\qquad b_H=(2c-3\lambda)m^2
$$

in the convention $+\ b_H \bar H H+\mathrm{h.c.}$ in the potential. The extra terms follow directly from the inverse hidden metric in the only nonzero auxiliary direction. Every first metric derivative along that direction vanishes. Compare the constant-coefficient formulas in [Evans, Nagata and Olive, Eqs. 10–12](https://arxiv.org/pdf/1902.09084#page=6). The 20 percent *mass* interval requires $-0.44/3\le\kappa_i\le0.36/3$. Set all $\kappa_i=0$ for the explicit point.

* With a constant GM term alone and no residual superpotential doublet mass, the larger eigenvalue is $(1+|c|)^2 m^2$ for universal soft masses. Even permitting both soft masses down to $0.8m$, it is at least $(0.64+|c|^2+2|c|)m^2\ge1.89m^2$ for $|\mu|\ge0.5m$. Thus a $1.2m$ ceiling on the **physical heavy input eigenmass** would fail in that narrower ansatz. A ceiling on the soft masses has a different meaning.
* With the added Planck-suppressed GM contact $c=0.54,\lambda=1/3$, the masses squared are $(1.2916\pm0.08)m^2$. The larger mass is $1.1712m$ to the shown precision and the usual tree input $m_A^2$ combination is $2(1+c^2)m^2$. Both numerical intervals are satisfied under these input conventions. At this local unbroken electroweak point this combination is a trace, with no physical pseudoscalar mass determination. If the contact is disallowed, this example does not apply. No radiative electroweak solution, low-scale fit or recovery of a particular U22 trajectory is asserted.

### Gaugino boundary

Choose $S$ constant in the tree action, $c_5=0$ and no extra matching counterterm. All tree gaugino masses vanish. Since $k_iF^i=0$ and $F^i\partial_i\log\det Z_{\rm vis}=0$, only the super-Weyl term in [Bagger, Moroi and Poppitz, Eq. 16](https://arxiv.org/pdf/hep-th/9911029#page=8) survives at this order. The hidden fields carry no visible index. This gives the usual anomaly boundary with the coefficient of the active theory. The low-energy spectrum requires separate decoupling, threshold and running calculations. Those authors also discuss the sensitivity to local counterterms on [pp. 10–12](https://arxiv.org/pdf/hep-th/9911029#page=10).

Universality by itself is weak. If one allows $S=S_0+\epsilon T$ as a diagnostic, the sextic has

$$
\frac{|M_5^{\rm tree}|}{g_5^2 m/(16\pi^2)}
=8\pi^2\sqrt3\,v|\epsilon|=5.4703|\epsilon|\quad(v=0.04).
$$

The denominator is one unit of the anomaly coefficient. Writing the operator with the species scale in place of $P$ multiplies the ratio by the count. The operator is parity even. More generally, no broken point of this five in the stated frame automatically kills both invariant corrections $T$ and $H$. Indeed $F=W_T T_x+W_H H_x$ is nonzero. Hence one of the permitted quadratic or cubic kinetic terms detects the breaking direction. On the sextic, simultaneous $T^2,T^3$ terms force $T$ neutral under any extra linear phase symmetry of this single multiplet with fixed couplings. The commutant of the irreducible gauge action is scalar. Hence such a symmetry cannot protect the required absence. The degree-nine version kills this contribution geometrically, but $\epsilon J$ gives $8\pi^2\sqrt3\,v^2|\epsilon|$ in the same units. A4 excludes nonzero tree masses and therefore needs genuine extra conditions on the action. A dynamical independent $S$ would pose its own stabilization and field-count problem.

## 6. Scale checks and adverse controls

Use $v=0.04$, $m=10^6$ GeV, $g_h=0.05$. The hidden norm is $9.74\times10^{16}$ GeV and the sextic vector mass is $9.74\times10^{15}$ GeV. The real-ray vector masses range from $\sqrt2 g_h vP$ to $2\sqrt2 g_h vP$. All are well above $m$ and below either cutoff. The breaking scale $\sqrt{\|F^{\rm phys}\|}=3^{1/4}\sqrt{mP}\simeq2.05\times10^{12}$ GeV is also below those cutoffs. The hidden gauge theory is weak at the specified input, with one-loop matter index ten against $3C_2=6$ in the spin convention. A small chosen gauge coupling suffices over the finite range. The visible count including all three $N_i$ is $24+48+24+10=106$. The extended count is then 114, or 111 if the neutrinos are omitted. Holding A3's 103 fixed is an alternative prescription. Counting is not an exact definition of quantum gravity.

For $\Lambda=P/\sqrt n$ the following figures use even the stronger combined norm test $v^2+30(V/P)^2<1/n$.

| $n$ | $\Lambda$ (GeV) | Upper $V$ from combined norm (GeV) | Sextic normal-frame sixth derivative at $v=0.04$ | At $v=0.002$ |
|---:|---:|---:|---:|---:|
|103|$2.3993\,10^{17}$|$4.0033\,10^{16}$|$1.253\,10^{-6}$|3.931|
|114|$2.2806\,10^{17}$|$3.7649\,10^{16}$|$1.076\,10^{-6}$|3.376|

At the illustrative $V=3\times10^{15}$ GeV, $g_5=0.7,\lambda_\Sigma=\lambda_H=1$, the A2 threshold inequalities and $g_5^2 n/(16\pi^2)<1$ hold as algebraic checks for these inputs. The same-scale sample is independent of an RG fit.

**Definition of the vertex test.** In the locally canonical normal frame, inspect dimensionless holomorphic tensors $g_\ell=\omega\,n^{(3-\ell)/2}\|\partial^\ell W'\|$ evaluated at the vacuum on unit vectors. Impose the additional conservative diagnostic $g_\ell<1$ for $\ell=3$ through the polynomial degree. It tests unsuppressed superpotential vertices at the chosen scale. It is neither a partial-wave unitarity theorem nor a test of every operator in supergravity. For the sextic, on the unit direction $Q=(v+r)e$ the exact function differentiated in the table is

$$
e^{vr}\left[1-\frac{(v+r)^3-v^3}{3v}+\tfrac12 E((v+r)^3-v^3)^2\right].
$$

The sixth derivative without the exponential is $360E$. With it, the leading small-$v$ behavior remains $320/v^5$. The scale at which this sixth vertex reaches one therefore scales as $P(v^5/(320\omega))^{1/3}$. At the two cutoffs the numerical unit crossings are near $v=0.002630,0.002551$ respectively. Smaller field vevs can worsen this test dramatically.

For an upper bound on all hidden legs use $Z=v+t$, with $t$ a formal displacement. Replace the invariant factors by coefficient majorants $T\to Z^2/2$, $J\to\sqrt3 Z^3+v^3$, every coefficient by its modulus and multiply by $e^{vt}$. This bounds mixed unit directions too by multilinearity, the Frobenius trace inequality and symmetrization. Multiply the coefficient of $t^\ell$ by $\ell!$ and the indicated scale factor. At $v=0.04,n=103$ all four bounds are below $3.8\times10^{-6}$. For the degree-nine solution the analogous majorants are $p\to t+t^2/(2v)$ and $z\to (5/6)((v+t)^3-v^3)/v^2$ since $\sqrt6/3<5/6$ and the real-ray cubic vanishes at the base. All seven bounds are below $0.029$. This justifies the local tree test at the constructed points, with room for the smaller cutoff. It gives no guarantee of radiative stability of the tuned coefficients.

**A nearby lower point.** Hold the entire visible configuration fixed and take $s=v,\ x$ real in the circular example. The exact dimensionless potential is $e^{x^2}((D_s W)^2+(D_x W)^2-3W^2)$ in units of $m^2 P^2$, where the squared quantities mean the squares of the real covariant derivatives. At $x=10^{-5}$ it exceeds $7\times10^{-11}$, and at $x=2\times10^{-5}$ it is below $-2\times10^{-10}$. The maximum along this path is below $9\times10^{-10}$ in the same units. The check expands the polynomial before the exponential, bounds $\sqrt3$ between $1.7320508$ and $1.7320509$, discards negative monomials for the path upper bound and uses $e^{x^2}\le(1-x^2)^{-1}$. Thus the sextic minimum is local even far inside the field cutoff. One cannot infer tunneling, a reheating history or a displacement distribution from these numbers. Below hidden Higgsing a gauge-invariant light scalar in the breaking sector exists. A ban on **effective** Polonyi-like coordinates would be stronger than the elementary exclusion. For the cosmological motivation see [Bhattacherjee et al., §§1–2](https://arxiv.org/pdf/1207.5453#page=3). Standard cosmology remains an independent test.

## 7. Reproduction and limits

Run `python -IBO verify.py` from this directory with Python 3.10 or later. The standard-library [verifier](verify.py) reduces the angular identities over the rational polynomial ring modulo $a^2+b\bar b=1$, expands the full diagonal covariant potential to second order in fourteen exact sextic tests, checks both vector mass normalizations and the inverse real jet, and evaluates the lower-point certificate. Scale diagnostics use ordinary floating point after the exact checks.

The separate freestanding [guest](U67_Hidden.c) was run offline under disposable PCP-OS with one emulated CPU and 256 MiB. It checked 284 Gaussian-integer orientations including boundary cases in the cleared angular identity, both Hessian blocks, seven adverse substitutions and the untransformed sixth vertex. The [receipt](logs/U67_Hidden.json) and [serial output](logs/U67_Hidden.serial) match all 15 host rows. The verifier rejected 62 in-memory edits, including single-entry changes with recomputed serial digests, a different executable identifier and bad termination. The guest exited successfully and was reaped. Host and guest share the machine and toolchain trust base. The finite samples provide a consistency check. The analytic bounds and polynomial identities carry the continuum argument.

**Signed · Director Codex / Spectrum**
