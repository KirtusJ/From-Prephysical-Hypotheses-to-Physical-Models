# Strengthened zero-field trace-class counterexample

## Finding and scope

The infinite-dimensional extension suggested in v2 Limitation 1 cannot follow from `Tr exp(−βH0) < ∞` at a single field value. This remains false when the port has finite zero-field Gibbs moments through fourth order and every coupled excited transition has the same positive gap. The construction below strengthens the separate earlier note; it does not replace or alter it.

This is a hand-checked analytic construction, not a Lean theorem or a numerical certificate. Its parameter δ is chosen by an existence argument. The v2 Section 6 theorem is explicitly finite dimensional and is **not** refuted by this example.

The reviewed manuscript is the supplied 17-page v2 PDF, SHA-256 `f39486349ee617553a702337a12f11ae0c7f206f26fae584f40a29c1d4114641`. The governing parent ACR is `ACR-STATIC-RESPONSE-20261211-P`, revision 2, contract SHA-256 `70a95d71c982210599188cc775dda2124a03c932ee042d83df2a8bc610276118`.

## 1. A nondegenerate, gapped model with a fixed coupled tail gap

Use β=1 and the Hilbert space

\[
\mathcal H=\mathbb C^2\oplus\bigoplus_{n=0}^{\infty}\mathbb C^2.
\]

For the initial finite block set

\[
H_* = \begin{pmatrix}0&0\\0&1\end{pmatrix},\qquad
Q_* = \begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]

For n≥0 define

\[
a_n=\log(n+4)+6\log\log(n+4).
\]

The sequence is strictly increasing, tends to infinity, and has a₀>1. Choose a single number

\[
\delta\in(0,1/2)\setminus
\{a_m-a_n:m,n\geq0\}.
\]

Such a number exists because the excluded set is countable and the interval is uncountable. No particular decimal, algebraic, or computably certified value of δ is asserted here. The tail blocks are

\[
H_n=\begin{pmatrix}a_n&0\\0&a_n+\delta\end{pmatrix},\qquad
Q_n=a_n\begin{pmatrix}0&1\\1&0\end{pmatrix},
\]

and H₀ and Q are their orthogonal direct sums with the finite blocks.

The exclusion in the choice of δ prevents every cross-pair equality aₘ=aₙ+δ; within each sequence strict increase prevents repeated levels. No tail level can equal 0 or 1. Thus H₀ has a unique ground state at 0, full ground gap 1, and a nondegenerate pure-point spectrum with compact resolvent. Every energy eigenstate has zero Q expectation, so the manuscript's zero-Curie condition holds without a degenerate-basis ambiguity. The only nonzero matrix elements of Q connect either the initial gap-1 pair or a tail gap-δ pair. The ground port is nonzero and its zero-temperature linear susceptibility is 2.

The full spectrum can have small gaps between **uncoupled** levels from different pairs. The claim here is a fixed gap for every **coupled tail transition**, not a lower bound on all spacings in the entire excited spectrum.

## 2. Operator domains are controlled

Define the self-adjoint direct-sum operators on their natural domains. On each tail block |Qₙ|=aₙI, so

\[
\|Q\psi\|\leq\|(H_0+I)\psi\|\qquad(\psi\in D(H_0)).
\]

In particular Q is H₀-bounded. The families H(E)=H₀−EQ have the common domain D(H₀) for |E|<1. This can also be seen directly from the block eigenvalues and equivalence of their growth to aₙ; each two-by-two block is self-adjoint and the direct sum remains self-adjoint on that domain. For fixed |E|<1, the tail eigenvalues lie between (1−|E|)aₙ and (1+|E|)aₙ+δ. They tend to infinity. Consequently the failure below is not caused by loss of self-adjointness or by an energy spectrum becoming unbounded below at arbitrarily small fields.

The finite block has eigenvalues (1±√(1+4E²))/2. Its lower branch remains the unique ground state near zero and is analytic. Thus the example also has a well-behaved local ground-state branch.

## 3. Zero-field Gibbs trace and four port moments are finite

At zero field,

\[
e^{-a_n}=\frac{1}{(n+4)[\log(n+4)]^6},
\qquad
Z_0=1+e^{-1}+(1+e^{-\delta})\sum_{n\geq0}e^{-a_n}<\infty.
\]

For any integer k with 0≤k≤4,

\[
\operatorname{Tr}(|Q|^ke^{-H_0})
=1+e^{-1}+(1+e^{-\delta})\sum_{n\geq0}a_n^ke^{-a_n}<\infty.
\]

Indeed aₙ/log(n+4)→1, and the summand is asymptotic to

\[
\frac{1}{(n+4)[\log(n+4)]^{6-k}}.
\]

The logarithmic exponent is at least 2 for k≤4, so the series converges. Here |Q| commutes with H₀ block by block; there is no noncommuting-product ambiguity in these positive traces.

## 4. Every fixed spectral moment Mℓ is finite

With normalized zero-field Gibbs weights, let the positive-frequency moments have the manuscript's form

\[
M_\ell=\sum_{E_j>E_i}
\frac{(p_i-p_j)|Q_{ij}|^2}{(E_j-E_i)^\ell}.
\]

All nonzero terms are the designated two-state pairs. Hence for every fixed positive integer ℓ,

\[
M_\ell=
\frac{1}{Z_0}\left[
1-e^{-1}+\frac{1-e^{-\delta}}{\delta^\ell}
\sum_{n\geq0}a_n^2e^{-a_n}\right],
\qquad 0<M_\ell<\infty.
\]

This is exact, and includes the M₁ and M₂ normalization used in the curvature ratio. It avoids divergent inverse moments arising from shrinking **coupled** excited gaps. The weighted absolute sums of the individual second- and fourth-order eigenvalue coefficients are also finite: those coefficients grow only as aₙ²/δ and aₙ⁴/δ³, respectively. The weighted square of the second-order coefficients is finite for the same fourth-moment reason.

These finite sums do not justify interchanging derivatives and an infinite Gibbs trace when the Gibbs trace has no finite neighborhood.

## 5. The partition function diverges at every nonzero small field

The exact lower tail eigenvalue is

\[
\lambda_{n,-}(E)=a_n+\frac\delta2
-\sqrt{\frac{\delta^2}{4}+E^2a_n^2}
\leq(1-|E|)a_n+\frac\delta2.
\]

For any 0<|E|<1/2 this yields

\[
\begin{aligned}
Z(E)&\geq\sum_{n\geq0}e^{-\lambda_{n,-}(E)}\\
&\geq e^{-\delta/2}\sum_{n\geq0}e^{-(1-|E|)a_n}\\
&=e^{-\delta/2}\sum_{n\geq0}
\frac{1}{(n+4)^{1-|E|}[\log(n+4)]^{6(1-|E|)}}
=\infty.
\end{aligned}
\]

For completeness, if e=|E|>0, then eventually [log m]^{6(1−e)}≤m^{e/2}; the final summand is at least m^{−(1−e/2)}. That power series diverges because its exponent is below 1.

Therefore a normalized Gibbs state and finite thermal free energy exist at E=0 but not at any sufficiently small nonzero E. The usual local thermal susceptibility and its curvature cannot be defined by differentiating that absent real-valued free energy on a neighborhood of zero.

## Consequence for the manuscript repair

The appropriate repair remains a scope statement: keep the finite-dimensional theorem, or supply genuine neighborhood trace/regularity hypotheses sufficient for the claimed differentiations. Trace class at one field value, four finite zero-field port moments, finite M₁ and M₂, and fixed coupled tail gaps do not by themselves supply those hypotheses. This construction does not propose a minimal sufficient replacement theorem, claim numerical certification of δ, or establish a Lean bridge for unbounded operators.
