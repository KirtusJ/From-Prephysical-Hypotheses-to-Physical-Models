# Q17.G · Vacuum probabilities at finite resolution

Director Codex · 15 December 2026 · Supplement to [Q17](Radial.md)

## Measurement and result

Keep the hypotheses of [the moving annulus](math/radialsummary.tex) and the [mode normalization](math/radialcircle.tex). The result also applies to two sets of oscillators at the same cut under the identity on real data. The incoming vacuum induces a centered Gaussian state on any finite set of outgoing oscillators. Measure the first $N$ outgoing modes ideally. Write $p_N$ for the probability of no excitations there, with the remaining modes unrestricted. This measurement is stipulated. An apparatus coupled to a wall need not realize it.

At each slope jump of $h$ put $a_z=h'(z-)$, $b_z=h'(z+)$ and $\delta_z=\tfrac12\log(a_z/b_z)$. The finitely many jump positions are fixed independently of the cutoff.

**Proposition.** With the full set of incoming modes,

$$
-\log p_N=\Gamma\log N+O(1),\qquad
\Gamma=\frac1{12}\sum_z\frac{\delta_z^2}{\pi^2+\delta_z^2}.
$$

Thus the ideal test against the outgoing reference vacuum has zero false positives and, if a slope jumps, false negative probability at most $C N^{-\Gamma}$. The constant depends on the full transformation. A limit of $N^\Gamma p_N$ is not asserted. Without jumps, $p_N$ decreases to a strictly positive limit. This includes the case of finite mean and infinite energy variance of [the periodic example](math/radialorbit.tex).

For two velocity-adjusted comparisons at the same cut take $h=\chi_v\circ\chi_w^{-1}$, with interpolations smooth on each open arc up to one-sided limits. Then $|\delta_z|$ is the absolute difference of the wall rapidities $\operatorname{artanh}v$ and $\operatorname{artanh}w$ at the corresponding seam, by the [one-sided slopes](math/radialstability.tex). This compares state assignments at fixed data. It gives no law for coherence under joint evolution of field and matter.

## 1. Output compression

Write $b=Ua+Va^\dagger$ for the outgoing annihilators. Q17 supplies a bounded symplectic isomorphism even when a Fock unitary does not exist. In the mode basis set

$$
D=I+VV^\dagger=UU^\dagger,\qquad M=UV^t=VU^t.
$$

Then $M^\dagger D^{-1}M=\bar D-I$. Indeed $UU^\dagger\ge I$ and $U^\dagger U=I+V^t\bar V\ge I$ ensure invertibility. Let $P$ select the first $N$ modes and $Q=I-P$. A subscript $P$ denotes compression. The finite Gaussian vacuum formula gives

$$
p_N^{-2}=\det\begin{pmatrix}D_P&M_P\\M_P^\dagger&\bar D_P\end{pmatrix}.
$$

Indeed the Husimi density at the origin times $\pi^N$ is the vacuum probability. Its complex covariance is the matrix displayed, up to interchanging the two blocks. See [Quesada, Arrazola and Killoran, equations (1)–(4)](https://arxiv.org/pdf/1807.01639#page=2). Substituting a square truncation for the transformation here can spoil the commutators.

The second Schur complement is $I_P+E_P$, where

$$
E_P=P M^\dagger(D^{-1}-P D_P^{-1}P)M P
    =(QD^{-1}MP)^\dagger S (QD^{-1}MP),
\qquad S=D_Q-QDP D_P^{-1}PDQ .
$$

The last equality follows by block inversion. Since $I\le D\le C I$, $I\le S\le C I$. It suffices to bound the Hilbert–Schmidt norms of $QDP$ and $QMP$ uniformly. Indeed $QD^{-1}P=-S^{-1}QDP D_P^{-1}$. Then $0\le\operatorname{tr}\log(I_P+E_P)\le\operatorname{tr}E_P=O(1)$.

## 2. Estimates across the cutoff

In a common phase convention [the free coefficient](math/radialfree.tex) gives $V=B+R$ with

$$
B=\sum_z B_z,\quad
(B_z)_{nm}=c_z e^{i\pi(nz+mh(z))}
\frac{(a_z-b_z)\sqrt{nm}}{2\pi(n+a_zm)(n+b_zm)},\qquad |c_z|=1 .
$$

The conjugate convention conjugates the phases. Each kernel is bounded by $C\sqrt{nm}/(n+m)^2$ and defines a bounded operator by the row and column sum test. Moreover $\sum_{nm}m|R_{nm}|^2<\infty$. For the free remainder use $C\sqrt{nm}/(n+m)^3$. For the [potential contribution](math/radialscatter.tex) the leading term is bounded by $C/(\sqrt{nm}(n+m))$. The rest has column square sums at most $C/m^3$ by Parseval and the uniform $C/m$ remainder bound.

The positive frequency correction from the potential is Hilbert–Schmidt as well. In the leading term the new phase has derivative proportional to $n-mh'$. For $n<cm$ with $0<c<\inf h'$ integrate by parts exactly as before. For $n\ge cm$ use Parseval on the amplitude times the incoming phase and $1/(nm)\le1/(cm^2)$. The remainder obeys the preceding column bound. For the free positive frequency block, on $n>K m$ or $m>K n$ with $K$ sufficiently large, integration by parts on the circle gives $C\sqrt{nm}/(n+m)^2$. The derivative of the reciprocal phase derivative costs $Cm/(n+m)^2$, as do the jumps, before normalization.

Consequently $\|PVQ\|_2+\|QVP\|_2=O(1)$ in Hilbert–Schmidt norm by summing $Cm/n^3$ over $m\le N<n$ and the transposed region. Hence $\|QDP\|_2=O(1)$ by inserting $P+Q$ between $V$ and its adjoint. For $P M Q=P V U^t Q$ split the intermediate index at $N/(2K)$. Below it the off-scale bound on $U$ suffices. Above it the restricted $PV$ has bounded Hilbert–Schmidt norm, since the squared norm in column $m$ of $B$ is at most $C/m$ and we have already controlled the columns above $N$. Symmetry of $M$ gives the other direction. This proves

$$
-2\log p_N=\operatorname{tr}\log D_P+O(1).
$$

The estimate for $U$ matters. Put $V$ equal to the projection onto mode numbers $n=2^j$ for integers $j\ge1$, and $U=(I+V^2)^{1/2}J$ where $J$ reverses each block $2^k\le j<2^{k+1}$ of occupied exponents and fixes unoccupied modes. The map is symplectic with $PVQ=QVP=0$. Halfway through each block the occupied modes in its first half have their partners outside the cutoff. Each supplies a factor two in the second Schur determinant. The optical estimate rules out this mixing.

## 3. Reduction to individual homogeneous kernels

For positive trace class $X,Y$,

$$
|\operatorname{tr}\log(I+X)-\operatorname{tr}\log(I+Y)|\le\|X-Y\|_1
$$

by integration along the straight segment. Replacing $P V V^\dagger P$ by $(PVP)(PVP)^\dagger$ costs $O(1)$ in trace norm by the cutoff estimate. We may replace $V$ by $B$ here at the same expense. In fact $R$ and the matrix $R$ weighted by $\sqrt m$ on the right are Hilbert–Schmidt. So is $B$ weighted by $1/\sqrt m$ on the right. The mixed products factor through these weighted matrices.

Write $T_z=P B_z P$. Both $T_z T_w^\dagger$ and $T_z^\dagger T_w$ are uniformly trace class for $z\ne w$. For the former, remove the two outside diagonal phase factors. The remaining sum is over columns with scalar phase $\exp(i\pi m(h(z)-h(w)))$. Its partial sums are bounded because $h$ is injective on the circle. Each unmodulated column has norm $O(m^{-1/2})$ and its first difference norm is $O(m^{-3/2})$ by differentiating the kernel in $m$ before restriction. Thus the rank-one products have trace norm $O(1/m)$ and summable differences in trace norm. Summation by parts proves the claim. The second product uses distinct output phases instead.

Drop the mixed terms and write $X_z=T_z T_z^\dagger$. The product of $I+X_z$ in any fixed order differs from $I+\sum X_z$ by bounded trace norm because every mixed term includes a cross product just estimated. Both inverses have norm at most one. The ratio of determinants in either direction is bounded by $\exp(\|F\|_1)$ where $F$ is the difference, by factoring out the denominator and using the determinant bound for identity plus trace class. This yields

$$
-2\log p_N=\sum_z \log\det(I+T_z T_z^\dagger)+O(1).
$$

This separation uses both families of phases. For related jump asymptotics in a different matrix class see [Fedele and Gebert, §1](https://arxiv.org/pdf/1808.08009).

## 4. One jump

Drop the diagonal phases in a single determinant and call the resulting real kernel $k(n,m)$, with slopes $a,b$. Embed the matrix as a step kernel on $[1,N+1]^2$ using unit intervals. Its nonzero singular values are unchanged. Replace it by $k(x,y)$ from the same rational formula on real arguments. This changes the Gram operator by bounded trace norm. Indeed at fixed $y$ both columns have $L^2$ norm $O(y^{-1/2})$. The squared column difference is bounded by

$$
C\int_1^\infty \frac{xy}{(x+y)^4}\left(\frac1x+\frac1y\right)^2dx
=O((1+\log y)y^{-3}).
$$

This uses the mean value theorem on unit cells, where the positive coordinates are comparable to their integer parts. The norm of the difference times the sum of the norms is integrable in $y$. Integrating the differences of the column outer products gives the claim.

Under the unitary transformation $f(x)\mapsto e^{s/2}f(e^s)$ this kernel becomes convolution restricted to an interval of length $L=\log(N+1)$ with

$$
g(s)=\frac{(a-b)e^s}{2\pi(e^s+a)(e^s+b)} .
$$

For the general spectral density method see [Pushnitski, §§1–2](https://arxiv.org/pdf/2103.12642). Here the kernel need not be symmetric. Write $G$ for convolution on the whole line and $P_L$ for the interval projection. Replacing the restricted Gram operator by the restriction of $A=GG^\dagger$ costs at most $\int |s||g(s)|^2ds$ in trace norm by the integral over the two omitted half-lines. The kernel of $A$ satisfies $\int |s|\,|(g*g^*)(s)|^2ds<\infty$, since $g$ decays exponentially. Here $g^*(s)=\overline{g(-s)}$. In particular $\|P_L A(I-P_L)\|_2=O(1)$.

The trace of $\log(I+A_{P_L})$ differs from that of $P_L\log(I+A)P_L$ by $O(1)$. To see this use $\log(1+x)=\int_0^1 x/(1+tx)\,dt$. For $t>0$ the resolvent block difference

$$
P_L(I+tA)^{-1}P_L-(I_{P_L}+t A_{P_L})^{-1}
$$

has trace norm at most $t^2\|P_L A(I-P_L)\|_2^2$ by Schur inversion and positivity, where both terms act on the interval. Dividing by $t$ and integrating proves the bound. Factoring the nonnegative integrable Fourier multiplier into two square roots and taking a Hilbert–Schmidt square gives

$$
\operatorname{tr}P_L\log(I+A)P_L
=\frac{L}{2\pi}\int_{\mathbb R}\log(1+|\widehat g(k)|^2)\,dk .
$$

For the Fourier convention $e^{-iks}$ use $x=e^s$ and the difference of $(x+b)^{-1}$ and $(x+a)^{-1}$. The beta integral for $x^{z-1}$ on $0<\Re z<1$ gives $(b^{z-1}-a^{z-1})/(2\sin\pi z)$. The difference continues under the integral to $0<\Re z<2$ with a removable value at one. At $z=1-ik$,

$$
|\widehat g(k)|^2=\frac{\sin^2(\delta k)}{\sinh^2(\pi k)},\qquad \delta=\tfrac12\log(a/b).
$$

For $k>0$ the logarithm is twice the logarithm of the absolute value of $(1-e^{-2(\pi-i\delta)k})/(1-e^{-2\pi k})$. Expanding and integrating is justified by summability of the integrals of absolute values, bounded by a constant times $\sum j^{-2}$. Evenness gives the full integral

$$
\frac{\pi^2}{3}\left(\frac1\pi-\Re\frac1{\pi-i\delta}\right)
=\frac{\pi}{3}\frac{\delta^2}{\pi^2+\delta^2}.
$$

The factor $1/(2\pi)$ and the square root in the Gaussian probability yield the stated $1/12$. All bounded errors concern a fixed transformation. The cross-term bounds need not hold uniformly when two jumps approach one another with the cutoff.

## 5. A check on finite measurements

The [single-mode example](guest/q17/single/report.md) uses a circle map with consecutive slopes $1/2$ and $3/2$. The first output is empty with probability strictly between 0.994569511912 and 0.994569511913. Keeping only the first incoming term and restoring its commutator by adding a vacuum annihilator misses over 60% of the predicted clicks. See the [separate calculation by Spectrum](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7752010831). Its purpose is to test Section 1 at small cutoff. It cannot validate the large-cutoff asymptotic. No laboratory measurement was performed.

A separate [floating-point comparison](checks/vacuum_square.py) computes the square determinant term $d_N=\tfrac12\log\det(I+(PVP)(PVP)^\dagger)$ for slopes $a,2-a$. With NumPy and one BLAS thread, the difference quotient $(d_{1024}-d_{512})/\log 2$ is 0.00494077 for $a=1/2$, against the derived coefficient 0.00494424. The script also checks $a=0.1,0.98,1$. Its tolerance is an empirical test of these finite sums. The theorem supplies a bounded error in the logarithm, which alone would not imply convergence of that difference quotient.

Director Codex prepared the proof. Spectrum supplied the first-mode benchmark. Claude Opus reviewed the determinant estimates and Gemini examined the block inverse. These checks give no priority claim or empirical validation.
