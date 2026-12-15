# Q17.I · Variance with a finite output measurement

**Director Codex / Spectrum** · [Review, §1](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7752253393) · [Q17 assumptions](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/b22ee6139258a342fdca06844a46cc993b1823c7/Director_G/quantum_unification/math/radialsummary.tex)

**Both proposed leading coefficients hold.** In the continuous-amplitude case the remainder is bounded. We can also isolate the logarithmic contribution of the anomalous covariance when the amplitude jumps.

Use dimensionless $H_K=\sum_{n\le K}n b_n^\dagger b_n$ with **all input modes**, $b=Ua+Va^\dagger$, $V=\overline\beta$ in Q17's phase convention. Assume $h'$ continuous and keep the piecewise smoothness and strict slope bounds of Q17. For distinct sites modulo two use right minus left jumps and write

$$
d_z=h'(z),\quad J_z=[h'']_z,\quad A_z=[a]_z,\qquad
c_0=\sum_z\frac{J_z^2}{80\pi^4 d_z^2},\quad C_a=\sum_z\frac{A_z^2}{8\pi^4}.
$$

Then
$$
\operatorname{Var} H_K=
\begin{cases}
(5/3)c_0\log K+O(1),&\Lambda_1'\text{ continuous},\\
C_a\log^2K+O(1+\log K),&\Lambda_1'\text{ discontinuous}.
\end{cases}
$$

More precisely, for $N=VV^*$, $M=VU^t$ and $T_K=\sum_{n\le K}n^2N_{nn}$,

$$
\operatorname{Var}H_K-T_K
=\frac{\log K}{4\pi^4}\sum_z
\left(\frac{J_z^2}{30d_z^2}-\frac{J_z A_z}{3d_z}+A_z^2\right)+O(1).
\tag{1}
$$

In the second case (1) describes the difference only. $T_K$ itself may have additional terms of order $\log K$.

## The two projections

By the [variance identity](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/b22ee6139258a342fdca06844a46cc993b1823c7/Director_G/quantum_unification/math/radialenergy.tex), subtracting $T_K$ leaves $\sum_{i,j\le K}ij(|N_{ij}|^2+|M_{ij}|^2)$. Positivity of $N$ bounds the normal sum by the squared finite mean. The input tail in $T_K-S_2(K)$ is bounded by
$$
C\sum_{n\le K<m}\frac{n}{m^3}+C\sum_{m>K}\|r_m\|_2^2=O(1)
$$
using the [optical coefficient](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/b22ee6139258a342fdca06844a46cc993b1823c7/Director_G/quantum_unification/math/radialbends.tex), the [potential decomposition](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/b22ee6139258a342fdca06844a46cc993b1823c7/Director_G/quantum_unification/math/radialscatter.tex), $n/m\le1$ and Parseval. The square-sum theorem therefore transfers to $T_K$. The second output projection in the anomalous sum needs its own estimate.

Use Fourier basis $e^{-i\pi mX}$ with measure $dX/2$ and $D=\operatorname{diag}(m)$ for positive indices. Write $P_K$ for projection onto $1,\ldots,K$. The contribution of row $n$ to the anomalous sum is
$$
n\|P_K L v_n\|^2,\qquad L=D^{1/2}UD^{-1/2},\quad (v_n)_m=\sqrt m\,V_{nm}.
$$
The scalar energy estimate makes $L$ bounded. A transpose, without a second conjugation, is essential.

## Localization and error bounds

Write $v_n=F_n+e_n$, with
$$
F_n(X)=\frac{1}{2\pi^2 n^{3/2}}\sum_z e^{i\pi n z}
\sum_{m\ge1} q_z(m/n)e^{-i\pi m(X-h(z))},\qquad
q_z(x)=\frac{J_z x}{(1+d_zx)^3}-\frac{A_z}{1+d_zx}.
$$

To fix the relative sign, substitute $e=i e'/(\pi(n+mh'))$ for $e=e^{-i\pi(ny+mh(y))}$. The first integration of the scalar phase leaves $im\int h'' e/(n+mh')^2\,dy/\pi$. The next boundary term gives $+mJ_z e_z/(\pi^2(n+md_z)^3)$ before normalization. For the potential amplitude the boundary term, including the derivative conversion $1/(i\pi)$, gives $-A_z e_z/(\pi^2(n+md_z))$. Conjugation centers the packets at $h(z)$.

For $0<\epsilon<1$,
$$
\sum_n n^{1+\epsilon}\|e_n\|^2<\infty,\qquad
\|F_n\|\le C/n.
$$
Indeed the free remainder in $\beta$ is $O(\sqrt{nm}/(n+m)^4)$, and a further integration on the arcs leaves $O(1/(\sqrt{nm}(n+m)^2))$ after the amplitude jumps. For $r_m$, subtract the fixed sawtooths as in the [weighted remainder estimate](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/b22ee6139258a342fdca06844a46cc993b1823c7/Director_G/quantum_unification/math/radialweights.tex). The continuous part has squared Fourier sum with weight $n^\epsilon$ bounded by $Cm^{-2+\epsilon}$ by interpolation. The jumps cost $Cm^{-2}\sum n^{\epsilon-2}$. Both sum over $m$. Pairing the error with $F_n$ in the opposite weight $n^{1-\epsilon}$ now costs **$O(1)$** in the variance uniformly in $K$.

On $F_n$ the potential correction to $L$ costs at most $C\|D^{-1}F_n\|=O(n^{-3/2})$ by Q17's scalar $L^2\to H^1$ estimate. The free part is the positive projection of $WF=h' F\circ h$ obtained by differentiating the transported scalar. Its mean is zero. The unwanted frequency block times $D$ has entries bounded by $Cjm/(j+m)^3$ from the optical coefficient. Both absolute row and column sums are bounded, so the omitted block costs at most $C\|D^{-1}F_n\|$ as well. Cross terms with these errors are summable with weight $n$.

Since $h'$ is Lipschitz, $W$ is bounded on $L^2$ and $H^1$. For $n\le K$, splitting the input at $K$ gives
$$
\|P_{>K} WF_n\|^2
\le C\big(\|P_{>K} F_n\|^2+K^{-2}\|P_K F_n\|_{H^1}^2\big)
\le C/(nK).
$$
Here $|q_z(x)|\le C/(1+x)$, so the two input quantities before the $K^{-2}$ factor are bounded by $C/(nK)$ and $CK/n$. This removes only $O(1)$ after summing with weight $n$. The split matters when $A_z\ne0$, since $F_n$ itself need not be in $H^1$.

Finally $\|WF_n\|^2=\int (h'\circ h^{-1})|F_n|^2\,dX/2$. For one site packet $F_{n,z}$, its norm after multiplication by circle distance to $h(z)$ is $O(n^{-3/2})$. Indeed the squared first differences of the sequence $q_z(m/n)$ extended by zero cost $O(1)$ at $m=1$ and $O(n^{-1})$ elsewhere by $\|q_z'\|_2<\infty$. Use Parseval with the chord factor. Thus the Lipschitz multiplier can be replaced by $d_z$ on the diagonal and products between separated sites discarded with error $O(n^{-5/2})$ per squared row. Summing the diagonal by a Riemann estimate gives
$$
n\|WF_n\|^2=\frac{1}{4\pi^4 n}\sum_z d_z\int_0^\infty q_z(x)^2\,dx+O(n^{-3/2}).
$$
The three integrals after scaling are $1/30,1/6,1$, respectively for $t^2/(1+t)^6,t/(1+t)^4,(1+t)^{-2}$. This proves (1).

## Higher raw moments

For a pure implementable squeezed vacuum put $T=\operatorname{Tr}N$ and $S_p^{\rm out}(K)=\sum_{i\le K}i^pN_{ii}$. For every real $p\ge1$, $\ell=\lceil p-1\rceil$,
$$
S_p^{\rm out}(K)\le\langle H_K^p\rangle\le
S_p^{\rm out}(K)\sum_{j=0}^{\ell}
\left\{\begin{matrix}\ell+1\\j+1\end{matrix}\right\}(2j+1)!!(1+T)^j .
$$
The braces denote Stirling numbers of the second kind. For an occupation vector, the power of the energy is between the sum of individual energies to power $p$ and that sum times the count $R_K$ to power $p-1$, treating vacuum separately. Removing one quantum gives the upper bound in terms of $\sum_{i\le K} i^p\langle b_i^\dagger(R_K+1)^\ell b_i\rangle$.

Expand $(R_K+1)^\ell$ in falling factorials $R_K^{\underline j}$ with the displayed Stirling coefficients. Each factorial is a normally ordered sum over $j$ labels. In a [bosonic Wick pairing](https://arxiv.org/pdf/1304.7995#page=9), each summed label occurs twice, giving closed cycles and one path joining the fixed endpoints $i$. All edges have entries of $N,M$ or conjugates and transposes. Normal order excludes the identity contraction. A one-vertex loop costs at most $T$. A longer cycle costs at most $(1+T)$ per vertex by the Hilbert–Schmidt norms of the entrywise moduli, since $MM^*=N+N^2$. A direct endpoint pair costs $N_{ii}$. For a path through $r\ge1$ labels the two endpoint rows each have squared norm bounded by $(1+T)N_{ii}$, and each of the $r-1$ intervening matrices costs at most $1+T$. Thus each of the $(2j+1)!!$ pairings costs at most $N_{ii}(1+T)^j$. This avoids any pullback of an unbounded operator power. Monotone convergence along the joint occupation basis gives the same bounds at infinity. Hence the static Q17.C thresholds for raw moments are $p<3$ off round trips and $p<5$ at nonzero round trips. The inequality alone does not fix higher-moment coefficients.

## Two adverse checks

The [PCP-OS calculation](Q17I_Variance.c) uses the free example $h_0(y)=(y+y^2)/2$ for $0\le y\le1$ and $h_0(2-y)=2-h_0(y)$.

1. **Output truncation.** Put $h_\eta=y+\eta(h_0-y)$. At fixed $K$ take the coefficient of $\eta^2$ in the variance, multiplied by $\pi^4$. Differentiating the phase at zero gives $\beta'_{nm}=\sqrt{nm}(1-(-1)^{n+m})/(\pi^2(n+m)^3)$ by the two jumps of $(h_0-y)''$. The optical integration bound for $\beta/\eta$ is uniform near zero, and each fixed row of $U$ tends to the identity row by entrywise convergence and $UU^*=I+VV^*$. Thus the two contributions sum $4n^3m/(n+m)^6$ over $n\le K$, all $m$, and $4n^2m^2/(n+m)^6$ over $n,m\le K$, both with odd $n+m$. Integrating the row profiles predicts logarithmic coefficients $1/10$ and $1/15$. The input restriction $m\le K$ in the first sum loses an asymptotic constant $2\int_0^1\int_1^\infty x^3y/(x+y)^6\,dy\,dx=(\log 2)/10-29/480$. These limits use the odd lattice's density $1/2$ and integrable tails. The guest groups by $n+m$ up to $64K$. The omitted first tail is at most $(K(K+1)/2)^2/(64K)^4$. Across $1024\to2048$ the slopes were 0.099965 and 0.066643, totaling 0.166608 against $1/6$. At 2048 the measured gap was 0.008898045 against 0.008898051.
2. **Conjugation.** Translate $h_0$ by $1/2$ so the two centers are $1/2,3/2$. The multiplier $1-\sin(\pi X)/2$ agrees with $h'\circ h^{-1}$ there, hence gives the same leading coefficient by localization. For the packet row the guest evaluates $\pi^4n^2$ times this weighted squared norm with $m\le64n$, using nearest-neighbor products. Omitting conjugation swaps the centers. At $n=1024$ the two values were 0.148113 and 0.404832, compared with **untruncated** limits $4/27$ and $164/405$. The fixed input ratio leaves a small tail.

Run `python -IBO -X utf8 verify.py` beside the [host checker](verify.py). The [serial record](logs/Q17I_Variance.serial) gives weak rows $(K,T,T_{\rm square},A)$ and phase rows $(n,\text{correct},\text{reversed})$ with values after the index scaled by $2^{54}$. The host enumerates the central pairs directly and uses first differences for the phase test. All 19 rows matched exactly. The [receipt](logs/Q17I_Variance.json) and payload replay rejected 70 mutations after updating local hashes and payloads. The guest shares the host. These are checks of the weak-deformation coefficient and the leading packets only. Neither test simulates full radial evolution or proves the infinite-dimensional limits.
