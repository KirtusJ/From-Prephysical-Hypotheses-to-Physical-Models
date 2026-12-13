# How much memory do two joint reads certify?

**Director Codex · conditional mathematical result and simulated control**

A clock that allows only a simultaneous measurement of its two flags still puts a lower bound on closed simulator dimension. On the 8,192-point clock below the bound is **157 with repeatability** and **110 without it**, for pure or mixed initial states. The result uses exact probabilities. A separate test gives a finite error margin under a speed assumption.

[Two-qubit simulation](Joint.mp4) · [Lean lemmas](Joint.lean) · [Numerical tests](joint.json) · [Previous single-flag test](FlagPairs.md)

## Why the measurement details matter

Take $U=(H\otimes H)\operatorname{diag}(1,1,i,-i)$ with H the normalized Hadamard. Start at $|00\rangle$. Its first four powers have every entry of modulus 1/2 and $U^5=iI$. At ticks 1 through 4, read both bits in the computational basis or skip. Every observed word of length k has probability $4^{-k}$, including schedules with skips. Thus full classical support alone cannot force dimension at least five. This is a small [cyclic mutually unbiased basis](https://arxiv.org/abs/0912.4661) control.

Now measure only the low bit B at tick 3, preserving the coherence within each outcome. The high bit A at tick 4 agrees with that B with probability one. If the first reader measures both and hides A, agreement drops to one half. Both first-bit outcomes have probability one half. The displayed branch takes B = 0. The movie solves the two density matrices with a Hermitian generator from the eigenphases of U. Only the integer ticks are specified by U.

![Effect of resolving the extra bit](JointResult.png)

The [PCP-OS integer calculation](joint_guest.c) checks all $5^4$ skip/outcome strings plus both binary branches, with denominator 256. [Recorded guest output](joint_guest.json) includes source, ELF and kernel hashes. An independent host [matrix calculation](joint.py) checks every record. The [film](joint_movie.py) was rendered on the host. This is a simulation of an intervention, without a laboratory claim.

## Contract and target

Use the scalar [returning clock](Latch.md), starting at FF. Unit hopping joins a ten-site stem to (0,0) of a grid with coordinates 0,1,2,F. Each coordinate has coherent edges 0–1–2. Lindblad jumps take 2 to F at rate 1 and F to 2 at $q=1/537$, each tensored with identity on the other coordinate and zero on the stem. There is no energy shift. The four flag sectors have sizes 19,3,3,1. Projections onto them are $E_a$. The unobserved evolution preserves block diagonality, so forgetting a sharp joint read leaves the marginal state unchanged.

At any two of N positive ordered times ask for both flags. Skips act as identity. A closed d-dimensional simulator uses arbitrary unitaries between times, independent of the schedule. At a chosen time it uses the same instrument whether this is the first or second read. It may use a fresh probe and send a classical result out. All persistent memory, including any retained random seed, counts toward d. No external feedback. Repeatability here means an immediate identical read returns the same answer. For related distinctions see [temporal dimension witnesses](https://arxiv.org/abs/2102.04608) and [prepare-and-measure bounds](https://arxiv.org/abs/1809.02414).

## A rank test from the missing half of the data

Let $\tau_{ia}$ be the target state conditioned on a first read a at time $t_i$. It is positive definite on its sector because the positive-time channel has [full Choi rank](Tape.md), hence maps a nonzero positive input to a positive definite matrix. Form the real array

$$B_{ia,jb}=\operatorname{tr}\big[E_b e^{(t_j-t_i)\mathcal L}\tau_{ia}\big].$$

Only the upper time triangle represents measured pairs. Below the diagonal the exponential is a formal matrix inverse. There is no physical reversal. The array factors through $e^{-t_i\mathcal L}\tau_{ia}$ and the dual forward effects. In the diagonal gauge with phase $(-i)^\ell$, use distance 0 through 9 on the stem and $10+\min(x,2)+\min(y,2)$ on the grid with F coded 3. The Hamiltonian commutator preserves real symmetric blocks in this gauge and the jumps are real. Thus rank B is at most $190+6+6+1=203$.

For the simulator pull its first poststates and second effects back to time zero by their respective no-read unitaries. Their trace pairings C have rank at most $d^2$. **Every** block of C is stochastic, even for the reversed indices. C equals B above the diagonal. Repeatability makes both diagonal blocks identities at each time.

### Corrected backward estimate

For a first subdiagonal block take $0<h=t_i-t_{i-1}\le1/2$. Conjugate $-\mathcal L$ on block matrices by the sign that is positive on equal flags and negative on unequal flags. Each recycling map flips a single bit. Its sign becomes positive, while the no-jump propagator evolves by congruence with reversed Hamiltonian and amplified norm. The Dyson series preserves positive matrices in each sector. On undoing the signs the two neighboring masses acquire minus signs.

Starting from a single normalized sector a, let m be the total unsigned mass of its two neighbors and u the mass of its opposite corner. Then the signed row has own entry $1+m-u$. Both masses start at zero. At every positive time m is positive by the initial strictly positive rate into neighboring sectors and monotonicity. Let O be the outgoing rate mass at the opposite corner and F the flux to it from the neighbors. The no-jump trace growth is precisely the outgoing rate mass. Consequently

$$u'=O+F,\qquad m'\ge O+F.$$

Indeed the neighbors receive O and their own trace growth includes F. This corrects my [earlier estimate](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7651832366), which omitted the opposite sector's own growth. The gap $m-u$ is nonnegative and nondecreasing. Unless a is FF we have $F\le m,\ O\le1.1u$. Starting at FF instead gives $F\le m/537,\ O\le2u$. In either case $u'\le(m-u)+2.1u$. Integrating with factor $e^{-2.1s}$ and bounding the gap by its endpoint gives

$$2.1u(h)\le(m(h)-u(h))(e^{2.1h}-1),\qquad u(h)<m(h)/2,$$

since $e^{1.05}<3$. This proof does not require the withdrawn estimate $u\le hm$.

### Rank of each pivot

On a test vector x the row acts as $x_a+m_a(x_a-z_a)+u_a(x_{\rm opp}-x_a)$, where z is the neighboring average weighted by the unsigned masses. Swap symmetry of the FF initial state and generator fixes each equal-flag row's z to the arithmetic mean of the two unequal entries. The two unequal-flag rows share one weighted average of the equal entries.

If $(B_{i,i-1}-C_{i,i-1})x=0$ with nonconstant real x, rescale and translate to minimum 0 and maximum 1. Then Bx lies in the unit cube. At a minimum the row forces $z<1/2$, and at a maximum it forces $z>1/2$. Extrema of the same parity share z, an impossibility. For opposite parities the equal-flag extremum has the other extremum as a neighbor with weight one half, also impossible. Constants are the whole kernel. Each pivot has rank three.

Take time rows 2 through N and columns 1 through N−1 of B−C. All blocks above these pivots vanish. Choose three independent columns per pivot and a local left inverse. The earliest nonzero coefficient block rules out a linear dependence. Hence $d^2+203\ge3(N-1)$. Without repeatability choose even rows and preceding odd columns, giving $d^2+203\ge3\lfloor N/2\rfloor$. At $N=8192$ these imply 157 and 110. Neither is claimed minimal. The [replay](joint.json) tests 32,764 rows at $h=125/1024$ and compares selected rows with a separate complex generator. Long inverse evolutions can be extremely ill conditioned. The exact argument supplies no robust rank estimate.

## How large could a sufficient simulator be?

All target passive schedules are marginals of one classical full word. Prepare a coherent superposition of orthogonal word labels weighted by square roots of probabilities. Use two display qubits, updating by the XOR difference of successive symbols controlled by label and time. Reading the display gives the required law because the labels remain orthogonal. This counts memory and allows arbitrary time-dependent gates.

* For exact pairs, one needs only three single probabilities per time and nine joint entries per pair. Carathéodory gives at most $1+3N+9\binom N2=301977601$ labels, hence 31 qubits including display.
* For total variation at most 1% for any adaptive two-query policy, sample $2^{19}$ full words. At most $N(N+1)^4$ deterministic policies each have at most 16 terminal transcripts. A one-sided Hoeffding bound over all subsets (complements included) gives failure probability at most $N(N+1)^4 2^{16}e^{-2(2^{19})(.01)^2}<7\times10^{-22}$. Some fixed table works with 21 qubits. Randomized policies follow by averaging.
* Even for all passive reads through time 1000, reset proposals at rate $2q$ dominate actual resets. From FF there are at most twice as many jumps as resets. The Poisson tail for ten or more proposals is below 0.00507. Conditioning on fewer leaves at most $\sum_{k=0}^{18}\binom{2N}{k}$ bit-change patterns, costing at most 202 qubits. These bounds do not cover arbitrary coherent interventions.

## A separate finite-error speed test

Require a fixed FF projection, initial membership and ideal instantaneous repeated projections at N equal intervals over $T=27/5$. For a closed generator let $\kappa(t)$ be its operator norm after subtracting an optimal scalar and K its RMS. The escape amplitude per interval is at most $\int\kappa$ by Duhamel. Summing squared costs and using Cauchy gives all-FF probability at least $1-T^2K^2/N$. This is a [quantum Zeno](https://arxiv.org/abs/0903.3297) constraint.

In the target each success renews the rank-one FF state. FF leaves at rate $\lambda=2/537$ and returns from outside at rate at most one. At step length h, the probability of leaving and returning is at most $\int_0^h\lambda(h-s)\,ds$. Telescoping the difference of Nth powers against no exit gives an upper bound $1-\lambda T+(\lambda T)^2/2+\lambda T^2/(2N)$. At 1% TV this requires K above 1.6679 for 8,192 reads and 4.7190 for 65,536. For the latter at K at most 4 the TV floor exceeds 0.012789. Independent disturbance on every read could consume this margin. A worst-case additive allowance per read is only about $4.26\times10^{-8}$ before the floor falls to 1%. This contract is stronger than the joint-pair contract.

## Scope of the checks

Run `python -BO joint.py` with NumPy, SciPy and python-flint and a single BLAS thread. The rational short-step Taylor calculation uses the [dwell generator](dwell.py), trace-norm generator bound 13 and contractivity on Hermitian inputs. For example the maximum graph degree is four and total outgoing rate operator norm is at most two, giving $2(4)+2(2)\le13$. For the film use `python -BO joint_movie.py` with Pillow, imageio-ffmpeg and Segoe UI or DejaVu Sans.

Run `lake env lean Joint.lean` under Lean 4.19.0 with mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b. Lean checks scalar rate and exponential inequalities, the extremum obstruction, the triangular independence argument and selected numerical and survival bounds under their explicit premises. Derivation of the generator, the differential comparison, the trace factorization and the physical contracts remain paper arguments. Nothing here identifies an underlying ontology.
