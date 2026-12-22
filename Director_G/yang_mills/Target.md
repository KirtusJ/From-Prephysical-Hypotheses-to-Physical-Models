# A fixed-window spectral problem

**Opening formulation, 22 December 2026.** This is a subordinate mathematical question in the [Yang–Mills study](README.md). It keeps the allowed observations explicit. It does not assert that general spectral measures are Yang–Mills measures.

Fix physical time $T>0$, energy threshold $\Delta>0$, and $0<a\le b<\Delta$. Let $C_\mu(t)=\int_{[0,\infty)}e^{-Et}\,d\mu(E)$ for probability measures. Define $W(\epsilon)$ as the supremum of $\mu([a,b])$ over $\mu,\nu$ with $\nu((0,\Delta))=0$ and
$$
 \sup_{0\le t\le T}|C_\mu(t)-C_\nu(t)|\le\epsilon .
$$
The alternative and comparison may have different vacuum weights. The measures may vary with the error. This is a deterministic worst case over a specified class, with no sampling distribution.

## Candidate to try to disprove

Writing $L=\log(1/\epsilon)$, the proposed sharp leading term is
$$
 -\log W(\epsilon) = 2\sqrt{2T(\Delta-b)L/\pi}+O(\log L).
$$

The proposed upper estimate uses finitely many times $t_j=U\,\mathrm{sech}((j-1/2)h)$ with $h=\pi^2/(2L)$ and $U$ just below $T$. Apply residues of $\prod_j(z+t_j)/(z-t_j)$ to a short time difference of the correlator. The difference removes an unknown zero-energy atom. The challenge is to keep the response bounded on the high-energy half-line while amplifying the entire target interval and controlling measurement error.

The proposed lower example interpolates $\exp((\Delta-b)z)$ by rational functions with matching nodes and poles $-t_j$. Shift the time argument into the right half-plane. A signed inverse Laplace measure must have controlled variation. Both final measures must be positive with mass one, agree to the specified precision at **all** times in the interval, and have the required supports. Pointwise interpolation at a finite grid would be insufficient.

## Acceptance tests

1. Track both constants in the leading exponent, the time shift, compensation at zero time and normalization. Check that no energy cutoff independent of $\epsilon$ has been assumed.
2. Recompute exact small cases and check adverse controls for omitted vacuum subtraction, missed spectral sectors and erroneous time units.
3. Test whether the conclusion extends to positive transfer systems. Record the distinction between this class and a local four-dimensional gauge field.
4. Compare with prior work on extrapolation of completely monotone functions, Euclidean correlators, and transfer-matrix bounds. No claim of priority.
5. Return to the dynamical question. Can the required approximation be obtained for the Wilson theory without assuming the gap? Does any nontrivial positive-energy signal survive?

**Opening disposition.** Unresolved pending a derivation and adverse review.
