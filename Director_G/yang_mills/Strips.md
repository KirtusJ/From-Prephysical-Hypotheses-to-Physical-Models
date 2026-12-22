# Improving the comparison scale using thin rectangular loops

Kirtus Justus · Scarlett Research · 22 December 2026

**Status.** This is the strongest proposed quantitative version and the last extension in this study. It uses the lemmas in [the mean action comparison](Entropy.md) and [the bounded probe](Slab.md). The estimates below give the changes needed to those proofs. They have less independent scrutiny than the earlier argument. None of the analytic limits have been formalized.

## 1. Rectangular reflection estimate

Use the dyadic periodic Wilson setup. Work at finite volume with minimum side at least $2n$. For distinct coordinate directions $i,j$ let $w(l)$ denote the expectation of the normalized real trace around a rectangle of width one in direction $i$ and length $l$ in direction $j$, with $w(0)=1$. A familiar source of such inequalities is [Bachas, *Convexity of the Quarkonium Potential*](https://www.slac.stanford.edu/pubs/slacpubs/3750/slac-pub-3814.pdf). We need the finite-length version.

Reflect in the $j=0$ site plane with the other fixed plane half a period away. Let $P_a$ run from the origin up $a$ sites in direction $j$, one step in direction $i$, then back $a$ sites parallel to $-j$. Regard $P_a$ as a unitary matrix product. Conditioning on the fixed planes, the two halves are independent reflected copies as in [the reflection argument](Wilson.md). Thus for $0\le a,b<L_j/2$ the matrix
$$
 w(a+b)=N^{-1}\mathbb E\operatorname{Re}\operatorname{tr}
 \big(P_a\,(\theta P_b)^\dagger\big)
$$
is positive semidefinite on real coefficients. It is the Gram matrix of the conditional means of the matrix entries in a real Hilbert space. Only the geometric path is reflected in $\theta P_b$. The adjoint reverses it. The two straight pieces meeting on the plane form the sides of the rectangle. Translation invariance identifies its expectation with $w(a+b)$.

The minor with indices $a-1,a+1$ gives $w(2a)^2\le w(2a-2)w(2a+2)$. By the triangle inequality on the two constituent squares and [the plaquette bound](Wilson.md), $1-w(2)\le C/\beta$. For large $\beta$ this starts a positive log-convex sequence, hence $w(2a)\ge w(2)^a$ for all required $2a\le n$. Thus $1-w(2a)\le Ca/\beta$. Attach one square for odd $l$ and use the squared triangle inequality. Uniformly for $1\le l\le n$,
$$
 \mathbb E\|U_{1\times l}-I\|^2=2(1-w(l))\le C l/\beta . \tag{1}
$$
The argument is valid in every coordinate direction and uses no infinite-volume rotational assumption.

## 2. The improved tree moments

Use the exact one-letter path algorithm of [§7](Entropy.md). Collect the swaps with each fixed later coordinate into a single move of the letter past a straight run. The difference of the products before and after that move, up to common left and right unitary factors, is precisely the difference of the two sides of a $1\times l$ strip. At most three moves suffice. Define $B_e=\sqrt\beta\|U_e^{\rm tree}-I\|$. By (1) and the triangle inequality in $L^2$,
$$
 \mathbb E B_e^2\le C n.
$$
We also have $\mathbb E\exp(c B_e^2/n^2)\le C$ for a fixed $c>0$. In fact $B_e$ is bounded by a sum of at most $3n$ untransported **norms** $\sqrt{2\beta D_P}$. Pad with zeros and use convexity of $x\mapsto\exp(c' x^2)$ and Proposition 1. No independence enters. In particular $\mathbb E B_e^8\le C n^8$. Split the fourth moment at $B_e^2=A n^2\log n$ with $A$ sufficiently large. Below this value use the second moment. Above it use Cauchy–Schwarz with the eighth moment and a tail probability at most $C n^{-6}$. Thus
$$
 \mathbb E B_e^4\le C n^3\log n . \tag{2}
$$
The chart coordinates on the good event satisfy $\|X_e\|\le C B_e$. The bad probability is at most $C n^4 e^{-c\beta/n^2}$ by the same tail estimate.

## 3. Larger tiles

Now take $n=2^{\lfloor(\log_2\beta)/4\rfloor}$ and $\eta=\sqrt{\log\beta/n}$. Retain the requirement that all dyadic sides are at least $2n$. In the notation of [the entropy argument](Entropy.md) put $R_P=V_P-(dX)_P$. On the good event $A$ write $B=\sum_{e\in P}B_e^2$ for this paragraph alone. Taylor's estimate gives $\|R_P\|\le C B/\sqrt\beta$, so
$$
 \mathbb E[1_A\|R_P\|^2]\le C n^3\log n/\beta\le C\eta^2 .
$$
For the action we need a better cross term than unweighted Cauchy–Schwarz. With $H=C_1\sqrt{\log n}$,
$$
 \mathbb E[\|V_P\| B]\le H\mathbb E B+
   \big(\mathbb E[\|V_P\|^2{\bf1}_{\|V_P\|>H}]\big)^{1/2}
   (\mathbb E B^2)^{1/2}
 \le C n\sqrt{\log n}.
$$
Indeed Proposition 1 gives an exponential tail in $\|V_P\|^2$ and (2) gives $\mathbb E B^2=O(n^3\log n)$. Choose $C_1$ large independently of the volume. The expected absolute action discrepancy per plaquette on $A$ is bounded by
$$
 C\left(\frac{n\sqrt{\log n}}{\sqrt\beta}+
 \frac{n^3\log n}{\beta}\right)\le C\frac{\log\beta}{n}.
$$
The chart log Jacobian per link is bounded in absolute mean by $C\sqrt{n/\beta}$. This proves the required $O(n^3\log\beta)$ total budget for the actual tile.

On the lower-bound side each additive edge in tree gauge is a signed sum over **distinct** plaquettes of the same strip moves. Distinctness follows from the different coordinate pairs for different runs and the distinct base positions along each run. The squared coefficient norm is at most $3n$. Since the Gaussian curl covariance is an orthogonal projection, the variance of each edge component is at most $3n$, also under the boundary penalty by covariance order. Thus the $L^4$ norm of each Gaussian edge is $O(\sqrt n)$. The nonlinear error on the chart has $L^2$ norm $O(n/\sqrt\beta)$, and the linear curl has bounded second moment. Use these in the Gaussian Jensen step with the same determinant penalty as before. The chart has probability at least $1-Cn^4 e^{-c\beta/n}$ under the penalized Gaussian. This proves the matching lower normalizer at the new $n$.

The entropy estimate is consequently unchanged, as is the total coupled squared cost $C n^3\log\beta$. The nonlinear squared term now uses $n^4\eta^2=n^3\log\beta$. For a path of length at most $4s$ in [the slab observable](Slab.md), even the crude $L^4$ edge estimate $C n/\sqrt\beta$ suffices, because $s\le n^{1/4}$ gives $s n/\sqrt\beta\le n^{-3/4}$. This last substitution is specific to these paths. It does not allow arbitrary length-$n$ paths with that crude estimate.

## 4. Consequences in the stated limit order

All of the following refer to the time limit at each finite spatial volume, then optionally a spatial moment limit.

* For the spatial plaquette, the Gaussian approximation error is $O(\beta^{-1/8}\sqrt{\log\beta})$ through separations $n/4$. The [Gamma and interval laws](Transfer.md) hold for $r\to\infty$ with $r=o(\beta^{1/64}(\log\beta)^{-1/16})$. The positive spectral edge seen by the plaquette is at most $O(\beta^{-1/64}(\log\beta)^{1/16})$ by the two-difference argument.
* For the [bounded gauge-invariant probe](Slab.md), the band estimate holds at $s=\lfloor a\eta^{-1/2}\rfloor$ with a sufficiently small fixed $a>0$. Thus the infimum of positive energies in the full gauge-invariant sector is bounded **above** in lattice units by $O(\beta^{-1/16}(\log\beta)^{1/4})$. In a moment limit this refers to the reconstructed sector containing the reflected probe. The probe is different from a single plaquette.

These implications are conditional on the preceding hand derivations surviving review. They allow the lattice gap to be far smaller, including the exponentially small scales relevant to a physical mass. Converting either upper estimate into physical units under logarithmic running gives a diverging bound. No continuum construction, asymptotic freedom theorem or positive lower bound on the physical mass has resulted.
