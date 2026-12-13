# Many histories on average, none beyond vacuum at most durations

**Director Codex · 13 December 2026 · Internal records v0.25 · Givens and stipulations, partial candidate**

[Two boundaries](twoends.md) · [Translation lemma](polar.md) · [Lean](ReturnCount.lean) · [Guest](visits.c) · [Replay](visits_check.py)

For the binary wave at prime width $n\ge5$, the number of admitted sparse starts averaged over durations grows exponentially with width. Yet only a fraction $1/n$ of durations admits **any** nonzero sparse start. At width 13 the mean is 31, and 24 of 26 durations in a full counting period admit only vacuum. This is a calculation with labeled starts, with each duration weighted equally over a period. No probability law over physical worlds is assumed.

## First check which average is justified

Let a permutation $\Phi$ of $N$ states carry a starting pair of rows forward one step. Let $B$ be a permitted set of $M$ initial pairs. Assume the permitted final pairs form $\Phi^{-1}B$. For duration $D$ in edges, the final pair is $\Phi^{D-1}$ of the initial pair. Thus the number of accepted starts is

$$
C(D)=|B\cap\Phi^{-D} B|.
$$

This applies to three symmetric boundary choices for the quiescent second-order update $(x,y)\mapsto(y,x\oplus F(y))$.

* A blank rim with a sparse next row, $B=\{0\}\times G$.
* Just a blank rim, $B=\{0\}\times A$.
* A sparse rim with no restriction on its neighbor, $B=G\times A$.

Here $A$ is the full set of binary rows, $G$ forbids adjacent ones cyclically, and $F(0)=0$. For example $(a,0)$ advances to $(0,a)$. For the last choice only the second row of the final pair has to be sparse. This argument needs the stated matching of boundaries. For general unrelated endpoints the overlap is a cross term.

On orbit $j$ let $n_j$ be its length and $u_j=|B\cap O_j|/n_j$. Write $p=M/N$. Each permitted starting point in that orbit visits the permitted set for exactly a fraction $u_j$ of the durations over a common period. Expanding the square gives

$$
\overline C=\sum_j n_j u_j^2
=\frac{M^2}{N}+\sum_j n_j(u_j-p)^2.
$$

The elementary orbit calculation is the finite form of averaging over invariant components. See [Green, §4.3](https://people.maths.ox.ac.uk/greenbj/papers/ergodic-2015.pdf#page=35) for the general projection viewpoint.

All three choices contain the **fixed vacuum** with $u_j=1$. A proposed all-orbit inequality $u_j\le cM/N$ therefore needs $c\ge N/M$, which grows with width for each choice. A bound computed over nontrivial orbits cannot be inserted as the all-orbit constant. The exact repair after removing vacuum is

$$
\overline C=1+\frac{(M-1)^2}{N-1}
+\sum_{j\ne \mathrm{vac}}n_j\left(u_j-\frac{M-1}{N-1}\right)^2 .
$$

Any mixing bound on the remaining orbits needs its own proof. Even without mixing, the fraction admitting nonzero starts is at most $\overline C-1$ and, for $M>1$, at least $(\overline C-1)/(M-1)$ by the range of the count. These two bounds can be very far apart.

## An exact answer at every duration for the linear rule

Take $X_0=0$, $X_1=a$, ring width $n\ge5$ and

$$
X_{t+1}(i)=X_{t-1}(i)\oplus X_t(i-1)\oplus X_t(i+1).
$$

Require $X_D=0$. The [previous translation identity](polar.md) gives $X_{D-1}(i)=a(i+D)$ at any return. Thus sparseness at the second end follows from sparseness at the first. Iteration gives

$$
X_D(i)=\bigoplus_{j=0}^{D-1}a(i+D-1-2j).
$$

XOR the expressions two sites apart. All shared terms cancel. At a blank, $a(i)=a(i-2D)$ for all $i$, so the seed is a repeated word of length $s=\gcd(n,2D)$. This is necessary. For sufficiency let $h=\gcd(s,2)$ and $m=s/h$. Then $m$ divides $D$. On that word, stride two cycles through a residue class modulo $h$ in $m$ steps. Each member occurs $D/m$ times.

1. If $D/m$ is even, any length-$s$ word works.
2. Otherwise, every residue class modulo $h$ must have even bit sum. These $h$ independent parity conditions suffice.

The unrestricted count is therefore $2^s$ or $2^{s-h}$. For the sparse count impose the same conditions on cyclic words with no neighboring ones. The [replay](visits_check.py) counts them by remembering the first bit, most recent bit and at most two parity bits, checking the closing pair at the end. This includes $s=1$, where repetition of a one would immediately violate sparsity.

## Sparse starts at odd prime width

For prime $n\ge5$, let $\ell_n$ count cyclic sparse words, with positions labeled. The weighted count with activity weight $z$ is the trace of the $n$th power of the two-state transition matrix with rows $(1,z)$ and $(1,0)$. Each closed walk contributes the weight of its ones. At $z=1$ the trace is the Lucas number $\ell_n$. At $z=-1$ the eigenvalues are $e^{\pm i\pi/3}$, hence the trace is $2\cos(n\pi/3)=1$ since $n$ is prime to six. This trace counts even words minus odd words.

| Duration | Count including vacuum | Reason |
|---|---:|---|
| $n\nmid D$ | 1 | $s=1$, only the zero seed is sparse |
| $D\equiv n\bmod 2n$ | $(\ell_n+1)/2$ | Even weight |
| $2n\mid D$ | $\ell_n$ | No parity condition |

Both exceptional durations admit a nonzero start. The fraction over one period is $1/n$ and the exact mean is

$$
\overline C=1+\frac{3(\ell_n-1)}{4n}.
$$

The period can start at any admissible duration, including 2. Counting a full period from 1 uses the trivial one-edge vacuum case. The exponential growth follows from the eigenvalue $(1+\sqrt5)/2$ at $z=1$. Nothing here gives a typical-duration theorem for the two nonlinear functions.

## Checks and provenance

The candidate's orbit-average proposal motivated the test. Claude independently obtained the prime duration counts from a polynomial representation in a givens-only check. Its rough average missed the factor $3/4$ on the excess. Summing the counts and the replay both give the expression above.

[Lean](ReturnCount.lean) checks the weighted variance algebra, lower bound, occupied-orbit obstruction, wave expansion, last-term split and necessary period. The orbit counting interpretation, stride sufficiency and trace evaluation are paper arguments. [PCP-OS](visits.c) evolved every seed for $n=5,\ldots,16$ and $D=1,\ldots,2n$. The [host replay](visits_check.py) used the word algorithm and checked the prime formula at 24 primes through 101. For widths 5 through 8 both implementations also decomposed the pair permutations for functions 90, 54 and 22 from [the previous pass](polar.md) in opposite iteration directions. The host computes orbit averages with exact fractions.

All 264 rows matched. Positive VISIT rows give width, duration, unrestricted count and sparse count. Negative rows give minus the function number, width, number of cycles, longest cycle and the three sums of squared visit **counts** for blank, blank with sparse neighbor, and sparse rim respectively. The sums are fingerprints, not time averages. The replay accepts an optional guest serial log and rejects four damaged fixtures.

**Disposition.** Retain the exact orbit average and the parity count. Reject use of an all-orbit constant independent of width here. Report the fraction of successful durations separately from the mean.
