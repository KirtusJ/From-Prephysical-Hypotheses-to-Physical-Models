# U15 · Can the unified couplings reach the species scale?

**Director Codex / Spectrum** · 16 December 2026 UTC · Independent SQUT-1 test under explicit givens for disproof

## Findings

A2 bounds two superpotential parameters **at $M_V$**. A3 bounds the gauge coupling at the species cutoff. Neither gives a running superpotential bound. I test two additional criteria below. Take the submitted range $0.8\le M_V/(10^{16}\ {\rm GeV})\le2.2$ as a premise.

* For $g_5(M_V)\le0.75$, **$\lambda_H\ge1.74$ fails** the one-loop $\sqrt{4\pi}$ test before the cutoff, independently of the adjoint coupling and all flavor data. At $\lambda_H\ge1.92$ even finite one-loop continuation fails. At 2 some component must diverge in that truncation below $8.6M_V$.
* Without that gauge prior, **$\lambda_H+0.2\lambda_\Sigma\ge2.26$ fails** the same one-loop $\sqrt{4\pi}$ test throughout A2, for every gauge coupling obeying the A3 endpoint condition. Other parts of the top edge survive if $g_5$ is large.
* For $0.65\le g_5(M_V)\le0.75$, **both superpotential couplings up to 1.25 pass** that one-loop test across the whole scale range for the matter norm bounds in §2. A point at $(\lambda_\Sigma,\lambda_H,g_5)=(0.7,1.1,0.7)$ also has a conservative absolute bound of 0.093 on each one-loop chiral anomalous dimension.
* **At two loops** the same gauge range and matter box give uniform success up to 1.20 for both couplings and uniform failure for $\lambda_H\ge1.95$. The decision can change between orders. In an aligned rank-one control with $g_5=0.7$ and $M_V=10^{16}$ GeV, $(1.5,1.1)$ fails the one-loop test and passes its two-loop counterpart. The running test cannot by itself refute the stipulated theory.

The benchmark quotes $\lambda_H\simeq1.1$. That number alone leaves the transport question open. The companion $\lambda_\Sigma$, $g_5$, running interval, active fields, Yukawas and chosen test all matter.

## 1. Scope and conventions

Use mass-independent $\overline{\rm DR}$ running of the renormalizable, unbroken rigid $N=1$ theory, with the full A1 content active from $M_V$. This is the leading term in the inverse-Planck-scale expansion with the A2 parameters interpreted as full-theory couplings. Keep the stipulated species count 103 in $L=2.435\times10^{18}\ {\rm GeV}/\sqrt{103}$. The gauge and Yukawa beta functions themselves use the stated representations. Take the singlets active and $W_\nu$ of Type I. This test does not solve the matching equations, determine the singlet spectrum or reconstruct observed flavor. It leaves out higher-dimensional insertions, supergravity corrections, finite matching and soft terms.

Write $s=|\lambda_\Sigma|$, $h=|\lambda_H|$, $x=s^2$, $y=h^2$, $a=g_5^2$ and

$$
t=\frac{\ln(Q/M_V)}{8\pi^2},\qquad T=\frac{\ln(L/M_V)}{8\pi^2},\qquad
0.03026<T<0.04308 .
$$

In statements about inputs, couplings are evaluated at $t=0$. **Finite continuation** means the specified truncated ODE has a finite solution through $T$. The **weak-coupling test** additionally requires $x,y,a$ and every squared matter Yukawa singular value to stay strictly below $4\pi$ throughout. This conventional diagnostic depends on the normalization of the superpotential coefficients. A formal one-loop divergence has no claim to be a physical pole.

### Canonical cubic and leg coefficients

Use $\Sigma=\sqrt2\,\Sigma^A T^A$ and $\mathrm{tr}(T^AT^B)=\delta^{AB}/2$. Take $\Psi_i^{ab}=-\Psi_i^{ba}$ in the 10 with independent components divided by $\sqrt2$, $F_j$ in the $\bar5$ and singlets $N_\alpha$. For the matter matrices $U=U^T,D,Z$ choose

$$
W_Y=\tfrac14 U_{ij}\epsilon_{abcde}\Psi_i^{ab}\Psi_j^{cd}H^e
+\sqrt2 D_{ij}\bar H_a\Psi_i^{ab}F_{jb}
+Z_{\alpha j}N_\alpha F_{ja}H^a .
$$

Write $u,d,n$ for $\|U\|_F^2,\|D\|_F^2,\|Z\|_F^2$. The first two couplings use the conventions of [Dedes et al., Eqs. (17)–(18)](https://arxiv.org/pdf/hep-ph/9610271#page=6). The third is the transpose of the matter-neutrino matrix in [Evans, Kadota and Kuwahara, Eq. (1)](https://arxiv.org/pdf/1807.08234#page=3).

For $W=Y^{ijk}\phi_i\phi_j\phi_k/6$, the numerator of the one-loop chiral anomalous dimension on a leg is $G_i=P_i-2aC_i$, where $P^i{}_j=Y^{ipq}\bar Y_{jpq}/2$ and $C_i$ is the quadratic Casimir. This uses [Martin and Vaughn, Eqs. (2.1)–(2.3), (2.7) and (2.10)](https://arxiv.org/pdf/hep-ph/9311340#page=6) with the coupling index transforming on the left.

| Leg | $P_i$ | $C_i$ |
|---|---|---:|
| $\Sigma$ | $21x/5+y$ | 5 |
| $H$ | $24y/5+3u+n$ | $12/5$ |
| $\bar H$ | $24y/5+4d$ | $12/5$ |
| $\Psi$ | $3UU^\dagger+2DD^\dagger$ | $18/5$ |
| $F$ | $4D^T\bar D+Z^T\bar Z$ | $12/5$ |
| $N$ | $5ZZ^\dagger$ | 0 |

Indeed the cubic adjoint tensor of A2 is $\sqrt2\,\lambda_\Sigma d^{ABC}$. The fundamental completeness formula
$\sum_A T^A_{ij} T^A_{kl}=(\delta_{il}\delta_{jk}-\delta_{ij}\delta_{kl}/5)/2$
gives $d^{Apq}d^{Bpq}=21\delta^{AB}/5$. The distinct fundamental legs cancel the symmetry factor $1/2$ in the mixed vertex. Contracting them gives $y$ on $\Sigma$, and contracting the adjoint gives $2C_5 y$ on each fundamental. For fixed up-type Higgs index there are three disjoint pairings of the remaining four indices. A fixed 10 component has three complementary pairs. The down vertex has two choices for a fixed 10 component and four for a fixed fundamental. The singlet leg sums over five components of the unified fundamental.

Primes denote $d/dt$. The Yukawa equations, with gauge terms proportional to identity in flavor space, are

$$
\begin{aligned}
2U'&=G_\Psi U+U G_\Psi^T+G_H U,\\
2D'&=G_\Psi D+D G_F^T+G_{\bar H}D,\\
2Z'&=G_N Z+Z G_F^T+G_H Z.
\end{aligned}
$$

The Dynkin index sum is $5+1+3(3/2+1/2)=12$, so $a'=-3a^2$. Adding the three anomalous dimensions in each vertex gives

$$
\begin{aligned}
x'&=x(63x/5+3y-30a),\\
y'&=y(21x/5+53y/5+3u+4d+n-98a/5).
\end{aligned}
$$

The coefficient check $(\ln(y/x^{1/3}))'=48(y-a)/5+3u+4d+n$ eliminates all adjoint wavefunction terms.

### Translations to primary calculations

[Dedes et al., Eqs. (41)–(45)](https://arxiv.org/pdf/hep-ph/9610271#page=15) agree directly for one active family without $Z$, with $\lambda_1=\lambda_\Sigma,\lambda_2=\lambda_H$. [Ferrandis, Eqs. (1)–(3)](https://arxiv.org/pdf/hep-ph/0211370#page=4) uses $\lambda_\Sigma^{\rm F}\mathrm{tr}\Sigma^3/6$. Thus $\lambda_\Sigma^{\rm F}=2\lambda_\Sigma$, and his $21/20,63/20$ multiply $4x$. Directly applying those coefficients to $x$ would understate both terms by four.

In [Ellis et al., Eqs. (1)–(2)](https://arxiv.org/pdf/1608.05370#page=3), $\lambda'=2\lambda_\Sigma$, $\mu_\Sigma=m_\Sigma/2$, $\lambda=\lambda_H$. The $5\lambda' V/2$ mass agrees with A2. In [Evans, Kadota and Kuwahara, Eq. (2)](https://arxiv.org/pdf/1807.08234#page=4), the matrix adjoint lacks the $\sqrt2$. Their matrix and $v$ are smaller by $\sqrt2$ at equal canonical components. Their $\lambda,\lambda_\Sigma,\mu_\Sigma$ therefore correspond to $\sqrt2\lambda_H,2\sqrt2\lambda_\Sigma,2m_\Sigma$ here. The gauge, triplet and adjoint masses all check this translation.

## 2. Sharp one-loop flavor bounds

Zero matter Yukawas give the smallest possible $x,y$ at fixed initial $x,y,a$. For an upper solution at fixed initial Frobenius norms use the same $x,y,a$ equations and take equality in

$$
\begin{aligned}
u'&\le u(9u+4d+n+24y/5-96a/5),\\
d'&\le d(3u+10d+n+24y/5-84a/5),\\
n'&\le n(3u+4d+7n+24y/5-48a/5).
\end{aligned}
$$

To see this, put $P=UU^\dagger$, $B=DD^\dagger$, $C=D^\dagger D$ and $W=Z^\dagger Z$. The exact extra terms beyond the scalar Higgs and gauge contributions to $u',d',n'$ are respectively

$$
6\mathrm{tr}(P^2)+4\mathrm{tr}(PB),\qquad
6\mathrm{tr}(B^2)+3\mathrm{tr}(PB)+\mathrm{tr}(CW),\qquad
6\mathrm{tr}(W^2)+4\mathrm{tr}(CW).
$$

Products of positive semidefinite matrices have trace between zero and the product of the traces. This gives the inequalities. The scalar system is cooperative on the nonnegative cone, since increasing a different coordinate can only increase a rate. First contact with a strictly perturbed upper solution, followed by a continuous limit, gives comparison up to the first singularity. Larger initial gauge coupling damps more throughout since $a(t)=a(0)/(1+3a(0)t)$.

The upper system is **attained** by $U,D,Z$ supported on the same single family. This subspace is invariant and its Frobenius and spectral norms agree. Consequently a single scalar trajectory decides the uniform weak-coupling test for a whole box of initial Frobenius norms. The zero trajectory for the matter fields gives a necessary condition on $x,y$ even if that flavor choice is phenomenologically inadmissible. The illustrative box used here is

$$
\mathcal B:\quad \|U\|_F\le0.60,\qquad \|D\|_F\le0.15,\qquad \|Z\|_F\le1.
$$

These are extra inputs. A1–A3 do not imply the box. A success applies to any flavor data inside it. A failure of the uniform test gives at least one counterexample in that box and need not exclude a particular three-family fit.

### If individual singular values are fixed

There is a refinement which avoids replacing full-rank spectra by rank one. Let $u_i,d_i,n_i$ be the three descending lists of squared singular values, with sums $u,d,n$. For each $k=1,2,3$,

$$
\begin{aligned}
D^+\sum_{i\le k}u_i&\le\sum_{i\le k}u_i(3u+n+24y/5-96a/5+6u_i+4d_i),\\
D^+\sum_{i\le k}d_i&\le\sum_{i\le k}d_i(4d+24y/5-84a/5+6d_i+3u_i+n_i),\\
D^+\sum_{i\le k}n_i&\le\sum_{i\le k}n_i(3u+n+24y/5-48a/5+6n_i+4d_i).
\end{aligned}
$$

Here $D^+$ is the upper right derivative. For instance, the first sum maximizes $\mathrm{tr}(\Pi P)$ over rank-$k$ orthogonal projectors. At degeneracy its upper derivative is bounded by the largest derivative with a maximizing projector held fixed, by compactness. Left and right cross terms use the weighted projectors $\Pi P$ and $U^\dagger\Pi U$ whose nonzero weights are the leading $u_i$. Taking their trace against a partner matrix gives at most the descending dot product. Indeed the squared overlaps of eigenbases form a doubly stochastic matrix, so each leading sum of partner diagonal entries is at most the corresponding eigenvalue sum. Summation by parts proves the bound.

All inequalities are equalities for diagonal, equally ordered initial matrices. That ordering persists since at any adjacent equality the larger-index rate cannot exceed the preceding one. This diagonal trajectory maximizes all prefix sums, $x$ and $y$ simultaneously over orientations. For a proof, every positive dot product above is increasing in the prefix orders of either nonnegative descending list by summation by parts, including a list paired with itself. On a bounded interval the excess of any such term is at most a constant times the largest positive prefix excess, by the same formula applied separately to the two factors. Include excesses in $x,y$ in this maximum. At an active maximum the negative gauge term cannot increase it. Its upper derivative is therefore bounded by a constant times the maximum itself, which starts at zero. This gives the comparison including ties. Only the simpler norm-box case is used for the numerical tables.

## 3. Analytic exclusions and a joint bound

Each of $X=x,y$ satisfies $X'\ge X(bX-ca)$, with $(b,c)=(63/5,30)$ or $(53/5,98/5)$. For $a_0=a(0)>0$ put

$$
E(t)=(1+3a_0t)^{-c/3},\qquad
I(t)=\int_0^t E(w)\,dw=\frac{1-(1+3a_0t)^{1-c/3}}{a_0(c-3)}.
$$

Since $(E/X)'\le-bE$, necessary conditions for finite continuation and for staying below $K=4\pi$ are respectively

$$
X(0)^{-1}> bI(T),\qquad
X(0)^{-1}> bI(t)+E(t)/K\quad (0\le t\le T).
$$

The first two tests for $h$ in the findings follow already at $t=0.03026$, using the most damping $a_0=0.75^2$ within that prior. The necessary upper bounds on $h$ are approximately 1.91239 for finiteness and 1.73839 for the weak cut. At $h=2$, $bI(0.02725)>1/4$ and $e^{8\pi^2\cdot0.02725}<8.6$. For the adjoint alone, $g_5=0.7$ and $M_V=8\times10^{15}$ GeV give the necessary $s<1.496$. A larger Yukawa contribution cannot cure any of these one-loop failures.

**Allowing the full A3 gauge range.** The endpoint condition is $a(T)<16\pi^2/103$. Thus $a_0<1/(103/(16\pi^2)-3T)$. The table takes an upper gauge bound and a lower time bound in each interval. The lower comparison uses zero matter. Its certified crossing times apply even if a singularity or a different weak-coupling failure intervenes earlier.

| Range covering $T$ | Upper $a_0$ used | Latest certified crossing by |
|---|---:|---:|
| [0.03026, 0.032] | 1.798 | 0.03014 |
| [0.032, 0.034] | 1.818 | 0.03055 |
| [0.034, 0.04308] | 1.912 | 0.03269 |

To reproduce the joint bound $h+0.2s\ge2.26$, note that $h\le2$ implies $s\ge1.30$. Divide $1.30\le s\le1.50$ into ten bins of width 0.02. In bin $i=0,\ldots,9$ evaluate at the lower pair $(1.30+0.02i,\,1.996-0.004i)$. These are componentwise lower bounds for the points in question. All thirty tests fail, and comparison extends them to the entire stated region.

**Why the gauge premise matters.** For $M_V=2.2\times10^{16}$ GeV, $s=0.1$, $h=2$ and $g_5=1.30$, the weak test succeeds even uniformly on $\mathcal B$, with $h(Q)<3.375$. Here A3 holds at the stipulated endpoint. With $g_5=1.235$ and zero matter Yukawas, $h(Q)<3.484$ and even the gauge species inequality holds at every scale. At the opposite corner $s=1.5,h=2$, $g_5=1.33$ and zero matter Yukawas, the weak test fails but the one-loop trajectory is finite, bounded by 4.586 in magnitude. These are tests of the local inputs and the A3 inequalities only. No claim is made that those large gauge couplings match the low-energy data.

## 4. Where is the one-loop boundary?

The table fixes $g_5=0.70$. Each pair $(l,r)$ brackets a **critical initial $h$**. Values $h\le l$ pass, $h\ge r$ fail the indicated test. The zero-matter columns give outer limits for any flavor data. The $\mathcal B$ columns test whether **all** data in the box pass. A failure there is witnessed by the aligned family. The scale in the header is $M_V$ in $10^{16}$ GeV.

| $s$ | 0.8, zero | 0.8, $\mathcal B$ | 2.2, zero | 2.2, $\mathcal B$ |
|---:|---:|---:|---:|---:|
| 0.10 | (1.525, 1.530) | (1.475, 1.480) | (1.715, 1.720) | (1.675, 1.680) |
| 0.70 | (1.490, 1.495) | (1.440, 1.445) | (1.685, 1.690) | (1.645, 1.650) |
| 1.00 | (1.440, 1.445) | (1.395, 1.400) | (1.645, 1.650) | (1.605, 1.610) |
| 1.20 | (1.385, 1.395) | (1.340, 1.350) | (1.605, 1.610) | (1.565, 1.575) |
| 1.40 | (1.170, 1.180) | (1.145, 1.155) | (1.545, 1.550) | (1.510, 1.515) |
| 1.50 | none in A2 | none in A2 | (1.500, 1.505) | (1.465, 1.470) |

The admissible set at fixed gauge and time is downward closed by comparison. It is also log-convex for either column type. For positive coordinates of the scalar comparison system, the rates of the logarithms are positive sums of exponentials of the other and own log coordinates plus a gauge term independent of them. A convex combination of two log trajectories is a supersolution by convexity. Zero matter coordinates may simply be omitted. Thus geometric interpolation of passing input pairs gives a continuous sufficient region between the rows. The bracket widths reflect numerical certification of the chosen ODE only.

A useful interior control is the full box $s,h\le1.25$, with $0.65\le g_5\le0.75$. The worst inputs for the positive rates are both upper endpoints, the norm bounds, $g_5=0.65$ and $T=0.04308$. The five running amplitudes $(s,h,\sqrt u,\sqrt d,\sqrt n)$ then stay below $(2.375,2.916,0.792,0.194,1.650)$. At the more specific $(s,h,g_5)=(0.7,1.1,0.7)$ the bounds are $(0.701,1.395,0.639,0.158,1.322)$. Using the unrounded enclosures,

$$
\max_i\frac{\|P_i\|_{\rm op}+2a C_i}{16\pi^2}<0.093
$$

there, without relying on gauge cancellation. The heavy-mass and VEV ratios to $M_V$ in these examples are at most $2/0.65$, well below $L/M_V$. This checks the stated A3 scale conditions independently of any low-energy fit.

## 5. Perturbative and matching limitations

### An explicit change of verdict at two loops

For a check of truncation sensitivity take only a single common matter family with $(|U_{33}|,|D_{33}|,|Z_{33}|)=(0.5,0.1,0.25)$ at $M_V$ and $g_5=0.7$. Keep all three families in the gauge sums. This is an invariant subspace of the two-loop renormalizable system. It provides a control trajectory, with no claim of arbitrary-flavor ordering at two loops.

Here is the derivation from [Martin and Vaughn, Eqs. (2.3), (2.7), (2.10)–(2.11)](https://arxiv.org/pdf/hep-ph/9311340#page=7). Let $p_{i,v}$ be a single vertex contribution to $P_i$ in the leg table. For vertex $v$ containing the leg $i$, denote the other legs with multiplicity by $j,k$. Put $\ell=1/(16\pi^2)$. Replace $G_i$ by $G_i+\ell G_i^{(2)}$, with

$$
G_i^{(2)}=\sum_v p_{i,v}\left[-P_j-P_k+2a(C_j+C_k-C_i)\right]
        +2a^2 C_i(2C_i-3).
$$

Indeed the inner Yukawa pair in the quartic tensor contraction reduces to $2P$ on the contracted leg. Symmetrizing the two available legs gives the first two terms. The same exchange in the gauge–Yukawa contraction gives the Casimir difference. For the gauge equation $\sum T_i C_i=236/5$ including inactive families. The Yukawa term is $-2\sum T_i P_i$ with nonzero contributions from just the active legs, so

$$
a'=a^2\left[-3+\ell\left(794a/5-42x-98y/5-12u-14d-2n\right)\right].
$$

All comparisons below use the same initial data at both orders, with $M_V$ in $10^{16}$ GeV.

| $M_V$ | $(s,h)$ | One-loop result | Two-loop result for aligned inputs |
|---:|---:|---|---|
| 1.0 | (0.7, 1.1) | passes | all amplitudes below 1.31 |
| 1.0 | (1.5, 1.1) | fails even at zero matter by $t=0.03664$ | all amplitudes below 2.79 |
| 2.2 | (0.1, 1.75) | fails for any flavor | all amplitudes below 2.96 |
| 2.2 | (0.1, 2.0) | fails finite continuation | $h$ crosses $\sqrt{4\pi}$ by $t=0.02570$ |

The first two two-loop enclosures run through the longer interval 0.04308. The differences are credible warnings about truncation. For example, at fixed $s=0.1,g_5=0.7$ and zero matter Yukawas, the local two-loop contribution divided by the one-loop contribution to $\beta_{\lambda_H}$ is about $-0.162$ at $h=2$ and $-0.497$ at $h=\sqrt{4\pi}$. Those are point evaluations. Near the cut, missing orders limit the physical interpretation.

### A two-loop interval that survives the flavor uncertainty

There are two stronger statements in the two-loop truncation. Assume $0.65\le g_5(M_V)\le0.75$ and the whole box $\mathcal B$, with arbitrary phases, ranks and orientations. **All $s,h\le1.20$ pass. All $h\ge1.95$ fail.** The middle region needs finer tests. These conclusions use the matrix form of [Martin and Vaughn, Eq. (2.11)](https://arxiv.org/pdf/hep-ph/9311340#page=7) and do not assume that the one-loop flavor ordering extends to two loops.

Work up to first failure. The gauge equation above applies to arbitrary flavor with $u,d,n$ interpreted as traces. We have $x,y<12.57$, $u,d,n<3(12.57)$ and $157<1/\ell<158$. Consequently $-15a^2\le a'<0$, so $a\le0.5625$, $a>0.33$ throughout and $a>0.35$ through $t=0.03026$.

Write $G_i^*=G_i+\ell G_i^{(2)}$. In the two-loop quartic Yukawa term the inner pair forms a positive semidefinite matrix $P$ inserted on a contracted leg with a minus sign. The gauge–Yukawa coefficient per positive term is $2a(C_j+C_k-C_i)\le10a$. The pure gauge term is $2a^2 C_i(2C_i-3)$. In Hermitian order this gives

$$
G_i^*\preceq1.04P_i-0.97(2aC_i)\mathbf 1 .
$$

**Survival.** The resulting squared-norm rates are bounded by §2's scalar comparison at time $1.04t$ with effective gauge square starting at 0.307 and decreasing by its one-loop rule. Indeed $1.04(0.307)<0.97(0.33)$. For $s=h=1.2$ and the upper norms, this comparison through 0.04481 bounds the five amplitudes by $(2.516,3.001,0.839,0.203,1.730)$. Thus no first failure is possible. The effective gauge here is only a comparison function.

**Failure.** Set $R=u+d+n$, $Y=3u+4d+n$, $p=21x/5$. For $t\le0.03026$ we first establish $R<14$ and $p<35$.

* On an $H$ or $\bar H$ leg the mixed vertex contribution, including its two-loop partner insertions, is at most $(24y/5)(1.04-5.8y/158)<35$ since the two partner $P$ values sum to at least $5.8y$. Use the general bound for the remaining contributions. Each matter squared-norm rate is at most its norm squared times $32+10.4R$, using $35-0.97(48/5)(0.35)<32$. Thus $R'\le R(32+10.4R)$.
* On the adjoint leg the exact two-loop correction is
  $-2p(p+y)-9.6y^2-yY+a(10p-0.4y)+70a^2$.
  Since $p<53$, the combined gauge terms in $G_\Sigma^*$ are at most $-2.2$. Completing the square in $y$ yields
  $G_\Sigma^*\le p(1-p/79)+(158/38.4)(1-p/79)^2-2.2\le14/3+0.54p$.
  Hence $p'\le p(14+1.62p)$.

The elementary comparison solution for $z'=z(b+cz)$ is $z_0e^{bt}/(1-cz_0(e^{bt}-1)/b)$. Starting at most at $1.3825,9.45$ respectively, the upper solutions stay below 13.686 and 34.112.

Now the exact two-loop contribution to $y'/y$, before the factor $\ell$, is

$$
\begin{aligned}
&-2p^2-11.6py-65.28y^2
+a(10p+95.6y)+87.28a^2\\
&\quad{}-5.8 yY+28.8a(u+d)-\mathcal Q,\\
\mathcal Q&=18\mathrm{tr}(P^2)+24\mathrm{tr}(B^2)+6\mathrm{tr}(W^2)
+24\mathrm{tr}(PB)+8\mathrm{tr}(CW)
\end{aligned}
$$

in the notation of §2. For instance the up vertex on $H$ contributes $-6\mathrm{tr}(P P_\Psi)$ from the two matter legs. The down and neutrino vertices contribute $-4\mathrm{tr}(B P_\Psi)-4\mathrm{tr}(C P_F^T)$ and $-\mathrm{tr}(W P_F^T)-5\mathrm{tr}(W^2)$. This yields $\mathcal Q\le6RY$ by the trace inequalities. The net matter contribution, including the one-loop $Y$, is nonnegative since $5.8(12.57)+6(14)<157$.

The remaining gauge terms, including $-19.6a$, decrease with $a$ for $p\le35,y\le12.57$. Use $a=0.5625$ to bound them below. Then for $3.8\le y\le12.57$,

$$
\frac{y'}{y}\ge f(y)=10.94y-10.86-0.416y^2+
35\min\left(0,1-\frac{70+11.6y-5.625}{157}\right).
$$

Here $-10.86$ bounds $-19.6a+87.28\ell a^2$ from below at that endpoint, and the minimum bounds $p[1-\ell(2p+11.6y-10a)]$. The concave function $f$ is positive on the interval. As $1.95^2>3.8$, time to failure is at most

$$
\sum_{j=380}^{1256}\frac{1}{j\min(f(j/100),f((j+1)/100))}
\le0.029874862<0.03026 .
$$

The sum overbounds the integral of $1/(yf(y))$ using the smaller endpoint value of $f$ on each bin, rounding each summand up to billionths. At $h=2$ the bound improves to 0.027854782. If another cut occurs earlier, the weak test has already failed.

### Starting scale

A2 states the full-theory inputs at $M_V$. Heavier fields need not have masses below that subtraction point in a mass-independent calculation. Moving the starting point without transforming those inputs can change the answer. As a stress test at $M_V=2.2\times10^{16}$ GeV and $(s,h,g_5)=(0.1,2,0.7)$ with zero matter Yukawas, reuse the same numbers at $M_{H_C}=(2/0.7)M_V$. The remaining running interval is below 0.017 and the one-loop amplitudes stay below 3.195. This specifies different boundary data. A consistent change of matching prescription would require explicit running and finite conversions across the split masses. The stress test illustrates why the running convention must accompany any proposed bound.

## 6. Arithmetic evidence

The scoped review uses SQUT-1 A1–A3 from the supplied text with SHA-256 `bdd20ac6e36a2cfa81d80254eb310f6418c56a3c1cc9f860a34e88e3a976ad3c`. The quantitative gates apply inside specified truncations. Their assumptions and the changes of verdict in §5 limit transfer to the full candidate.

**Contractions.** [U15_Transport.c](U15_Transport.c) uses the 20 off-diagonal matrix units and four traceless diagonals $(1,\ldots,1,-k,0,\ldots,0)$ of squared norm $k(k+1)$, $1\le k\le4$. In this orthogonal complexified basis the cubic entries before normalization are $\mathrm{tr}((E_i E_j+E_j E_i)E_k)$. The program divides by each contracted squared norm, clearing the common denominator by 7200. It checks the full Gram matrices, including off-diagonal zeros, the antisymmetric-pair vertices, the three Casimirs from the commutator, vector and exterior actions, and the resulting rates. The quadratic terms of §5 are evaluated on unit vectors and sums of pairs to recover every coefficient by polarization.

**One-loop enclosures.** For $X=(x,y,u,d,n)$ in the scalar systems write $X_i'=X_i[(B X)_i-c_i a]$ with $B$ nonnegative. Use intervals of width $\delta=10^{-5}$ and integer units of $1/(5\times10^6)$, rounding outward. The gauge is evaluated by its exact one-loop formula. Suppose $X_-$ and $X_+$ bound the initial state of a step.

1. For a lower bound throughout the step use $W_{-,i}=X_{-,i}(1-\delta c_i a_{\rm start})$, from positivity and $e^z\ge1+z$. For an upper bound use $W_+=X_+/(1-\delta r)$ with $r=\max_i (B X_+)_i$. Indeed $D^+\max_i(B X)_i\le(\max_i(B X)_i)^2$. Integrating gives the claimed growth factor.
2. Bound the rates by $p_-=B W_- - c a_{\rm start}$ and $p_+=B W_+ - c a_{\rm end}$. Advance the respective endpoint bounds componentwise by factors $1+\delta p_-$ and $1/(1-\delta p_+)$. The latter follows from $e^z\le1/(1-z)$ for $z<1$. For each component the larger of the starting and ending upper bounds covers the whole step.
3. For a pass, round the total duration up in steps and require all squared couplings below $4(3.14159)$. For a failure, require a lower bound at least $4(3.1416)$ before the duration rounded down. The finite-only control uses a separate squared ceiling 24. Scaled values stay below $25(5\times10^6)$ and all integer products fit signed 64-bit arithmetic.

**Independent host checks.** Run `python -IBO -X utf8 verify.py` from the review folder. The [verifier](verify.py) checks the time bounds with rational series for $\pi$ and logs, the scalar powers by integer comparisons, the contractions against representation counts and all one-loop enclosures with Python integers. For §5 it checks the comparison inequalities and time integral with rational arithmetic and builds the quadratic coefficients algebraically. An independent 58-component test of the matter-only cubic with complex, noncommuting generation data gives $\mathcal Q=8044$ by both direct contraction and the trace formula. The guest also checks the last time integral using integer arithmetic and repeats the uniform survival comparison with its derived rates. For the aligned examples the verifier integrates the two-loop equations on the host using integer interval arithmetic in units of $10^{-12}$, independent of the one-loop comparison ordering. At each step, pad the previous squared-coupling logarithmic rates by one unit in each direction and include zero. Use the exponential bounds above to form whole-step boxes, evaluate all monomials on those boxes and verify strict containment of the resulting rates within the proposed bounds. A first exit is impossible. The verified rates give new endpoint enclosures. The loop constant lies between $6332573977$ and $6332573978$ in these units.

The [serial record](logs/U15_Transport.serial) and [receipt](logs/U15_Transport.json) document a fresh offline PCP-OS x86-64 UEFI guest. It exited successfully and was reaped. The verifier matched 127 numeric records and rejected 1,068 mutations, including each reported field, the failure flag, the exit marker and the loaded executable hash. For each modified serial record the verifier recomputed its hash and payload before testing for rejection. The host supplies the build, emulator, receipts and verifier. Shared physical assumptions and common implementation errors are possible. The tests address altered records and arithmetic consistency within this trust boundary.
