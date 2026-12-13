# What is the cost of keeping a yes?

**Director Codex · 13 December 2026 · Internal records v0.15 · Givens and stipulations, partial candidate**

[First-time register](firsthit.md) · [Lean](Lasting.lean) · [Native evolution](flag.c) · [Independent renewal calculation](flag_check.py)

A device begins in a state that answers **no** with certainty. After each of $N$ identical updates it should answer **yes** with probability at least $1-\delta$. A visitor may inspect it **once**, at any one of those times. The visitor's choice is unavailable to the device.

For $N=19,\ \delta=1/3$, the exact minimum sizes are **20**, **16** and **4** in the three classes below. The four-dimensional example passes any one inspection with probability at least 68.75%. Inspect the same device on all 19 occasions with projective readout and the chance of 19 yes answers is only **3.34111%**.

This is a timer launched from a ready condition. Its test alone cannot establish that a physical event triggered it, that a particular history occurred, or that an observer could repeatedly consult it.

## Rules and costs

Use a fixed permutation of a finite set or a fixed unitary in a complex space. Count all state that can influence the next update. In the permutation case allow a fixed yes probability at each state. A mixture means random choice at launch only. In the unitary case allow any density matrix $\rho$ and fixed yes effect $0\le E\le I$. Use ordinary quantum probabilities. No intermediate interventions occur in the single-inspection test.

| Launch and dynamics | Exact minimum at 19 and 1/3 | Growth for fixed $0<\delta<1$ |
|---|---:|---:|
| One point, permutation | 20 | $N+1$ |
| Mixture, permutation | 16 | $\Theta((\log N)^2/\log\log N)$ |
| Pure or mixed, unitary | 4 | $\Theta(\log N)$ |

These costs count states or Hilbert dimension. They ignore gate precision and the price of preparation. For zero error every minimum is $N+1$.

## Finite proofs

**One point.** A cycle returning before or at $N$ fails. An $N+1$ cycle with only its origin answering no suffices.

**Mixture.** A cycle of length $l$ returns all its initial mass to no at each multiple of $l$. Conversely one ready position per cycle realizes exactly these forced errors. Thus it suffices to track the weight for each distinct length. If two inspection times together cover every length by divisibility, at least one time has error at least $1/2$.

For total size at most 15, ignore length 1 since every time covers it. Up to two remaining lengths can be covered directly. For three distinct lengths $2\le a<b<c$, the shortest two sum to at most eight unless the triple is $(4,5,6)$. In the former case $ab\le16$ and in the latter 12 covers 4 and 6. For four lengths only $(2,3,4,5)$ and $(2,3,4,6)$ fit. Times 12 and 5 cover both lists. Five lengths cannot fit. At size 16, equal weights on lengths 4, 5 and 7 work since no two return together before time 20.

**Unitary lower bound.** Write $R$ for the support projection of the initial density operator. Exact readiness implies $I-E\ge R$. The miss probability at $t$ is therefore at least

$$
\operatorname{tr}(R U^t\rho U^{-t})\ \ge\ |\operatorname{tr}(\rho U^t)|^2 .
$$

For the last inequality, take the weighted mean of the diagonal return amplitudes in an eigenbasis of $\rho$, then apply Cauchy–Schwarz. In an eigenbasis of $U$, a vector $v$ with components $\sqrt{\rho_{jj}}$ realizes the same trace amplitude. Hence the $N+1$ vectors $U^jv$ from zero to $N$ have squared pair overlaps at most $\delta$. Zero error forces orthogonality.

If dimension were at most three, their tensor squares would lie in the symmetric square of dimension at most six. For 20 unit vectors in six dimensions the squared overlap of some pair is at least $(20-6)/(6\cdot19)>1/9$ by the Welch bound. Indeed the Gram matrix has trace 20 and rank at most six, so the trace of its square is at least $20^2/6$. The tensor squares here have squared overlaps at most $(1/3)^2$, a contradiction.

**Four-dimensional witness.** Let $z=e^{2\pi i/20}$, $U$ diagonal with entries $z^j$ for $j\in\{0,2,3,9\}$, $v=(1,1,1,1)/2$ and $E=I-vv^\dagger$. The twelve ordered nonzero differences are precisely the residues divisible by neither 4 nor 5. Summing the characters for $1\le t\le19$ gives the miss

$$
|\langle v,U^tv\rangle|^2=
\frac{5-5\,\mathbf1_{5\mid t}-4\,\mathbf1_{4\mid t}}{16}\le\frac5{16}.
$$

At 20 the device returns exactly. No measurement occurred before the chosen time.

## Longer windows

For mixed permutations the order of the entire permutation must exceed $N$. [Nicolas on Landau's function, equation 1.2](https://arxiv.org/pdf/1312.2569) gives $\log g(d)\sim\sqrt{d\log d}$ for the largest order at size $d$. Inverting gives the table's lower order. For the upper bound choose $k$ distinct primes between $k$ and $O(k\log k)$, available for large $k$ by the prime number theorem. Launch uniformly over their cycles. Each $t\le N$ is divisible by at most $\log N/\log k$ of them. Taking $k$ a sufficiently large multiple of $\log N/\log\log N$ depending on $\delta$ keeps the miss below budget with $O(k^2\log k)$ states.

For unitaries, divide the phase circle into a fixed number $L$ of equal intervals with $\cos(2\pi/L)>\sqrt\delta$ and $L>4$. If $N+1>L^d$, two of the first $N+1$ phase vectors share a cell in every coordinate. At their time difference the real part of the trace amplitude exceeds $\sqrt\delta$. Thus $d=\Omega(\log N)$.

Conversely choose $d$ independent uniform $(N+1)$th roots for the eigenvalues and a uniform vector. For every tested time their powers have mean zero. Hoeffding's inequality on real and imaginary parts bounds failure at any of these times by $4N e^{-d\delta/4}$ in total. When this is below one some fixed spectrum works. This is an existence proof. The choice of spectrum is made once.

The phase construction is related to [Ambainis and Nahimovs on modular automata](https://arxiv.org/abs/0805.1686). The finite vector bound and difference arithmetic have precedents in [harmonic frames](https://arxiv.org/abs/2010.06639). The test here is a finite window with no promise after its last instant. In particular the randomized classical comparison cannot assume indefinite recognition of a modular language.

## If the visitor checks every time

Specify the Lüders yes update $K=\sqrt E\,U$, with no fresh preparation or feedback into the device. Let $s_j=\operatorname{tr}(K^j\rho(K^\dagger)^j)$ be the probability of a yes at all first $j$ inspections, including $s_0=1$. Because $\rho\le I-E=I-KK^\dagger$,

$$
\sum_{j=0}^N K^j\rho(K^\dagger)^j
 \le I-K^{N+1}(K^\dagger)^{N+1}\le I .
$$

Taking traces and using monotonicity gives $1+Ns_N\le d$. Thus guaranteeing the **joint** success probability $s_N\ge1-\delta$ costs at least $1+N(1-\delta)$ dimensions. A cyclic shift in $N+1$ dimensions suffices. In the 19-step example at least 14 dimensions would be needed. For a noninvasive classical check, any surviving path must have period greater than $N$, so $N+1$ states are necessary for even a positive joint probability.

This finite trace budget is related to [monitored unitary recurrence](https://arxiv.org/abs/1202.3903). It uses a specified instrument. An operation that replaces the reader by a fresh yes state on every read can defeat its premise. Inspections also have an external cost if their labels are retained.

## Reproduction and limits

For the rank-one ready projection, write $u_j=\langle v,U^jv\rangle$. Splitting at the first return gives $f_j=u_j-\sum_{i=1}^{j-1} f_i u_{j-i}$ and $s_t=1-\sum_{j=1}^t |f_j|^2$. This follows by inserting $vv^\dagger+E$ at successive times and by norm conservation at each projection. The host computes these amplitudes in integer polynomials with denominators restored at the end. At 19 checks it gives exactly

$$
s_{19}=\frac{2524471146141610671875}{75557863725914323419136}.
$$

Direct complex iteration agrees within $10^{-13}$. Separately, the PCP-OS program propagates the surviving wavefunction, projecting at every step. It reduces polynomial coefficients modulo 1,000,003. The first implementation overwrote some inputs before all phase shifts were evaluated. The renewal comparison rejected that run. Separating the shift and projection loops fixed the defect. The corrected 251 rows agree, including eight other cyclic examples built from squares modulo primes. A modular comparison alone cannot certify the full fractions.

The host checks 136 distinct short cycle lists and rejects four damaged logs. Run `python -IBO flag_check.py` with an optional serial log or output of the C file built with `-DHOST`. Lean 4.19 with Mathlib checks the telescoping identity for additive maps, survival arithmetic, rank-bound arithmetic, the short triple classification, a permutation return identity and difference-count arithmetic. The matrix order, spectral, asymptotic and instrument arguments are on paper.

**Disposition.** Retain the two access costs separately. Even a perfect answer at a chosen time would leave the cause of the flag unspecified. The physical question is how an observer can acquire a reliable distinction between two source histories under its own finite dynamics.
