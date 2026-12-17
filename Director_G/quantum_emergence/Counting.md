# A counting lemma for pooled increments

E1. Written proof. Arbitrary nonnegative scores are allowed, with no regularity, growth or dimension bound. The auxiliary counting probabilities below are mathematical weights on finite sets. They have no status as probabilities of physical outcomes.

## Statement

Let $A$ be a commutative additive monoid. Let $f:A\to[0,\infty)$ be finite with $f(0)=0$. Fix finitely many $z_i\in A$ with $p_i>0$, $\sum p_i=1$. Write $T_i f(x)=f(x+z_i)$, $P=\sum p_iT_i$, $D_i=T_i-I$. Suppose

$$
 Pf=f+C
$$

for a constant $C$ independent of $x$. Assume **either** of the following.

1. **One return.** $p_i=m_i/k$ with $m_i$ positive integers and $k=\sum m_i$. In every context $f(x+\sum m_i z_i)=f(x)$.
2. **A second scale.** $\sum p_i T_i^2 f=f+C_2$ for a constant $C_2$. Here the $p_i$ may be irrational. The scale uses two copies of the **same** label.

Then $D_i D_j D_l f=0$ for every triple, repetitions allowed, in every context. If the $z_i$ generate $A$, the same holds for any three increments. Hence

$$
 f(x)=l(x)+b(x,x),
 \qquad b(x,y)=\tfrac12\big(f(x+y)-f(x)-f(y)\big),
$$

with $l$ additive and $b$ symmetric biadditive. For general monoids $b(x,x)\ge0$ for every $x$ by scaling. In fact $b$ induces a positive semidefinite form on the group of differences when the stated list generates $A$. See the last step. No claim of nonnegative $l$ is made.

## 1. A finite-sampling identity

Fix $x$. Make $N$ independent draws with probabilities $p_i$. Let $K_i$ be the counts, $Z_i=K_i/(Np_i)$ and $F=f(x+\sum K_i z_i)$. In particular $\mathbb EF=f(x)+NC$. For each **fixed** real polynomial $W$,

$$
 \mathbb E[W(Z)F]
 = NC\,\mathbb E W(Z)+ W(T)f(x) - C\sum_i\partial_i W(\mathbf 1)+O(N^{-1}).
$$

Here $W(T)$ is a polynomial in commuting translations including the identity. The constant may depend on $x$, $f$, the finite list and the polynomial. No bound at a growing sequence of translated points is needed.

It suffices to prove the assertion for a monomial with an ordered list of $s$ factors. Expand each $Z_i$ as the average of $N$ indicators of label $i$ divided by $p_i$. Treat the positions chosen for the factors as a separate uniform sample **with** replacement. On distinct positions, taking expectation of the product times $F-NC$ gives exactly

$$
 T_{i_1}\cdots T_{i_s} f(x)-sC,
$$

since the other $N-s$ draws contribute $P^{N-s}f=f+(N-s)C$. A collision requiring different labels contributes zero. A compatible collision with $h<s$ distinct positions gives the corresponding $h$-term expression times a product of fixed reciprocal probabilities from the repeated positions. There are finitely many patterns, all bounded independently of $N$ after this centering. The fraction of tuples with a collision is at most $\binom{s}{2}/N$. This proves the identity, including the constant monomial.

For any fixed monomial of degree $a$ in $Z_i-1$, its mean is $O(N^{-\lceil a/2\rceil})$. Expand in centered indicators. A term vanishes if any position occurs once. At most $\lfloor a/2\rfloor$ distinct positions can contribute. In particular degree two costs $O(1/N)$ and every degree at least three costs $O(1/N^2)$.

## 2. Nonnegativity and the return

In case 1 take

$$
 R(t)=\left(\sum_i p_i t_i\right)^k-\prod_i t_i^{m_i}.
$$

Then $R(T)f=kC$ and $R(T)^2 f=0$. In case 2 take $R(t)=\sum_i p_i(t_i-1)^2$. Now $R(T)f=C_2-2C$ and again $R(T)^2 f=0$. In both cases $R(\mathbf1)=0$ and its first derivatives vanish there. For case 1 with $k=1$, the return makes $D_1 f=0$ directly.

Both polynomials dominate a positive constant times $V(t)=\sum p_i(t_i-1)^2$ where $t_i\ge0$ and $\sum p_i t_i=1$. For case 1 let $a=\sum p_i\sqrt{t_i}$ and $L=\max_i 1/p_i$. The weighted arithmetic-geometric mean inequality gives $\prod t_i^{m_i}\le a^{2k}\le a^2$, so $R(t)\ge1-a^2=\mathrm{Var}_p(\sqrt t)$. Since $|t_i-t_j|\le2\sqrt L\,|\sqrt{t_i}-\sqrt{t_j}|$, the pairwise formula for variance gives $V(t)\le4L R(t)$.

Apply the sampling identity to $R$ and $R^2$. The centered expansion of the first starts in degree two, of the second in degree four. This yields

$$
 0\le\mathbb E[R(Z)F]=O(1),
 \qquad 0\le\mathbb E[R(Z)^2 F]=O(N^{-1}).
$$

Use Cauchy–Schwarz for the **nonnegative** weight $F$ to see that $\mathbb E[R(Z)^{3/2} F]=O(N^{-1/2})$. Every absolute triple product of $Z_i-1$ is bounded by a fixed multiple of $R(Z)^{3/2}$. The identity for the signed triple product now gives $D_iD_jD_l f(x)=0$ on taking the limit.

## 3. Extension and signs

If the list generates $A$, the identity $\Delta_{a+b}=T_a\Delta_b+\Delta_a$ extends the result. Thus the second difference is independent of context, which gives the stated decomposition by direct expansion. A symmetric biadditive form always extends to formal differences. To check its sign on differences, form the real matrix $B_{ij}=b(z_i,z_j)$. Its quadratic form is nonnegative on the nonnegative orthant by scaling integral inputs and taking rational limits. The identity $Pf-f=C$ now implies $Bp=0$ by comparing at zero and at each $z_i$. For each real vector $v$, $v+tp$ enters the orthant for large $t$, with the same quadratic value. Thus $B$ is positive semidefinite on all real coefficient vectors. This does not require choosing an inverse in $A$.

If $A$ has more generators, the local third-difference conclusion still holds for this list. In case 2 one can pool finitely many valid lists with any positive mixing weights to include any chosen finite collection of labels. In case 1 concatenate the returning batches, keeping their counts. The combined batch is neutral and has a constant mean increment.

## 4. Countertests

* On $\mathbb N^2$ take equal weights on the two basis increments and $f(a,b)=(3/2)^a(1/2)^b-1+a+b$. It is nonnegative with $C=1$. The second scale fails and no positive batch is neutral. The third difference along the first axis at zero is $1/8$. A single drift equation alone fails.
* On $\mathbb Z$ with equally weighted $+1,-1$, $f(j)=j(j-1)$ satisfies both alternatives. Its additive part is $-j$.
* For the three-mark case, the signed cubic in [Cost](Cost.md) obeys every pooled identity, including all integer scales. It violates global nonnegativity. A bounded test can miss this failure.

A harmonic-function route suggested by Gemini 4 Neon would require estimates for a centered **directed** walk. [Lawler and Limic, §6.3](https://www.math.uchicago.edu/~lawler/srwbook.pdf#page=127) restrict the relevant displayed theorems to symmetric walks. Their discussion of extensions is useful, but invoking Theorems 6.3.8–9 as stated would leave a gap. The elementary proof above needs neither symmetry nor such an estimate.
