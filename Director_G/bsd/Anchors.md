# Arithmetic consistency checks and the information they omit

## Quadratic extension and regulator normalization

For a quadratic extension $K/\mathbb Q$ with involution $\sigma$ identify a quadratic twist $E^d$ with $E$ over $K$. The rational group of the twist maps to the anti-invariant subgroup. On the free quotient of $E(K)$ the sum of these two rational groups has finite index $I$ and contains twice the free quotient. Indeed $2P=(P+\sigma P)+(P-\sigma P)$. Their intersection is torsion before passage to the quotient. Thus $I$ is a power of two, including one.

Use the absolute canonical height over the rationals and the field-normalized height over $K$, equal to twice the absolute height. The invariant and anti-invariant groups are orthogonal by Galois invariance. With $r,r_d$ their respective ranks the regulator formula in this convention is
$$
 R_{E/K}=2^{r+r_d}R_{E/\mathbb Q} R_{E^d/\mathbb Q}/I^2 .
$$
Using the absolute height everywhere removes the power of two. Taking the determinant on an arbitrary list of generators without the index correction can insert a spurious square. The corresponding product of the two analytic leading **Taylor coefficients** has no binomial coefficient. The product rule for **derivatives** has one. See the [height conventions](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf) and [Dokchitser and Dokchitser on BSD quotients and formal relations](https://arxiv.org/abs/math/0610290).

## A formal assignment that survives low-rank calibration

Fix $E_0=234446.a1$. Its point rank four is established by [descent](Arithmetic.md). For an abelian variety $A$ over a number field $F$ let $d(A/F)$ count the copies of $E_0$ in the rational isogeny decomposition of the restriction of scalars of $A$ from $F$ to $\mathbb Q$. Equivalently it is the dimension of $\operatorname{Hom}^0_{\mathbb Q}(E_0,\operatorname{Res}_{F/\mathbb Q} A)$ as a right vector space over $\operatorname{End}^0_{\mathbb Q}(E_0)$. Here the superscript means rationalized morphisms. This uses [semisimplicity up to isogeny](https://websites.umich.edu/asnowden/teaching/2013/679/L04.html).

Write $r(A/F)$ for the point rank. Since the rational points of the restriction are the $F$-points, $r=4d+s$ for some nonnegative integer $s$. Compare the two assignments
$$
 m_0=r,\qquad m_1=r-2d=2d+s.
$$

Both are nonnegative, additive for products, invariant under isogeny and compatible with transitivity of restriction of scalars. They satisfy any relation here obtained by an actual isogeny of products of restrictions. Both preserve parity relative to $r$. Both agree with $r$ if either $r$ or the assigned order is at most one, over every number field considered. Multiplying a formally assigned multiplicative leading coefficient by a fixed positive number to the power $d$ gives a similar ambiguity for homogeneous product comparisons.

But $m_1(E_0/\mathbb Q)=2$, in place of four. Even the condition that $r\le2$ implies agreement would miss this discrepancy. The reverse condition that assigned order at most two implies agreement would catch it. This is an algebraic control on **specified formal rules** only. It assigns no Euler factors, functions, periods or height measures. It supplies no obstruction to a theorem that actually uses them. In particular a conclusion about every possible descent or Euler-system method would be unwarranted.
