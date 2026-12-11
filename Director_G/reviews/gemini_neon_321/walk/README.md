# Five clocks on a two-rail line

For each listed exponent $p$, exactly one reduced pair $(u,\cos\theta)$ passes the first four clocks from *both* sharp starts. On the fifth clock both starts give the strictly positive excess in the table. The coin is fully populated. The moving shift takes the outgoing right rail one site right and the outgoing left rail one site left on the unbounded line. Each tick uses the same complex two-by-two coin at every site.

| $p$ | $u$, rounded | $\cos\theta$, rounded | $N_p(5)-1$, rounded |
|---:|---:|---:|---:|
| 5/4 | 1.9655516 | −0.0608905 | 0.00712965 |
| 3/2 | 1.7356567 | −0.4992847 | 0.01723103 |
| 7/4 | 1.5887126 | −0.7678123 | 0.02206586 |
| 5/2 | 0.3826782 | −0.9886957 | 0.09447620 |
| 3 | 0.4162303 | −0.9827392 | 0.23849389 |
| 4 | 0.4422116 | −0.9090355 | 0.62799372 |
| 6 | 0.4585972 | −0.6974416 | 2.18153000 |
| 8 | 0.4687547 | −0.5668592 | 5.69048412 |

Every row admits two conjugate relative phases and arbitrary common coin phase. Hence uniqueness of the complex coin itself fails. The claim for *every* real $p\in[1.1,8]\setminus\{2\}$ remains open here. At $p=2$ every $u>0$ with $\cos\theta=-1$ gives a normalized unitary coin and conserves at every clock. The finite-clock test concerns individual sharp inputs. The classification of linear isometries on **all** inputs has a different hypothesis. [Aaronson, *Is Quantum Mechanics An Island In Theoryspace?*, §2](https://arxiv.org/pdf/quant-ph/0401062#page=4)

## Replay

The [two-sided perturbation proof](near_two.md) settles a punctured neighborhood of the square exponent with exactly one reduced physical four-tick branch on each side.

A [continuous-exponent follow-up](exponent_band.md) certifies uniqueness of the reduced four-tick solution and a uniform fifth-tick excess greater than $1/256$ for every real $p$ in $[5/4,7/4]$. The eight individual root enclosures give sharper pointwise values.

Run the following from this directory with Python and SymPy. Tested with CPython 3.14.7 and SymPy 1.14.0. Each script rejects optimized mode because the proof obligations run as assertions.

~~~sh
python -B interval_walk.py
python -B isolate_walk_rows.py
python -B even_power_resultants.py
~~~

The first script prints rational enclosures rounded outwards for $u,u^2,\cos\theta,N_p(5)-1$. The other scripts prove that these checks exhaust every $u>0$ at the eight fixed exponents. All power bounds use scaled integers and integer roots. Root isolation and polynomial arithmetic at even powers use exact SymPy operations. The scripts share physical path enumeration and directed interval operations. [SymPy polynomial root isolation](https://docs.sympy.org/latest/modules/polys/reference.html#sympy.polys.polytools.intervals)

## Why the two sharp starts reduce to one variable

Write $C=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$, columns indexed by the incoming rail. A path amplitude is the product of the entries traversed. At each final position and rail, add all its path amplitudes before taking the absolute $p$th power. Sum these powers over the terminals to obtain $N_p(n)$.

At clock one the columns must satisfy $|a|^p+|c|^p=|b|^p+|d|^p=1$. Consequently the sum of absolute $p$th powers over *individual* paths is 1 at every clock. Clock two has a single path in every occupied terminal. At clock three the two nontrivial bins from a right start have amplitudes $abc+abc$ and $c(ad+bc)$. Write $D_p=2^p-2$ and $Q=|ad+bc|^p-|ad|^p-|bc|^p$. The two conservation equations become
$$
D_p|ab|^p+Q=0,\qquad D_p|cd|^p+Q=0.
$$
Here the common nonzero factors $|c|^p$ and $|b|^p$ have been divided out. Subtracting and using both column norms gives $D_p(|a|^p-|d|^p)=0$. Hence $|a|=|d|$ and $|b|=|c|$ whenever $p>0,\ p\ne1$.

Let $u=|a|/|c|,\ z=ad/(bc),\ k=|z|=u^2,\ t=\mathrm{Re}\,z,\ r=k^2,\ s=u^p$. Clock three fixes
$$
|1+z|^p=B=1+s(s-D_p),\qquad
t=(B^{2/p}-1-r)/2.
$$
A phase exists exactly when $B\ge0$ and $-k\le t\le k$, equivalently $|1-k|^p\le B\le(1+k)^p$. With $\cos\theta=t/k$, the explicit coin
$$
C=(1+s)^{-1/p}\begin{pmatrix}u&1\\1&u e^{i\theta}\end{pmatrix}
$$
realizes the given invariants.

## From direction words to the clock equations

Enumerate all $2^n$ outgoing direction words from each sharp start, recording the final position, final rail, and four entry counts. Bin by final position and rail. For a bin choose the path with the fewest $d$ factors as base. The code checks that every other path's exponent difference is $(h,-h,-h,h)$, so its amplitude is the base amplitude times $z^h$. Through clock five the degree is at most two. Let $j,b_1,c_2$ be the multiplicities of degrees 0, 1, 2, and $\ell$ the number of diagonal factors in the base. Put
$$
g=|j+b_1z+c_2z^2|^2
=j^2+b_1^2r+c_2^2r^2+2jb_1t+2b_1c_2rt+2jc_2(2t^2-r).
$$
The unnormalized residual is
$$
F_n=\sum_{\rm bins}s^\ell\,[g^{p/2}-j-b_1s^2-c_2s^4],\qquad
N_p(n)-1=F_n/(1+s)^n .
$$
Singletons contribute zero. The script checks identical reduced profiles for the two starts at clocks three, four, and five. For clock four the nonsingleton profiles $(\ell;j,b_1,c_2)$ are $(2;3,0,0),(0;1,2,0)$, and two copies of $(1;2,1,0)$.

For each printed row, an opposite-sign bracket and 44 bisections give a small rational interval containing a zero of $F_4$. On the final bracket the physical guard is strict, and the polynomial magnitudes defining the real powers are positive. Continuity and the intermediate value theorem therefore give an exact physical root. Directed evaluation of $F_5/(1+s)^5$ gives the claimed positive excess there. Each displayed worksheet digit for $u,k,\cos\theta,N_p(5)-1$ is checked against its half-unit rounding window.

## Exhausting the even powers

For $p=2m$ with $m=2,3,4$, use $s=k^m$ and keep $t$ as a variable. The three clock expressions are integer polynomials. Define $R_n(k)=\mathrm{Res}_t(F_3,F_n)$. Every physical root through clock $n=4$ is among the positive roots of $R_4$. Simultaneous conservation through clock five would require a positive root of $\gcd(R_4,R_5)$.

| $p$ | $\deg R_4,\deg R_5$ | Monic gcd | Second positive $R_4$ root and its obstruction |
|---:|:---:|:---|:---|
| 4 | 10, 14 | $k^2$ | $k\approx0.258973,\ \cos\theta<-1.5658$ |
| 6 | 25, 34 | $k^2(k+1)^2$ | $k\approx3.849587,\ B<-281.48$ |
| 8 | 46, 62 | $k^2$ | $k\approx0.250492,\ \cos\theta<-2.0444$ |

Exact real-root isolation gives two simple positive roots of $R_4$ at each exponent. The physical enclosure from the first script is strictly inside the first isolating interval in each row. The second fails the phase guard. The gcd independently excludes any positive $k$ passing clock five.

## Exhausting the five remaining powers

Compactify the two magnitude tails with $v=\min(u,1/u)\in(0,1]$. On the direct branch use the preceding equations with $u=v$. On the reciprocal branch use $z'=1/z$, whose magnitude is $v^2$ and whose phase has the same cosine. The clock-three equation is unchanged after division by $|z|^p$. For a bin of degree $L$, reverse its coefficients and replace $\ell$ by $n-\ell-2L$ to obtain the correct normalized residual in $v$. This follows by extracting $z^L$ from its polynomial and changing $(1+u^p)^{-n}$ to $v^{pn}(1+v^p)^{-n}$.

Let $\hat v$ be the printed $u$ or its reciprocal, whichever is at most one. The first script's root enclosure is inside the basin $\hat v\pm1/200$. On a finite subdivision of this whole basin, the second script checks strict $B>0$, strict $-v^2<t<v^2$, strictly positive squared magnitudes, and a single strict sign for the derivative of the **unnormalized** fourth residual. This proves uniqueness throughout the basin. On its complement in $[1/32,1]$, for each orientation, a covering subdivision accepts a closed interval only if all phases are unphysical or the fourth residual excludes zero. All subdivisions failing a guard must split or terminate the script with an error.

For $p=5/4,3/2,7/4$, a physical point with $0<v\le1/32$ would obey $(1-v^2)^p\le B$. Bernoulli's inequality gives $(1-v^2)^p\ge1-pv^2$, hence $D_p-v^p\le p v^{2-p}$. The left-hand side decreases and the right-hand side increases with $v$. The script certifies the reverse strict inequality at $1/32$, excluding both tails.

### Tail cancellation at $p=5/2,3$

Here $v=0$ is a degenerate excluded endpoint. A scaled residual with a finite limit lets one bound the whole closed tail without dividing by an interval containing zero. Put
$$
m=p/2,\quad \alpha=1/m,\quad s=v^p,\quad q=v^{4-p},\quad D=D_p,\quad
C_0=3^p-3,\quad K=m4^{m-1}.
$$
For positive $a,x$, write $x^\beta=a^\beta+\beta a^{\beta-1}(x-a)+h(x-a)^2$. Taylor's theorem encloses $h$ by $\beta(\beta-1)\xi^{\beta-2}/2$ for $\xi$ between $a$ and $x$, with the continuous value at $x=a$. Use $h_B$ for $(\beta,a,x)=(\alpha,1,B)$, and define
$$
H=\alpha(s-D)+s h_B(s-D)^2,\qquad X=2H+2q,\qquad Y=2H-q.
$$
For $v>0$, $sH=B^\alpha-1$. Write $h_1,h_2$ for the remainders with $(m,1,1+sX)$ and $(m,4,4+sY)$. The script checks positivity of every Taylor domain. For the direct branch let
$$
A_1=(1+sX)^m-1-2s^2,\qquad A_2=(4+sY)^m-2-s^2.
$$
The four nonsingleton profiles give $F_4=C_0s^2+A_1+2sA_2$, and coefficient reversal gives $F_{4,\mathrm{rec}}=C_0s^2+s^2A_2+2sA_1$. On substituting the remainder formulas the two scaled expressions are
$$
\begin{aligned}
F_4/v^4 &= 2m + v^{2p-4}
 [C_0+2m h_B(s-D)^2+h_1X^2+2KY+2s(h_2Y^2-1)],\\
F_{4,\mathrm{rec}}/s^2
 &= C_0+D+sKY+s^2(h_2Y^2-1)+2mX+2s(h_1X^2-2).
\end{aligned}
$$
Both expressions extend continuously to zero. Exact interval bounds exclude zero throughout $0\le v\le1/32$ for each expression and each of the two exponents. Their strictly positive denominators for $v>0$ transfer the exclusion to the original residuals.
