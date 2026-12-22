# Low-energy mass consistent with an apparently gapped Euclidean correlation

Kirtus Justus · Scarlett Research · Mathematical study · 22 December 2026

## 1. Observation model and result

Let $\mu$ and $\nu$ be Borel probability measures on $[0,\infty)$. Write
$$
 C_\mu(t)=\int e^{-Et}\,d\mu(E).
$$
Fix $T>0$ and $0<a\le b<\Delta$. The comparison $\nu$ has no spectrum in $(0,\Delta)$, with a possible atom at zero. Set
$$
 W(\epsilon)=\sup\left\{\mu([a,b])\ \middle|\ \nu((0,\Delta))=0,\quad
       \sup_{0\le t\le T}|C_\mu(t)-C_\nu(t)|\le\epsilon\right\}.
$$
Both laws are varied in the supremum. There is no common ultraviolet cutoff, bound on the number of atoms, prescribed vacuum weight or statistical error model. Energy times time is dimensionless.

**Theorem 1.** As $\epsilon\downarrow0$, with $L=\log(1/\epsilon)$ and $d=\Delta-b$,
$$
 -\log W(\epsilon)=2\sqrt{2TdL/\pi}+O(\log L).
$$
The constants in the remainder may depend on the fixed parameters. The upper bound on mass uses just $O(L\log L)$ specified observation times. The lower examples work throughout the full time interval, even with finite positive spectra and no vacuum. This is a leading logarithmic equivalent. It gives no uniform rate as $a\downarrow0$ or $b\uparrow\Delta$.

The two halves have different interpretations. A positive spectral measure cannot hide a fixed weight inside the gap as precision tends to infinity. Nevertheless no bound $W(\epsilon)\le C\epsilon^\alpha$ with fixed $\alpha>0$ is possible. Both conclusions concern the chosen state and a worst case over all comparisons.

## 2. A grid and its conditioning

Throughout, take $L$ sufficiently large and put
$$
 \sigma=T/L,\qquad h=\pi^2/(2L),\qquad N=\lceil4\log L/h\rceil,\qquad
 y_j=(j-1/2)h,\qquad t_j=U\,\mathrm{sech}(y_j),\quad 1\le j\le N.
$$
Here $U=T-\sigma$ or $T+\sigma$. Define
$$
 S=\sum_j t_j,\qquad B(z)=\prod_j\frac{z-t_j}{z+t_j},\qquad
 c_j=2t_j\prod_{i\ne j}\frac{t_j+t_i}{t_j-t_i}.
$$
The $c_j$ are the residues of $1/B$ at its simple poles. We will use
$$
 S=TL/\pi+O(1),\qquad \sum_j |c_j|\le 2S e^L,\qquad
 \sup_{\sigma\le z\le U}|B(z)|\le \exp[-L+O(\log L)] . \tag{1}
$$

For $S$, bound the midpoint sum by left and right sums of the decreasing function $\mathrm{sech}$. Its integral on the positive half-line is $\pi/2$ and its omitted tail contributes $O(Ue^{-Nh}/h)$ to the sum.

For the other two bounds use the even function
$$
 K(x)=\log\coth(|x|/2)=2\sum_{m\ \mathrm{odd},\ m>0}e^{-m|x|}/m,\qquad
 \int_{\mathbb R} K=\pi^2/2.
$$
Integration of the positive series gives the integral. With $z=U\,\mathrm{sech}(v)$ and $v\ge0$, factoring the sum and difference of two hyperbolic cosines gives
$$
 -\log|B(z)|=\sum_{j=1}^N \left(K(v-y_j)+K(v+y_j)\right).
$$
The reflected grid consists of consecutive half-integer multiples of $h$. At $v=y_j$, omit the pair indexed by $j$. All remaining distances are positive multiples of $h$, at most two per distance. By monotonicity their contribution to $\log(|c_j|/(2t_j))$ is bounded by $2\sum_{k\ge1}K(kh)\le\pi^2/(2h)=L$.

For the upper bound on $|B|$, nodes give zero. Off the nodes, on the infinite reflected grid, the $k$-th point on each side has distance at most $kh$. The sum is at least
$$
 2\sum_{k\ge1}K(kh)\ \ge\ L-\frac2h\int_0^hK(x)\,dx=L-O(\log L).
$$
Here $K(x)=\log(2/x)+O(x^2)$ at zero. For the specified $z$, $v\le\operatorname{arcosh}(L+1)$. Removing the missing grid tails costs $O(e^{v-Nh}/h)=O(L^{-2})$ by the exponential decay of $K$. This proves (1).

## 3. The same finite matrix controls both extremal estimates

Let $w_i=\sqrt{2t_i}$. Take the real lower triangular matrix $A$ with $A_{ii}=t_i$ and $A_{ij}=w_iw_j$ if $i>j$. Then
$$
 A+A^\top=ww^\top,\qquad
 1-w^\top(zI+A)^{-1}w
 =\frac{\det(zI-A^\top)}{\det(zI+A)}=B(z).
$$
This is the rank-one determinant identity. Since $1/B(-z)=B(z)$, the residues of $1-B(z)$ at $-t_j$ are $c_j$. Partial fractions and the distinct diagonal entries of $A$ give, for real $x$,
$$
 P(x):=\sum_j c_j e^{-t_j x}=w^\top e^{-xA}w .
$$
Indeed $A$ is diagonalizable and both sides have the same exponential coefficients. For every real column $v$,
$$
 \frac{d}{dx}\|e^{-xA}v\|^2=-|w^\top e^{-xA}v|^2,\qquad
 \int_0^\infty |w^\top e^{-xA}v|^2dx=\|v\|^2. \tag{2}
$$
All eigenvalues are positive so the boundary term vanishes. In particular $|P(x)|\le2S$ for $x\ge0$. For $y\ge0$, $P(-y)$ is positive and nondecreasing because $A,w$ are entrywise nonnegative.

We next calculate the amplification on the other side of the threshold,
$$
 \log P(-d)=2\sqrt{2Sd}+O(\log L). \tag{3}
$$
Let $m_k=w^\top A^kw\ge0$. For $R>U$, expansion at infinity gives
$$
 1+\sum_{k\ge0}\frac{m_k}{R^{k+1}}=\frac1{B(R)},\qquad
 \log\frac1{B(R)}=\sum_{\ell\ge0}\frac{2\sum_i t_i^{2\ell+1}}{(2\ell+1)R^{2\ell+1}} .
$$
The first identity follows by substituting $z=-R$ in the determinant identity. Exponentiating the second series, whose coefficients are nonnegative, yields $m_k\ge (2S)^{k+1}/(k+1)!$. A single term of $P(-d)=\sum_{k\ge0} m_kd^k/k!$ therefore gives
$$
 P(-d)\ge\frac{(2S)^{k+1}d^k}{(k+1)!\,k!}.
$$
Taking $k=\lfloor\sqrt{2Sd}\rfloor$ and using $\log k!=k\log k-k+O(\log(k+1))$ proves the lower half of (3). Conversely, comparing to the product of the two positive series,
$$
 P(-d)\le R e^{Rd}\left(\frac1{B(R)}-1\right).
$$
Choose $R=\sqrt{2S/d}$, eventually larger than $2U$. The logarithmic series is $2S/R+O(SU^2/R^3)$. Thus $Rd+2S/R=2\sqrt{2Sd}$ proves the upper half. The logarithms of dimensional quantities in these intermediate estimates use any one fixed choice of units. Changing units alters only a bounded term.

## 4. Exclusion bound from finitely many readings

Use $U=T-\sigma$ and
$$
 D_\mu(t)=e^{\Delta t}(C_\mu(t)-C_\mu(t+\sigma)),\qquad
 J_\mu=\sum_j c_jD_\mu(t_j).
$$
The integral kernel of $J_\mu$ is $(1-e^{-\sigma E})P(E-\Delta)$. It vanishes at zero, is nonnegative on $(0,\Delta)$, is at least $(1-e^{-a\sigma})P(-d)$ on $[a,b]$, and has absolute value at most $2S$ on $[\Delta,\infty)$. Consequently
$$
 (1-e^{-a\sigma})P(-d)\mu([a,b])\le J_\mu+2S,\qquad J_\nu\le2S.
$$
It suffices to control the error at $t_j$ and $t_j+\sigma$, since
$$
 |J_\mu-J_\nu|\le2\epsilon e^{\Delta T}\sum_j|c_j|.
$$
In particular a **finite, nonasymptotic** version for any distinct positive nodes up to $T-\sigma$ is
$$
 \mu([a,b])\le
 \frac{4S+2\epsilon e^{\Delta T}\sum_j|c_j|}
 {(1-e^{-a\sigma})P(-d)} . \tag{4}
$$
The empirical comparison in (4) needs a single common law $\nu$. One cannot choose a different comparison at each time. Equations (1) and (3), and $1-e^{-a\sigma}\asymp L^{-1}$, prove the claimed upper bound on mass. The large alternating coefficients require certified precision in any implementation.

## 5. A matching positive pair on the whole interval

Use $U=T+\sigma$. Define
$$
 v_y=e^{yA^\top}w,\qquad F_y(z)=w^\top(zI+A)^{-1}v_y,\quad z>0.
$$
Here $F_0=1-B$ and $w^\top v_y=P(-y)$. Substituting $A^\top=ww^\top-A$ gives
$$
 \partial_y F_y=zF_y-B(z)P(-y),\qquad
 e^{dz}-F_d(z)=B(z)\left(e^{dz}+\int_0^d e^{z(d-y)}P(-y)\,dy\right). \tag{5}
$$
Also $d\|v_y\|^2/dy=P(-y)^2$, so $\|v_d\|^2\le 2S+dP(-d)^2$.

For $x\ge0$ take the real signed density
$$
 g(x)=e^{-\sigma(d+x)}w^\top e^{-xA}v_d.
$$
Its Laplace transform is $e^{-d\sigma}F_d(t+\sigma)$. By (2) and Cauchy–Schwarz,
$$
 \int_0^\infty |g(x)|dx\le V:=\sqrt{(2S+dP(-d)^2)/(2\sigma)}.
$$
Translate $g(x)dx$ by $\Delta$ in energy to obtain $\gamma$ supported on $[\Delta,\infty)$. Its transform approximates $e^{-bt}$ uniformly on $[0,T]$. In fact the error in (5) is multiplied by $e^{-\Delta t-d\sigma}$, with $z=t+\sigma$, and $e^{-\Delta t-d\sigma+dz}=e^{-bt}\le1$. Thus a bound for the uniform error is
$$
 \rho=(1+dP(-d))\sup_{\sigma\le z\le T+\sigma}|B(z)|.
$$
At $t=0$ this controls the error in the total mass. Writing $\gamma(\mathbb R)$ for that mass, define
$$
 \widehat\gamma=\gamma+(1-\gamma(\mathbb R))\delta_\Delta.
$$
The new signed measure has total mass 1, total variation norm at most $V+\rho$, and transform error at most $2\rho$.

Split $\widehat\gamma=\gamma^+-\gamma^-$ into positive and negative parts. Put $m=\gamma^+(\mathbb R)=1+\gamma^-(\mathbb R)$ and $M=\max(m,2\rho/\epsilon)$. Now take
$$
 \mu=\frac{\delta_b+\gamma^-+(M-m)\delta_\Delta}{M},\qquad
 \nu=\frac{\gamma^++(M-m)\delta_\Delta}{M}.
$$
These are probability measures, with $C_\mu-C_\nu=(e^{-bt}-C_{\widehat\gamma}(t))/M$ of absolute value at most $\epsilon$. The common atom prevents a small normalization denominator from spoiling the precision. Since $m\le(1+V+\rho)/2$, (1) and (3) give
$$
 \log M\le 2\sqrt{2Sd}+O(\log L).
$$
The target mass is exactly $1/M$. Together with (4) and $S=TL/\pi+O(1)$ this proves Theorem 1.

## 6. Finite and physical realizations of the obstruction

Start the lower construction at $\epsilon/2$. Keep the atom at $b$ unchanged. In each high-energy part move a tail of mass less than $\epsilon/8$ to $\Delta$. Round the remaining high energies up on a finite grid of mesh at most $\epsilon/(8T)$. The transform changes by at most $\epsilon/4$ for each law, since its integrand is in $[0,1]$ and is $T$-Lipschitz in energy throughout the window. This proves the assertion for finite spectra. Replacing $L$ by $L+\log 2$ leaves the leading term unchanged.

*Reversible transfer model.* For a finite law with atoms $(E_i,p_i)$, all $E_i>0$, use independent equilibrium signs that flip at rates $E_i/2$. The normalized centered observable $\sum_i\sqrt{p_i}s_i$ has correlation $\sum_i p_i e^{-E_i|t|}$. Products of the signs form an eigenbasis, with energies given by subset sums. The comparison system really has a gap at least $\Delta$ and the alternative has an eigenvalue $b$. This rules out an improvement based solely on positivity, reversibility and a unique stationary state.

*Relativistic free-field control.* For independent canonically normalized free real scalar fields in $3+1$ dimensions of masses $E_i>0$, set $\Phi=\sum_i\sqrt{2E_i p_i}\phi_i$. The spatial Fourier transform of its Euclidean two-point function at spatial momentum zero is exactly $C_\mu(|t|)$ in the convention with single-field transform $e^{-\omega_i|t|}/(2\omega_i)$, $\omega_i=\sqrt{|{\bf p}|^2+E_i^2}$. The value at zero time is the continuous limit after the momentum projection. Equivalently take a sequence of $L^2$-normalized smearings with momentum power concentrating at zero. The error is uniform on the fixed time interval for each finite collection, by boundedness and continuity near zero. Momentum zero in infinite volume is a Fourier evaluation, not a normalizable momentum eigenvector. These controls are local relativistic field theories with different spectra, different field content allowed, and the same type of observation. They give no interacting gauge dynamics. A common fixed compact smearing or all local correlations constitute different data.

## 7. Scope

The lower construction varies both models and allows arbitrarily high energies. It does not establish ill-conditioning for a fixed finite list of candidate actions. Nor does this estimate measure the cost of determining a gap from the entire Euclidean hierarchy. Thresholds and units are fixed before precision is increased. A fit to one state cannot rule out other states orthogonal to it.
