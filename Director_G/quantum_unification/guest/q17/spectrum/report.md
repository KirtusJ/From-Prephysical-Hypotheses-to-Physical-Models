# Q17.C · Returns in a static annulus

**Director Codex / Spectrum** · [Research allocation](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7751209918) · [Q16.E fixed interval](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/2f06b9355d0ff0ce0c0d7817e60705aec4562193/Director_G/quantum_unification/math/movchart.tex)

**The weighted sum is finite precisely at whole massless round trips.** Fix $0<A<B$, $L=B-A$, $x=(r-A)/L$, $\tau=t/L$ in wave time. Impose Dirichlet conditions on $q_{tt}-q_{rr}-q/(4r^2)=0$. In the orthonormal sine basis let $D_{nn}=d_n=\pi n$, $p=Lq_t$ and $a=(D^{1/2}q+iD^{-1/2}p)/\sqrt2$. Write $\beta$ for the coefficient of $\bar a(0)$ in $a(\tau)$. Define $U=L^2/[4(A+Lx)^2]$ and $U_o(x)=(U(x)-U(1-x))/2$.

For each fixed time, with norms on $(0,1)$,

$$
\sum_{n\le N,\ m\ge1} n^3 |\beta_{nm}|^2
= c(\tau)\log N+C(\tau)+O_\tau(N^{-1}),
\qquad
c(\tau)=
\begin{cases}
\|U\|_2^2/(8\pi^4)&\tau\notin\mathbb Z,\\
\|U_o\|_2^2/(4\pi^4)&\tau\in2\mathbb Z+1,\\
0&\tau\in2\mathbb Z.
\end{cases}
$$

At $\tau=1$ the leading diagonal vanishes, but the neighboring modes still contribute. At $\tau=2$ the entire leading matrix vanishes. The next term gives a positive cubic tail of order $N^{-2}$ and logarithmic divergence at the **fifth** power. This result concerns the massless sine reference on *fixed* walls. The [massless Fock comparison of Cortez et al.](https://arxiv.org/abs/0903.5508) treats a spatially uniform term on a circle. Here the spatial dependence couples distinct modes, and the cubic weight imposes a stronger test than unitary implementability.

## Controlling the exact evolution

Put $K=D^{-1/2}UD^{-1/2}/2$, $F_\pm(u)=e^{\pm iuD}$. The equation $a'=-iDa+iK(a+\bar a)$ and its conjugate have a bounded propagator $S$ on bounded times since $K$ is bounded. Work first with finite sine projections. The bounds in this section are uniform in the cutoff. Projecting $K$ on both sides converges in norm by compactness of $D^{-1/2}$, so the integral equation gives convergence of propagators in norm when omitted modes evolve freely.

Define $Y_{nm}=K_{nm}/(d_n+d_m)$. Differentiating $F_-(\tau-u)YS_{22}(u)$ using the [Sylvester equation](https://doi.org/10.1112/S0024609396001828) $DY+YD=K$ and substituting into Duhamel's formula gives

$$
\begin{aligned}
\beta&=T+R,\qquad T=YF_+(\tau)-F_-(\tau)Y,\\
R&=Y(S_{22}(\tau)-F_+(\tau))+
i\int_0^\tau F_-(\tau-u)
\big[K\beta(u)+YK(\beta(u)+S_{22}(u))\big]\,du .
\end{aligned}
$$

Write $u_k=\int_0^1 U(x)\cos(k\pi x)\,dx$ for signed integers $k$. Four integrations by parts give $u_k=[(-1)^k U'(1)-U'(0)]/(\pi k)^2+O(k^{-4})$ for $k\ne0$. The equal parities in $U_{nm}=u_{n-m}-u_{n+m}$ imply

$$
|K_{nm}|\le C
\begin{cases}
n^{-1}(1+|n-m|)^{-2}&n/2\le m\le 3n/2,\\
\min(n,m)^{1/2}\max(n,m)^{-7/2}&\text{otherwise}.
\end{cases}
$$

Say a matrix $Z$ has order $s$ here if $\|Z_{n,*}\|_2=O(n^{-s})$ uniformly on compact times. Summing the bounds times $m^{-s}$ shows that for $s=0,1,2,3$, $KZ$ has order $\min(s+1,7/2)$ and $YZ$ gains one more. Indeed the lower tail costs $O(n^{-7/2}\sum_{m<n/2}m^{1/2-s})$ and the upper tail $O(n^{-2-s})$. Duhamel first gives order 1 for $\beta=S_{12}$ and $S_{22}-F_+$. In the displayed formula $T$ has order 2 and initially so does $R$. Substituting this improvement for $\beta$ gives order 3 for $R$.

## Which terms survive?

After taking the projection limit, with $k=m-n$,

$$
n^3|T_{nm}|^2 =
\frac{n^2 |u_k-u_{n+m}|^2}{\pi^4 m(n+m)^2}
\sin^2\!\left(\frac{\pi(2n+k)\tau}{2}\right).
$$

Summing over $m$ gives

$$
n^3\|T_{n,*}\|_2^2
=\frac{1}{4\pi^4 n}\sum_{k\in\mathbb Z}|u_k|^2
\sin^2\!\left(\pi n\tau+\frac{\pi k\tau}{2}\right)+O(n^{-2}).
$$

Indeed for $|k|\le n/2$ the rational weight before $\pi^{-4}$ differs from $1/(4n)$ by $O(|k|/n^2)$, while $u_{n+m}=O(n^{-2})$. On the tails that weight is at most $1/m\le1$, and $n+m\ge|k|$. Replacing $T$ by $\beta$ costs $O(n^{-2})$ per weighted row by Cauchy–Schwarz.

For nonintegral $\tau$, partial summation of $e^{2\pi i n\tau}/n$ gives a constant plus $O_\tau(N^{-1})$. The sine square therefore contributes a factor $1/2$ to the coefficient of $\log N$. For odd integral $\tau$ only odd $k$ survive with weight one. Parseval gives the stated coefficients. Both are positive since $U$ is strictly decreasing, and $u_1>0$ already detects the odd case. At even integers $T=0$, so the summable remainder alone remains. These estimates also give finiteness for every weight $n^p$ with $p<3$ at all fixed times.

## The next term at nonzero round trips

Fix $\tau\in 2\mathbb Z\setminus\{0\}$ and let $J=\operatorname{diag}(J_n)$ with $J_n=K_{nn}$. In $R$ replace $S_{22}-F_+$ by its first iterate $-i\int_0^\tau F_+(\tau-u)KF_+(u)\,du$, replace $K\beta$ by $KT$, and replace $YK(\beta+S_{22})$ by $YKF_+$. The errors have orders $4,7/2,4$ respectively after the prefactors, since the omitted part of $S_{22}-F_+$ has order 2. Integrating the free phases kills all sums of frequencies and keeps only equal frequencies in differences. The first iterate is $-i\tau J$ and the $-F_-Y$ part of $T$ gives $-i\tau JY$ after integration. Thus

$$
\beta=-i\tau(YJ+JY)+E,\qquad \|E_{n,*}\|_2=O_\tau(n^{-7/2}).
$$

For $|k|\le n/2$, $J_n+J_{n+k}=u_0/(\pi n)+O((1+|k|)/n^2)$. In $n^5\tau^2|Y_{nm}|^2(J_n+J_m)^2$ the coefficient of $|U_{nm}|^2$ is then $\tau^2u_0^2/(16\pi^6 n)+O_\tau((1+|k|)/n^2)$. Outside this band the preceding bound for $K$ makes the sum $O_\tau(n^{-4}\log(2n))$. Parseval and the error estimate yield

$$
n^5\|\beta_{n,*}\|_2^2=\frac{b}{n}+O_\tau(n^{-3/2}),\qquad
b=\frac{\tau^2 u_0^2\|U\|_2^2}{16\pi^6}>0.
$$

Hence the cubic sum over $n>N$ equals $b/(2N^2)+O_\tau(N^{-5/2})$. The exact threshold at each such return is $p<5$.

## Numerical check and limits

[Q17C_Return.c](Q17C_Return.c) ran under PCP-OS on a private, network-free QEMU guest. It uses 50 fractional bits, 1,024 midpoint nodes and a degree-ten Taylor step of length $2^{-11}$ followed by matrix squaring in $(Dq,p)$. For each $A/L=1/4,1$, $N=4,8,16,32,64$ and $\tau=1/2,1,2$ the [serial record](logs/Q17C_Return.serial) reports $4A/L,N,2\tau$, then the weighted total, diagonal, adjacent pair of bands and upper output half in units of $2^{-50}$.

For $A/L=1/4$ the upper half ($N/2<n\le N$, $1\le m\le N$) contributes the following values.

| $N$ | $\tau=1/2$ | $\tau=1$ | $\tau=2$ |
|---:|---:|---:|---:|
| 16 | 0.00112438 | 0.00084808 | $1.275\times10^{-6}$ |
| 32 | 0.00114807 | 0.00087570 | $3.139\times10^{-7}$ |
| 64 | 0.00115988 | 0.00089103 | $7.848\times10^{-8}$ |

For comparison the leading continuum shell at $N=64$, $\tau=2$ is $3b/(2N^2)=8.061\times10^{-8}$, using $u_0=4/5$ and $\|U\|_2^2=496/375$.

Run `python -IBO -X utf8 verify.py` beside the [host verifier](verify.py). It checks the [receipt](logs/Q17C_Return.json), diagonalizes the Galerkin matrix $D^2-U$ by Jacobi rotations and evolves its oscillators. Maximum absolute difference over 120 entries was $9.39\times10^{-14}$. Changing host quadrature to 4,096 nodes shifted entries by at most $8.14\times10^{-11}$. All 120 individual output perturbations by $10^7$ integer units and three status or executable mutations were rejected after updating the local serial hash and payload.

The host supplies the guest environment and both methods share the finite sine projection. These tests probe finite propagators. They supply no rigorous truncation bound, continuum proof, moving-wall estimate or claim about interacting quantum rings.
