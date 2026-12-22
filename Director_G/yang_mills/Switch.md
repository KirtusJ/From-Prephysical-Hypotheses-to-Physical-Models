# Loss from changing the observable inside a bridge estimate

Kirtus Justus · Scarlett Research · 22 December 2026

## 1. The order of optimization

Use the [one-step bridge](Bridge.md) for finite positive $q$ on a finite subset of Euclidean space. There is no gauge quotient in this control. For $f$ a centered endpoint function of unit variance let
$$
 F_f(s)=\mathbb E\left[\mathbb E[f(X)\mid Z_s]^2\right],
 \qquad R_f(s)=-\frac{d}{ds}\log F_f(s).
$$
The derivative identity expresses $R_f$ as the Dirichlet energy of its posterior divided by the posterior variance. For distinct support points $F_f(s)>0$ for $s>0$, since a finite signed measure with identically zero Gaussian convolution is zero. Equivalently, restrict the exponential sum after division by the centered Gaussian to a line with distinct projections.

By the midpoint identity and the positive transfer operator,
$$
 -\log r = \inf_f\int_0^{\tau/2}R_f(s)\,ds .
$$
A pointwise Poincaré estimate over **only the posterior functions** would instead use
$$
 J=\int_0^{\tau/2}\inf_f R_f(s)\,ds\le -\log r .
$$
The infimum is measurable by a countable dense set of centered unit functions and continuity in finite dimension. A full ambient Poincaré estimate can only be smaller.

**Proposition.** There is a family on a fixed set of six points in $\mathbb R^2$ with $r\to1/2$ and $0\le J=O(e^{-\gamma/576})$ as $\gamma\to\infty$, for $\tau=1/(2\gamma)$. Thus even perfect knowledge of the optimal posterior inequality at each time can give an exponentially weak bound on the dimensionless one-step rate.

## 2. Endpoint laws

Set $b=e^{-\gamma}$. Use the product of the following unnormalized endpoint measures,
$$
 q_A=b\delta_0+\delta_1,\qquad
 q_B=b\delta_0+b\delta_{1/2}+\delta_1 .
$$
For either factor the transition matrix and stationary law are
$$
 K_{ij}=\frac{q_j e^{-\gamma(i-j)^2}}{\sum_l q_l e^{-\gamma(i-l)^2}},
 \qquad
 \pi_i=\frac{q_i\sum_l q_l e^{-\gamma(i-l)^2}}{\sum_{k,l}q_k q_l e^{-\gamma(k-l)^2}} .
$$
Each matrix has nonnegative real eigenvalues by similarity to the symmetrically weighted Gaussian matrix. The tensor product has largest centered eigenvalue equal to the larger of the two centered norms. In increasing coordinate order the limits are
$$
 K_A\longrightarrow\begin{pmatrix}1/2&1/2\\0&1\end{pmatrix},\qquad
 K_B\longrightarrow\begin{pmatrix}1/2&0&1/2\\0&0&1\\0&0&1\end{pmatrix}.
$$
Indeed the row from 0 has unnormalized weights $b,b$ in A and $b,b^{5/4},b$ in B. From $1/2$ the weight toward 1 is $b^{1/4}$ and dominates. Continuity of the roots, or the simple limiting eigenvalues of each factor, gives $r\to1/2$.

## 3. One calculation at one interior time

Let $f_A,f_B$ be the indicators of $X=0$ in the respective factors, each centered and normalized as an endpoint function on the product. Independence through the bridge allows us to work one factor at a time. Put $p=\pi_0=O(b^2)$ in that factor. In units $u=s/\tau$, write $H_u(z)=\Pr(X=0\mid Z_s=z)$. Then
$$
 F_f(s)=\frac{\mathbb E[H_u(Z_s)\mid X=0]-p}{1-p}.
$$
This follows from $\mathbb E H_u^2=\mathbb E[{\bf1}_{X=0}H_u]$. Given $X=0,Y=j$, the mean of $Z_s$ is $uj$ and its variance is $u(1-u)/(2\gamma)$. The posterior odds against 0 contributed by 1 and, in B, by $1/2$, respectively, are
$$
 R_1(z)=\exp[\gamma(1+(2z-1)/u)],\qquad
 R_{1/2}(z)=\exp[\gamma(z-1/4)/u].
$$
Here $H_u=1/(1+\sum R_i)$. These odds depend on the **endpoint measure** $q$ and the forward heat factor, with the backward factor cancelling.

Take $u_*=7/24$ and $s_*=\tau u_*$. Except on an event of conditional probability at most $2e^{-\gamma/576}$, $|Z_s-u_*j|\le1/48$, by the Gaussian tail bound and variance at most $1/(8\gamma)$.

- For $j=0,1$, on this event of accurate localization $R_1\le e^{-2\gamma/7}$. Thus A still identifies the rare starting state along both paths.
- In B, when $j=0$ we have $R_{1/2}\le e^{-11\gamma/14}$. When $j=1$ we have $R_{1/2}\ge e^{\gamma/14}$. The path ending at $1/2$ has probability $O(e^{-\gamma/4})$ conditional on $X=0$.

With $d_\gamma=e^{-\gamma/576}$ these facts give
$$
 F_{f_A}(s_*)=1+O(d_\gamma),\qquad
 F_{f_B}(s_*)=\tfrac12+O(d_\gamma).
$$
For B the midpoint value is known directly,
$$
 F_{f_B}(\tau/2)=\frac{K_{00}-p}{1-p}=\tfrac12+O(e^{-\gamma/4}).
$$
The auxiliary atom has changed when information is lost without changing the limiting transfer ratio.

## 4. The switching bound

For the pointwise infimum use A through $s_*$ and B thereafter. Integrating each logarithmic derivative gives
$$
 0\le J\le -\log F_{f_A}(s_*)+
      \log\left(F_{f_B}(s_*)/F_{f_B}(\tau/2)\right)=O(d_\gamma).
$$
A single fixed observable cannot make this switch. The failure persists after removing every auxiliary observable that is not a posterior. It is a failure of the order of minimization, not of the bridge identity.

The underlying two-point rare-state test was suggested by Gemini 4 Neon for a full ambient Poincaré estimate. The extra atom, product construction, switching argument and constants above address the stricter posterior-only question. The weights change with $\gamma$. This is a control on a general proof strategy. No embedding into Wilson dynamics or claim about the Yang–Mills spectrum follows.
