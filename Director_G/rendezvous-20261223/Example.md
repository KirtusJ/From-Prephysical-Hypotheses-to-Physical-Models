# An exact five-crossing example

Time is dimensionless. Use Pauli matrices with $\rho=(I+r\cdot\sigma)/2$. Set $z=e^{-t}$, $J=\operatorname{diag}(-3,-4,-6)$ and

$$
G=\begin{pmatrix}
1&-840/1679&-2800/12799\\
-840/1679&1&168/2479\\
-2800/12799&168/2479&1
\end{pmatrix}.
$$

Let $S^TS=G$, for example the upper Cholesky factor. The physical Bloch generator is $A=SJS^{-1}$. Use the two Bloch vectors

$$
r_\pm(0)=S(u\pm v)/2400,\quad
u=(2,48,1152)^T,\qquad v=(-900,-9303/4,81/2)^T.
$$

The steady state is $I/2$. The leading principal minors of $G$ exceed $0.71$ and those of $GJ+J^TG-\operatorname{tr}(J)G$ exceed $6$. The latter is $4S^T K S$ for the real Kossakowski matrix $K$ in the unnormalized Pauli convention. Thus $G$ and $K$ are positive definite. Both initial squared radii are below $0.95$. [Exact checks](checks/witness.py) use integer and rational arithmetic. [Lean](lean/Certificate.lean) also verifies strict positivity of the nontrivial leading minors, the physical radii, the scalar identity and six strict orders.

Write $D_\pm$ for trace distance to $I/2$. The signs of $D_+-D_-$ are the signs of

$$
D_+^2-D_-^2
=\frac{z^6}{2400^2}(6z+15)\prod_{j=1}^5(6z-j).
$$

Indeed, multiply the two squared radii by $2400^2$, subtract and remove $4z^6$. The resulting coefficients, in ascending order, are $(-1800,23940,-111636,226800,-181440,0,46656)$. Each root $z=j/6$ is simple. In increasing time the crossings are at $\log(6/5),\log(6/4),\log 2,\log 3,\log 6$. Both distances decrease.

## Independent propagation check

The [density-matrix calculation](checks/master.py) builds the $4\times4$ generator by applying the Pauli master equation to each matrix unit. It directly exponentiates this operator and obtains trace norms from eigenvalues of the two Hermitian differences. It shares the problem data with the algebraic calculation and does not use the factorization to propagate the states. The check evaluates twelve locations $z=j/12$ including the five predicted ties and $t=0$ at 85 decimal digits. The discrepancy tolerance of $10^{-55}$ leaves over 40 decimal orders below the smallest nonzero squared gap in the comparison.

| $z$ | $D_+$ | $D_-$ | Signed difference |
|---|---:|---:|---:|
| 11/12 | 0.330211135 | 0.330116702 | $+9.44327\,10^{-5}$ |
| 9/12  | 0.139633628 | 0.139640707 | $-7.07926\,10^{-6}$ |
| 7/12  | 0.050382172 | 0.050380406 | $+1.76609\,10^{-6}$ |
| 5/12  | 0.014174167 | 0.014174955 | $-7.88626\,10^{-7}$ |
| 3/12  | 0.002573949 | 0.002573503 | $+4.45809\,10^{-7}$ |
| 1/12  | 0.000098842 | 0.000098977 | $-1.34535\,10^{-7}$ |

The largest absolute error in the squared difference relative to the exact formula was below $8\times10^{-87}$ in one run. This is a numerical cross-check. The rational calculation establishes the identities. The six fixed probes are a demonstration, with no optimization over probe times. If each of the two distances at a given probe is independently uncertain by at most $\eta$ in absolute error, a gap exceeding $2\eta$ suffices to fix its sign. Actual count noise, preparation errors and timing errors require a measurement model.

## Adverse controls

* Replacing the second vector by the negative of the first gives identically equal distances despite distinct states.
* Keeping $G$ and changing the rates to $(1,2,4)$ gives a strictly stable linear flow. Its proposed dissipator has a negative direction and cannot generate qubit dynamics of the stated kind.
* A symmetric matrix with unit diagonal and an off-diagonal entry of 2 fails the Gram test. Neither the existence of real decay rates nor the scalar polynomial identity checks this premise.
