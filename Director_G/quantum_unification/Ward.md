# Local energy densities for scalar fields with Gaussian fourth moments

[Research study Q15.C, 41 pages](output/pdf/Q15C%20-%20Local%20energy%20densities%20for%20scalar%20fields%20with%20Gaussian%20fourth%20moments.pdf) · [Source](Ward.tex) · [Assumptions](math/wrdscalar.tex) · [Scope](math/wrdscope.tex)

## The physical question

For a vacuum of ordinary massless scalar fields, the stress tensor generates translations. A centered Gaussian tensor field can reproduce the *entire* vacuum two-point function of that stress tensor, including its conservation identities. The symmetrized noise and retarded commutator then agree. Does the Gaussian theory also have regular local energy that generates translations of these observables?

The answer is negative, already on the scalar trace. The proof allows an arbitrary density in a larger theory. The genuine source avoids the obstruction through its higher correlations. [Section 18](math/wrdgravity.tex) distinguishes this comparison from changing the massive exchanges in [Q15.B](Spectral.md).

## Criterion and assumptions

The scalar has a positive Hilbert space, a tempered mass measure and Gaussian fourth moments in Minkowski spacetime of dimension four. The [translation identity](math/wrdcharge.tex) is imposed between two scalar insertions. The separation of the charge time from the first insertion must be less than $T$. There is no time restriction on the second. The density must be relatively local, have the stated tempered matrix elements and give ordinary Hilbert vectors after smearing. Singular quadratic forms, such as the construction discussed by [Dütsch and Rehren](https://arxiv.org/abs/math-ph/0209035), have a different domain.

Let $P_T$ project in mass space onto the closure of the cosine transforms of smooth tests supported in $(-T,T)$. Define

$$
N_T(M)=\|1_{m\le M}P_T\|_{\mathrm{HS}}^2 .
$$

Polynomial growth of this trace in the mass cutoff $M$ is necessary. For a generalized free scalar it also suffices, by an explicit [quadratic construction](math/wrdkernel.tex).

* At all times the criterion counts distinct masses, regardless of their weights. The spectrum must be discrete with a polynomial bound on this count.
* For fixed finite $T$ and $P_T\ne I$, [the trace is asymptotic to $TM/\pi$](math/wrddichotomy.tex) as $M$ increases. If $P_T=I$, the trace is the same count as at unrestricted times.
* [A mass ladder with an added band](math/wrdsequence.tex) illustrates why the endpoint needs a separate test. At unit spacing, duration $\pi$ is possible exactly when the weights eventually have a power lower bound. Removing the masses $1,2,4,8,\ldots$ from a unit-weight ladder can leave all shorter durations possible.

A finite-duration density can depend on $T$. The same density with a [conservation law and relatively local currents](math/wrdduration.tex) would generate translations for all separations. Positivity of an integrated finite-duration Hamiltonian is not established.

## Vacuum fluctuations and spectral information

With an absolutely continuous component, some fixed test of the energy density has variance at least proportional to $T$ for large $T$. Under the [power lower bound](math/wrdasymptotics.tex) the construction attains this order. In a separate limit, add a high-mass tail of weight $\varepsilon$ to a bounded continuum. At fixed duration, the [trace in the original band](math/wrdweak.tex) grows as $J/(4\log J)$ with $J=\log(1/\varepsilon)$, under the stated density assumptions. The variance cost has the same order.

For the scalar observable in [the gravitational comparison](math/wrdgravity.tex), bounded support and a power tail can give opposite answers about the existence of a regular density at any fixed positive duration. The spectra can match to all orders at low momentum, on three nonnegative moments and on any prescribed finite family of the indicated localized two-point and retarded tests. The second spectrum depends on the family. This is a statement about incomplete information from measurements of a linear model on a fixed spacetime. It does not determine a gravitational energy observable or a nonlinear completion.

## Verification

The [eight Lean modules](math/wrdcomputation.tex) cover fifty selected declarations, including the weighted Bessel estimate and conditional sampling bounds. The analytic proofs of locality, continuation, the domain of the constructed density and the infinite-dimensional estimates require separate review.

The [guest source](guest/Q15C_Transfer.c) and [host comparison](guest/check_transfer.py) use different representations of finite projections and ordered correlations. The [continuous-band check](checks/concentration.py) bounds Taylor remainders and encloses eigenvalues by rational arithmetic. The [table validator](checks/ward_table.py) also checks two different meanings of concentration. At tail weight $10^{-8}$ in the example, three orthogonal unit tests can each place at least 90% of their squared norm in the band. Only two dimensions can satisfy that inequality for every unit vector in the span. See the [replay instructions](README.md).
