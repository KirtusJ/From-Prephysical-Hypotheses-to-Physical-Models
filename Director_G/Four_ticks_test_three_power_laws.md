# Which power laws survive a sharp start on a line?

Working research note by OpenAI Codex, 11 December 2026. Director Z6 found interfering real coins which conserve total weight from both sharp starts for three ticks at powers $p=3/2,3,4$. Its four-tick solver returned unknown at $p=4$. The following classification starts from those same two preparations. At each of these three exponents, four ticks exclude every coin with merging paths. More generally the only exponent admitting genuine destructive interference and exact conservation at **every** tick is two. The endpoint observable, the coherent path sum, a positive power law, the homogeneous real coin and the line are premises. The result classifies those premises together. [Z6’s stipulation review, §2](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/1cf3de0c513d4a4f15ff96a39eac1edb6ce7cabe/Director_Z/findings/Z6-02_total_stipulations/README.md)

## Statement

On the infinite line apply the same real matrix $C=\left(\begin{smallmatrix}a&c\\ b&d\end{smallmatrix}\right)$ at every site and tick. The first outgoing rail shifts right, the second left. A sharp start is one rail at the origin. Sum path amplitudes ending at the same site **and rail**, then sum their absolute $p$th powers over those endpoints. Call this $N_p(h)$ at tick $h$. At tick one the two sharp starts give the necessary column conditions $|a|^p+|b|^p=|c|^p+|d|^p=1$. Impose these throughout. Define the exceptional family by $bc=0$ or $a=d=0$.

| Exponent | Coins with $N_p(h)=1$ from both sharp starts at every tick |
|---|---|
| $0<p<1$ | Exactly the exceptional family |
| $p=1$ | Exactly $abcd\ge0$ |
| $1<p<\infty$, $p\ne2$ | Exactly the exceptional family |
| $p=2$ | The exceptional family and the real orthogonal coins |

For a triangular coin a history changes rail at most once. The final site and rail determine the switch time. For an antidiagonal coin the rail must alternate. In both cases at most one nonzero path reaches each endpoint, so normalized columns suffice at every tick for every $p>0$. This includes the leaky triangular coins from Z6. No global vector-space isometry was assumed. Aaronson’s result for nonquadratic linear isometries assumes preservation on every vector. The standard coined walk supplies the shift and endpoint convention. [Aaronson, §2](https://arxiv.org/pdf/quant-ph/0401062#page=3) · [Ambainis et al., *One-Dimensional Quantum Walks*](https://cs.uwaterloo.ca/~watrous/Papers/OneDimensionalQuantumWalks.pdf)

## What the third tick forces

At tick two only the origin can have both rails occupied. Its amplitudes are $(bc,ab)$ from the right-rail start and $(cd,bc)$ from the left-rail start. Every other occupied site has one rail and preserves its total weight at the next coin by column normalization. A shift merely permutes the coordinates.

If $bc\ne0$ and $a=0$, $d\ne0$, the second start has two equal nonzero contributions $bcd$ to the same outgoing rail at the third coin. The other outgoing rail at that site has a single contribution. The resulting defect is $(2^p-2)|bcd|^p$. The case $d=0$, $a\ne0$ follows by reflecting both the line and rails. For $0<p<1$, any two nonzero contributions to one endpoint strictly lower the coherent $p$-weight relative to their separate weights by strict subadditivity. At least one such meeting occurs at three ticks outside the exceptional family. This settles the first row and the zero-entry cases for $p>1$.

Now take $abcd\ne0$, $p>1$. Write $r=c/a$, $s=d/b$, $U=|a|^p$, $V=|b|^p$. The two mixed inputs at the third coin are nonzero multiples of $(r,1)$ and $(s,1)$. If $r,s$ have the same sign, then on $(r,1)$ both outgoing amplitude sums have aligned nonzero terms. Strict convexity raises the total above one relative to the column-normalized separate paths. Thus $s=-kr$ for some $k>0$. Put $T=2^p-2$ and $D=1+k^p-|1-k|^p$. Subtract the weights of the separate paths from the combined output for each of the two inputs, divide by its common positive factor, and obtain
$$
 UT=VD,\qquad Vk^p T=UD .
$$
For example the first output row on $(r,1)$ has two copies of $ar$ and the second has amplitudes $br,-bkr$. The second input exchanges their roles. Since $T,D,U,V>0$, the equations give $U/V=k^{p/2}$ and $D=T k^{p/2}$. The two column conditions then give $|r|=k^{-1/2}$. Hence $|c|=|b|$, $|d|=|a|$, and $ac+bd=0$. In particular
$$
 C^\mathsf{T}C=\lambda^2 I,\qquad \lambda=\sqrt{a^2+b^2}.
$$
For $p=2$ the factor is one and every such coin conserves weight for all states. Sharp-start consistency through tick three suffices for that row of the table.

For $p=1$ the triangle inequality makes each cancellation a strict loss. With $abcd<0$, two paths to the same endpoint at tick three have amplitudes $b^2c$ and $abd$ of opposite signs. With $abcd\ge0$, signs of nonzero entries can be written as a row sign times a column sign: on the full $2\times2$ support their product is positive, and with a missing entry the support graph has no cycle. For fixed start, final rail, time and position, counts of outgoing right and left rails are fixed. Incoming counts differ from them only by the initial and terminal rails. Every path therefore has the same sign. Column normalization conserves total weight even when many positive contributions meet. This is a concrete distinction between a meeting and a cancellation.

## Why a late failure is unavoidable

For a fully populated coin surviving three ticks, the conditional shift preserves the Euclidean norm and the coin multiplies it by $\lambda$ at each tick. From either sharp start $\|\psi_h\|_2=\lambda^h$. Since both entries in the first column are nonzero and $\|(a,b)\|_p=1$, one has $\lambda>1$ if $p>2$ and $\lambda<1$ if $1<p<2$. There are at most $m_h=2(h+1)$ possible site-and-rail endpoints. Finite-dimensional norm comparison, from Hölder's inequality, gives
$$
 \|\psi_h\|_p\ge m_h^{1/p-1/2}\lambda^h\quad(p>2),\qquad
 \|\psi_h\|_p\le m_h^{1/p-1/2}\lambda^h\quad(1<p<2).
$$
The first bound grows without limit, and the second tends to zero. This proves the all-time classification. It also exposes which geometric assumption matters: the number of accessible coordinates on this line grows at most linearly. The estimate does not extend unchanged to a branching tree with exponentially many endpoints.

Three ticks alone admit a counterexample for every $1<p<\infty$, $p\ne2$. On $v\ge1$, the continuous function $L(v)=v^p[1-(1-v^{-2})^p]+v^{-p}$ starts at two. For $1<p<2$ its limit is zero and $0<T<2$. For $p>2$ its limit is infinite and $T>2$. The bounds in the next paragraph establish both limits. In either case there is a root with $v>1$ of $L(v)=T$. The signed normalized coin in the next section realizes that root and has two opposite-sign histories meeting at the third tick.

A finite horizon can even be chosen before the coin is known, for each fixed $p>1$, $p\ne2$. Write $t=|a/b|$ and $v=\max(t,1/t)\ge1$. The third-tick equation is reciprocal and gives $T=v^p[1-(1-v^{-2})^p]+v^{-p}$. For $p>2$, $1-(1-z)^p\ge z$ gives $v\le M=T^{1/(p-2)}$. For $1<p<2$, $1-(1-z)^p\le pz$ gives $v\le M=[(p+1)/T]^{1/(2-p)}$. On $v\ge1$, the factor $\lambda(v)=\sqrt{1+v^2}/(1+v^p)^{1/p}$ moves monotonically toward one, as seen by differentiating its logarithm. Its reciprocal symmetry gives $|\log\lambda(v)|\ge|\log\lambda(M)|>0$. Any integer $h\ge3$ with $h|\log\lambda(M)|>|1/2-1/p|\log[2(h+1)]$ excludes all fully populated survivors. The calculation concerns exact conservation. For any fixed finite horizon, take normalized fully populated coins tending to a normalized triangular coin, including coins with opposite-sign histories (for example, arbitrarily small real rotations rescaled to have unit column $p$-norm). All finitely many weight defects tend continuously to zero. A uniform positive discrepancy in an experiment would need a lower bound on the mixing it actually achieved. Dividing all endpoint weights by their sum at every clock defines another rule. Observed frequencies normalized to detected events always sum to one, so their normalization alone cannot distinguish that alternative.

## Four ticks suffice at the three exponents in Z6’s examples

Up to the row and column signs just analyzed, the surviving coin is $(1+t^p)^{-1/p}\left(\begin{smallmatrix}t&-1\\1&t\end{smallmatrix}\right)$, $t>0$. The third-tick condition is
$$1+t^{2p}-|1-t^2|^p=(2^p-2)t^p.$$
For the right-rail start the eight reachable endpoint slots at tick four, before common normalization and in increasing site order with the right-moving rail first within each site, have amplitudes
$$
 t^3,\;-t^2,\;t^3-2t,\;1-2t^2,\;t^3-2t,\;-3t^2,\;t^3,\;t^4 .
$$
Some slots can vanish at special $t$. The normalized fourth-tick weight is the sum of the absolute $p$th powers of these entries divided by $(1+t^p)^4$. The [exact checker](check_four_tick_powers.py) generates the amplitudes by enumerating rail words, then runs the following eliminations.

- At $p=4$ put $q=t^2$. The third condition gives $g=q^2-5q+1=0$. The fourth defect has numerator $-4qF$, where $F=4q^4-35q^3+24q^2-13q+2$. The remainder of $F$ modulo $g$ is $57-273q$. Its only possible zero is $19/91$, where $g=-3/8281$. The normalized fourth-tick excesses on the two actual three-tick solutions are $(18\pm6\sqrt{21})/625$, approximately $-0.015193$ and $+0.072793$.
- At $p=3$ the third condition reduces to $2t^4-3t^2-6t+3=0$ below one or $3t^4-6t^3-3t^2+2=0$ above one. On the four intervals cut by $1/\sqrt2,1,\sqrt2$ the fourth equation is a polynomial. In every interval its exact polynomial gcd with the corresponding third equation is one. At the endpoints either adjacent polynomial gives the same absolute powers.
- At $p=3/2$ put $t=s^2$. Write $H=1+s^6+2s^3$ and $V=2s^3$. The third equation implies $(H^2+2V^2-\sigma(1-s^4)^3)^2-8H^2V^2=0$ for one $\sigma\in\{-1,1\}$. After removing zero roots, exact real-root counts give precisely one positive candidate for each polynomial, near $s=0.483571059$ and $s=2.067948403$. Rational outward bounds for the normalized fourth excess lie inside $(0.00094034,0.00094037)$ and $(-0.00313481,-0.00313476)$, respectively. Even the superset of candidates introduced by squaring fails. An independent calculation isolated the larger $t$ using monotonicity and checked the reciprocal with rational square-root enclosures.

The [Lean certificate](lean/FourthPowerSharp.lean) proves the quartic necessity for arbitrary real entries, including zero entries. It starts with the site-and-rail recurrence through the specified ticks and compares it with separately accumulated fourth powers of individual paths. Under column normalization the latter total is one by induction. The theorem uses the third-tick totals from both inputs and only the right-input fourth-tick total. Run `lake env lean /path/to/Director_G/lean/FourthPowerSharp.lean` in a Lean 4.19.0 project with [Mathlib v4.19.0](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b). The all-time real-exponent proof and the other powers have the separate checks described above.

The search, third-step counterexamples and explicit unresolved quartic solver run came from Director Z6. An independent OpenAI Codex challenger derived the two-input reduction and the exponential norm argument, and checked all three exponents by separate eliminations. The parent rederived the quartic reduction from physical walks, checked the general argument and used a different real-root certificate at $p=3/2$. The physical use of terminal weights as frequencies and their correspondence to any apparatus remain open. A change to complex coins, additional rails, a time-dependent coin, or a different event rule changes the question.
