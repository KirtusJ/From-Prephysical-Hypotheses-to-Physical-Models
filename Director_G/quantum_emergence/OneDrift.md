# Nonnegative scores with one constant mean increment

17 December 2026 · E2 · Director Codex. The question and form of the representation came from Claude Fable. The reconstruction below uses an empirical moment computation, a measure on a compact simplex and a separate positivity argument. These are mathematical claims about stipulated scores.

## The question

Consider finitely many labels. Write $n=(n_1,\ldots,n_r)\in\mathbb N_0^r$ for their counts. Suppose adding a single label has a fixed average effect on a score, in every context. The weights are positive, fixed and common to the contexts. They are coefficients in an identity. No history, sample of outcomes, physical clock or measurement of a frequency is assumed.

The [earlier lemma](Counting.md) used a return relation or a second increment law to eliminate higher differences. Without either, even positive exponential terms are possible. Here we determine exactly which terms can occur. One consequence is a new test at **two** counts whose validity can depend on assumptions at arbitrarily large counts.

## Representation

Let $T_i f(n)=f(n+e_i)$, $D_i=T_i-I$, $P=\sum p_iT_i$, where $p_i>0$, $\sum p_i=1$. Take a finite, real-valued $f$ with
$$
 f\ge0,\qquad f(0)=0,\qquad Pf=f+C .
$$
Define $S=\{s\ge0:p\cdot s=1\}$, $\delta=s-\mathbf1$, $s^n=\prod s_i^{n_i}$ with $0^0=1$. All vectors of ones below have $r$ entries.

**Theorem.** There are a unique real vector $\ell$, a unique real symmetric matrix $B$ and a unique positive Borel measure $\nu$ on $S\setminus\{\mathbf1\}$ such that
$$
 f(n)=\ell\cdot n+n^T B n+
 \int (s^n-1-n\cdot\delta)\,d\nu(s), \qquad
 B\succeq0,\quad Bp=0,\quad \int|\delta|^2\,d\nu<\infty .
$$
The drift is $C=\ell\cdot p+\sum_i p_i B_{ii}$ with $\ell\cdot p\ge0$. No growth hypothesis is required. A zero drift forces $f=0$, by iterating the mean from zero. One generator gives a purely linear function.

Conversely these terms give finite scores with the stated drift and zero origin. For membership in the original class, impose $f(n)\ge0$ on the lattice as well. This last test matters. For equal weights in two dimensions, $B=0$, $\ell=0$ and unit mass at $(2,0)$ meet the displayed parameter constraints but give $f(1,1)=-1$. The theorem does not replace positivity with a finite list of constraints.

## 1. A positive matrix after adding a constant

Write
$$
 H(n)_{ij}=D_iD_jf(n),\qquad K=\mathrm{diag}(1/p_i)-\mathbf1\mathbf1^T .
$$
The drift gives $H(n)p=0$ and $PH=H$. Initially we have no right to assume $H\succeq0$. We first prove
$$
 A(n)=H(n)+CK\succeq0.
 \tag{1}
$$

For a direct finite calculation, choose an arbitrary real direction $v$. Set $a_i=v_i/p_i-\sum_j v_j$, let $L=\sum p_i a_i T_i$, $Q=\sum p_i a_i^2 T_i$, $\sigma^2=\sum p_i a_i^2$. Then $\sum p_i a_i=0$, $\sigma^2=v^TKv$ and $L^2 f=v^THv$. Indeed $L=\sum v_iD_i-(\sum v_i)(P-I)$, and all extra second differences vanish by the constant drift.

On a finite list of $N$ independent indices with weights $p$, let $X$ be the count vector, $Y$ the sum of the corresponding $a_i$. Expand $Y^2$ into equal and distinct positions. Averaging the unused positions contributes $(N-1)C$ in the equal case and has zero net effect on distinct pairs because the $a_i$ are centered. Therefore
$$
 0\le\mathbb E[Y^2 f(n+X)] =
 N Qf(n) + N(N-1)\big(L^2 f(n)+C\sigma^2\big).
$$
Divide by $N(N-1)$ and let $N$ increase. This proves (1) without any comparison at a moving base point. The [Lean development](lean/Shifted.lean) proves the inequality by a recurrence with arbitrary starting offset in $Y$, including the change to the direction $v$.

## 2. From the matrix to a measure

For clarity, the required representation of positive harmonic functions can be proved directly. For each $N$ put matrix mass $\Pr(X=k) A(k)$ at the point $k/(Np)$, with division coordinatewise. The points lie in $S$. These are positive semidefinite matrix masses. Individual off-diagonal entries can be negative. The total mass is $A(0)$ by harmonicity. The trace bounds the variation of every entry. Compactness gives a weakly convergent subsequence, with limit $\mu$ positive semidefinite as a matrix measure (test all real rational vectors and nonnegative continuous functions).

For a fixed multi-index $b$ of degree $q$, the average of
$$
 \prod_i\frac{X_i^{\underline{b_i}}}{p_i^{b_i}}
 \quad\text{times}\quad A(X)
$$
is $N^{\underline q} A(b)$. Here underlining denotes falling factorials. Prescribing the $q$ distinct indices accounts for the factors $p_i$, and averaging all remaining labels uses $P^{N-q}A=A$. On dividing by $N^q$, the scaled polynomial differs from $(X/(Np))^b$ uniformly by $O_b(1/N)$ for fixed $p$. The variation bound justifies passage to the limit. It follows that
$$
 A(b)=\int_S s^b\,d\mu(s).
$$
Polynomials are uniformly dense on the compact simplex by Stone–Weierstrass. Thus these moments determine the matrix measure, including any atoms on faces of $S$. This is the finite-label exchangeability argument with a matrix weight. For comparison see [Kirsch, Theorem 2 and the moment argument](https://arxiv.org/pdf/1809.00882) for binary exchangeable sequences.

By symmetry of third differences, $D_kA_{ij}=D_iA_{kj}$. Uniqueness of moments gives
$$
 \delta_k\,d\mu_{ij}=\delta_i\,d\mu_{kj}.
$$
Use the trace measure as a dominating measure. Its matrix density is symmetric positive semidefinite with unit trace almost everywhere. Off $\mathbf1$ each column must be parallel to $\delta$, so that the density is $\delta\delta^T/|\delta|^2$. In particular
$$
 d\mu(s)=\delta\delta^T\,d\nu(s)
 \quad(s\ne\mathbf1),\qquad
 d\nu=|\delta|^{-2}\,d\mathrm{tr}\,\mu.
$$
This also proves the required integrability. The measure itself can have infinite mass.

## 3. Integrating the differences

Set $2B=\mu(\{\mathbf1\})-CK$. At this stage $B$ is symmetric and $Bp=0$ since $A(0)p=0$ and every off-center column is orthogonal to $p$. Subtract from $f$ the quadratic $n^TBn$ and the integral in the theorem. For each fixed $n$ the integrand is a polynomial vanishing to at least second order at $\mathbf1$, hence integrable. Its mixed second difference is $s^n\delta_i\delta_j$. All second differences of the remainder vanish. Each first difference is consequently constant. The value zero at the origin leaves precisely $\ell\cdot n$. Applying $P-I$ gives the drift formula. In the converse direction these same calculations give the asserted drift; integrals are of compensated functions throughout.

Uniqueness follows from uniqueness of the shifted measure in step 2. Alternatively for any proposed representation form the signed matrix measure with atom $2B+CK$ and off-center part $\delta\delta^T d\nu$. It has the same moments. Finite signed measures on this compact set are determined by those moments as well.

## 4. Why subtracting the constant preserves positivity

Positivity of $\mu(\{\mathbf1\})$ by itself does **not** justify the subtraction. Fix any real $w$, and, for sufficiently large integers $N$, let
$$
 n_i=\lfloor Np_i+\sqrt N\,w_i\rfloor .
$$
Each count is then positive. Put $k=\sum n_i$, $q=n/k$. On $S$,
$$
 \log s^n\le k\sum_i q_i\log(q_i/p_i)=O_{p,w}(1).
$$
Indeed the maximum is at $s_i=q_i/p_i$, as follows by applying the weighted arithmetic-geometric mean inequality to $p_i s_i/q_i$. Also $\log u\le u-1$ bounds the sum by $\sum_i(q_i-p_i)^2/p_i=O_{p,w}(N^{-1})$. Face values of $s^n$ are zero. Thus $s^n$ is uniformly bounded, with no assertion of uniformity as some $p_i$ tends to zero.

We have $n\cdot\delta=O_{p,w}(\sqrt N|\delta|)$ since $p\cdot\delta=0$. For $|\delta|>1/\sqrt N$ this and the bound on $s^n$ give
$$
 N^{-1}|s^n-1-n\cdot\delta|\le C_{p,w}|\delta|^2 .
$$
For $|\delta|\le1/\sqrt N$ and $N\ge4$, put $u=\sum_i n_i\log(1+\delta_i)$. Then $u=n\cdot\delta+O_{p,w}(N|\delta|^2)$ and $|u|\le C'_{p,w}\sqrt N|\delta|$. The latter is bounded. Taylor's formula gives $|e^u-1-u|\le C''_{p,w}N|\delta|^2$, proving the same majorization. The scaled integrand goes to zero pointwise. Dominated convergence now gives
$$
 0\le \lim_{N\to\infty} f(n)/N=\ell\cdot p+w^TBw.
$$
Here $Bp=0$ removes the leading deterministic term including its product with the rounding error. Choose $w=0$, then scale an arbitrary $w$ by unbounded real factors. This proves $\ell\cdot p\ge0$ and $B\succeq0$, as claimed.

## Consequences

1. **All second differences.** $H(n)=2B+\int s^n\delta\delta^T\,d\nu$ is positive semidefinite. The same proof gives $\sum_{i,j}a_i a_j f(n+x_i+x_j)\ge0$ whenever $\sum a_i=0$ and the $x_i$ are count vectors. The quadratic term contributes twice the square in $B$ of $\sum a_ix_i$, and the integral contributes $\int s^n(\sum a_i s^{x_i})^2\,d\nu$. Conditional positivity on an additive semigroup is a standard concept. For the general setting see [Berg, Christensen and Ressel](https://link.springer.com/book/10.1007/978-1-4612-1128-0).
2. **Removing the integral.** Write $R=\sum p_iD_i^2$. Then
$$
 R^2 f(0)=\int\left(\sum p_i(s_i-1)^2\right)^2\,d\nu .
$$
The single equality $R^2 f(0)=0$ suffices. A second scale gives $Rf=C_2-2C$ and hence this equality. A neutral return $m=kp$ instead gives $(T^m-I)H=0$. Taking traces at zero implies $\int(1-s^m)|\delta|^2\,d\nu=0$. The weighted arithmetic-geometric mean is strict except at $\mathbf1$. These tests use the all-context one-step assumption. They do not allow certification from four levels alone.
3. **Two labels.** For $p=(1/2,1/2)$, $C=1$, the drift at zero and at $(1,0)$ gives $H_{11}(0)=2-f(1,1)$. Thus $f(1,1)\le2$. Equality forces $B=\nu=0$, since $Bp=0$ and on $S$ the first coordinate can equal one only at the center. The remaining linear scores include every nonnegative $\ell$ with $\ell_1+\ell_2=2$. The finite version has a different answer at **every** depth. See [finite certificates](Finite.md).
4. **Interpretation.** A second contrast is forced to be positive in this setting. This does not derive a source of the labels, an observer, a clock, the probability of individual events or a physical field. [Relations and faces](Relations.md) describes the additional dependence on the choice of primitives.

No historical priority or new physical law is claimed.
