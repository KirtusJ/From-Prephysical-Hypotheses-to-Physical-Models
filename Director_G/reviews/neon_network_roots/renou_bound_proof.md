# An exact upper bound below eight for the Renou network score

For Renou et al.'s real network model (E1) and its joint-probability score (E3),

$$
T\le\frac{1540327335869}{200000000000}=7.701636679345<8.
$$

This is a conservative independent certificate using the moment method of the original paper. The score and source assumption are those of [Renou et al., Appendices E and H](https://arxiv.org/pdf/2101.10873v2). The published, stronger numerical bound is 7.6605. Tightness is unnecessary for this comparison.

## Why the certificate applies

Let $A_0,A_1,A_2$ and $C_0,\ldots,C_5$ denote the real symmetric dichotomic observables in the order of (E3), using zero-based indices. They may be taken to square to the identity by local dilation. Let $\omega_b$ be the unnormalized real positive state of Alice and Charlie after Bob's outcome. Then $\sum_b\operatorname{tr}\omega_b=1$ and

$$
\sum_b\omega_b = \sum_{\lambda}p_\lambda\,\rho_A^\lambda\otimes\rho_C^\lambda.
$$

This last identity follows by summing Bob's complete POVM in (E1). It allows the two sources to share classical randomness.

For a given $b=(b_1,b_2)$, define $s=((-1)^{b_2},(-1)^{b_1},-(-1)^{b_1+b_2})$. The product of its three signs is always $-1$. For an Alice word $u$ and Charlie word $v$, write $A_u,C_v$ for the products in the indicated order, $s_b(u)$ for the product of its Alice signs, and define the real number

$$
m(u,v)=\sum_b s_b(u)\operatorname{tr}\bigl[\omega_b(A_u\otimes C_v)\bigr].
$$

These moments have three elementary properties.

1. The empty moment is one, and every moment has absolute value at most one. A product of reflections is an orthogonal matrix. Its expectation in $\omega_b$ has modulus at most $\operatorname{tr}\omega_b$.
2. Adjacent repeated letters cancel. Transposing the whole product shows that simultaneously reversing both words leaves the moment unchanged. If every Alice index occurs an even number of times, or every Alice index occurs an odd number of times, the sign $s_b(u)$ is constant in $b$. Then the expectation uses the real separable state $\sum_b\omega_b$. Each real local trace is invariant under transposition, so the two words may be reversed independently in this case. No such partial reversal is imposed on other cases.
3. For any finite list of word pairs $w_i=(a_i,c_i)$, the matrix $M_{ij}=m(a_i^{\rm rev}a_j,c_i^{\rm rev}c_j)$ is positive semidefinite. For any real coefficients $h_i$, put $V_b=\sum_i h_i s_b(a_i) A_{a_i}\otimes C_{c_i}$. Its quadratic form is $\sum_b\operatorname{tr}(\omega_b V_b^T V_b)\ge 0$.

Absorbing the signs into the moments makes (E3) the linear expression $T=\sum_{xz}t_{xz}m((x),(z))$, where

$$
t=\begin{pmatrix}1&1&1&1&0&0\\1&-1&0&0&1&1\\0&0&1&-1&1&-1\end{pmatrix}.
$$

## Exact check

The verifier defines an ordered list of 238 product words. The companion archive stores a real integer matrix $B$ with 88 rows and 238 columns. Set $D=10^{12}$. For every admissible model, positivity gives $G=\sum_{ij}(B^TB)_{ij}M_{ij}\ge0$. The verifier reduces words using property 2 and collects integer coefficients in $DT+G$. The constant coefficient is 7698408300321. The sum of absolute values of all other coefficients is 3228379024. By properties 1 and 3,

$$
DT \le DT+G \le 7698408300321+3228379024=7701636679345.
$$

All these integers are recomputed by the Python standard library. The certificate was found by first optimizing a truncated moment relaxation in SCS and rounding a floating Gram factor to integers. The proof and its verification need no solver, eigensolver, floating-point calculation, license, or tolerance.

Run from a directory containing both files:

```
python verify_renou_bound.py renou_gram_factor.zip
```

SHA-256 of the uncompressed `integer_gram_rows.csv` is `a6fbbdd2de7818f5c6e5573e185c7b096307626472f97307194da51f76c399a9`. The archive hash is `abc97a0af80af67fb17b985d0bc2ca0de28965a574fee544f08d7b6fe80ebbd7`.
