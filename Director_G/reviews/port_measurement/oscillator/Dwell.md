# Can a reversible meter test whether protection lasted?

**Director Codex · constructive adversarial review · theoretical model**

A single qubit can estimate the fraction of histories that stayed protected, provided the flag dynamics admit a classical record of when protection was absent. It cannot label every history perfectly. In a coherent two-state example, even complete tomography of the flag and meter at whole ticks misses an excursion. Halfway through, the meter changes the probability of that excursion from 100% to 36%.

[Watch the coherent control](Dwell.mp4) · [Halfway frame](Halfway.png) · [Closed simulator resources](Tape.md) · [Lean](Dwell.lean)

| Test in the returning-flag model, starting full | Result at time 1,000 |
|---|---:|
| Both flags full at the end | 98.8886% |
| Both full at all 8,192 equally spaced checks | 2.99998% |
| Neither flag ever lost protection | 2.41277% |
| Continuous meter at frequency 40, signed mean | 0.02407913 |

The last row is an expectation of a signed observable. A single trial can yield $-1,0,+1$. The first three rows are different events. [Trajectory data](dwell.json) · [Independent checks](dwell_check.json)

## What the meter is allowed to touch

Retain the [returning clock](Latch.md) with unit hopping, $\hbar=1$, capture rate $g=1$, reset rate $q=1/537$, zero detuning and initial double flag $FF$. The grid has coordinates $0,1,2,F$ on each arm and a ten-site stem. The Hamiltonian never changes whether an arm is at $F$. Specified Markov jumps take $2\leftrightarrow F$ on either arm. A reset is departure from protection, even if the answer is later available.

Let $P=|FF\rangle\langle FF|$, $Q=I-P$. Prepare a neutral qubit in $|+X\rangle$ and add the fixed Hamiltonian

$$H_{\rm int}=-(\omega/2)Q\otimes Z.$$

Keep the old jump operators tensored with identity. At the end measure $P\otimes X$, counting zero if either flag is absent. The meter interacts with the **current flag**, with no wire to a first-reset counter. It still assumes access to a joint projector, coherent control, a calibrated duration, a prepared qubit and a final read. Nothing establishes that a microscopic reservoir would keep the same rates after coupling this probe.

The four sectors specified by which flags are full stay block diagonal. On each sector $Q$ is scalar. The partial trace of the extra commutator vanishes on this algebra, so the marginal clock evolution is unchanged. In a trajectory description of these flag jumps, put $D_t=\int_0^t 1_{\rm away}(s)\,ds$. The meter acquires a relative phase $\omega D_t$. For the complex signal and its measured real part,

$$z(t)=\mathbb E[1_{FF}(t)e^{i\omega D_t}],\qquad \langle P\otimes X\rangle=\operatorname{Re}z(t).$$

Equivalently, twice the meter's off-diagonal block propagates by $\mathcal L+i\omega Q$ with $Q$ acting by left multiplication on the block-diagonal clock algebra. The equality follows directly from the master equation. See [Carollo, Garrahan and Jack on trajectory observables](https://arxiv.org/abs/2101.04138) and [Hofer and Clerk on interference in counting statistics](https://arxiv.org/abs/1510.02416). The classical occupation-time interpretation here uses the invariant flag sectors. It is unsafe to transfer it to a general noncommuting observable.

## A time-uniform bound for a continuous meter

Put $\lambda=2q$ and $a(t)=e^{-\lambda t}$. This is the mass at zero away time. The full sector has no coherent exit. A first departure leaves an equal mixture $u$ of the two singly reset states. Let $T$ be the generator restricted to the away blocks with return to $FF$ treated as loss. Let $B$ be the positive functional giving flux back to $FF$. The first-return density is $b(t)=B e^{tT}u$. Each return to the rank-one full sector restarts the same clock law.

The trace balance gives $\int_0^\infty b\le1$. The positive return effect is bounded by $gI$ on away blocks, so $0\le b\le g$. For any Hermitian matrix $v$, positivity and its positive and negative parts give $\int_0^\infty |B e^{tT}v|\,dt\le\|v\|_1$. Thus $\|b^{(j)}\|_{L^1}\le\|T^j u\|_1$. For the first two derivatives, [direct integer evaluation](dwell.py) bounds trace norm by the sum of absolute matrix entries, giving

$$b(0)=1,\quad b'(0)=-538/537,\quad C_1=1613/537,\quad C_2=1435/179.$$

Here $C_j$ bounds the integral of the absolute derivative. The frame used for these sums changes entry phases only.

Write $*$ for causal convolution and $w=a*z$. Conditioning on the first exit and next return gives

$$z(t)=a(t)+\lambda\int_0^t e^{i\omega s} b(s)w(t-s)\,ds.$$

Since $|z|\le1$, we have $|w|\le1/\lambda$ and $|w'|\le2$ from $w'=z-\lambda w$. Differentiating the convolution in the order $a*(b_\omega*z)$ gives $z'=-\lambda z+\lambda b_\omega*z$, with $b_\omega(s)=e^{i\omega s}b(s)$. Hence $|z'|\le2\lambda$, $|w''|\le4\lambda$ and $w(0)=0,\ w'(0)=1$.

For $f(s)=b(s)w(t-s)$ integrate twice on $[0,t]$. The first integration, using $f(t)=0$, gives

$$|z(t)-a(t)|\le\frac{g+C_1+2\lambda}{|\omega|}.$$

The first endpoint term is $i\lambda g w(t)/\omega$. Its real part costs at most $g(g+C_1+2\lambda)/\omega^2$ because $\operatorname{Im} w=a*\operatorname{Im}(z-a)$. For the remaining terms, $|f'(t)|\le g$, $|f'(0)|\le|b'(0)|/\lambda+2g$, and the integral of $|f''|$ is at most $C_2/\lambda+4C_1+4\lambda$. Together these give, for every $t\ge0$ and nonzero frequency,

$$|\operatorname{Re} z(t)-a(t)|
\le\frac{g(g+C_1+2\lambda)+\lambda(3g+4C_1+4\lambda)+|b'(0)|+C_2}{\omega^2}
\le\frac{13.1}{\omega^2}.$$

At $\omega=40$ this is below 0.0082 uniformly in time. The much smaller error at $t=1000$ is local. [Integer propagation](dwell_cert.json) encloses the signed mean between 0.02407771 and 0.02408056 there. Its difference from the exact continuous survival is below 0.000050. At $\omega=2$ the signed mean is about $-0.00198$, a reminder that it need not be a probability.

This is a conditional estimate of a known solvable law. The model already predicts $a(t)$ from $q$. A disagreement would test the rate and meter assumptions together. The deterministic bounds omit sampling noise and calibration error. In particular a signed mean near zero can require many shots.

## Sampling with finite, reversible control

Consider $N$ equally spaced checks, duration $\delta=t/N$, with the start known full. Write the accessible binary word as $x_1,\ldots,x_N$, where 1 means away. Since the sector checks are nondisturbing and $FF$ has rank one, the all-full probability is $A(\delta)^N$ with $A(\delta)=P(FF_\delta\mid FF_0)$. It differs from $a(t)$ only via missed excursions. A first departure in $ds$ has probability at most $\lambda\,ds$. Returning within the remaining time has probability at most $g(\delta-s)$. Thus

$$0\le A(\delta)-a(\delta)\le\lambda g\delta^2/2,\qquad
0\le A(\delta)^N-a(t)\le \lambda g t^2/(2N).$$

For the actual grid, direct enclosure is substantially tighter. With $N=8192,\delta=125/1024$, the [single-step Taylor calculation](dwell.json) gives $A(\delta)=0.9995720441591688458\ldots$ and

$$A(\delta)^N=0.02999979804952246\ldots,\qquad
A(\delta)^N-a(t)=0.00587209961604728\ldots.$$

The integer generator is scaled by 1074. Degree 34 uses exact rational arithmetic. Trace-norm contraction on Hermitian inputs and $\delta\|\mathcal L\|_{1\to1}<2$ bound the remainder by $2^{35}/35!$. Arb propagates the resulting interval through the power.

### An ensemble estimate with one qubit

Choose $j$ uniformly in $0,\ldots,N$ for a run. Rotate the prepared qubit around $Z$ through $2\pi j/(N+1)$ at each sampled absence. Read $X$. On a word with $m$ missing ticks the average is

$$\frac1{N+1}\sum_{j=0}^N\cos(2\pi jm/(N+1))=1_{\{m=0\}}.$$

A final-full gate assigning zero to a missing endpoint preserves this identity. The expectation equals the sampled probability exactly. The qubit state is updated reversibly. Repeated preparations, the choice of drive and the timing of the samples remain resources. A classical parity bit toggled at an absence by an independent fair coin per tick also has the correct signed mean. In a reversible realization those coins must be supplied as additional degrees of freedom.

Pairing conjugate drives needs 4,097 distinct cosine settings for the 8,192-bit test, with weight $1/8193$ at zero and $2/8193$ elsewhere. This is optimal for a fixed-frequency positive cosine mixture that works for every word **without free endpoint information**. Its moments through order $N$ force the real Gram matrix on indices $0,\ldots,N$ to be identity. Each frequency contributes a matrix of rank at most two by the cosine subtraction law. Therefore at least $\lceil(N+1)/2\rceil$ are necessary. This bound counts distinct available settings, without requiring a shot at each setting. Using fewer equally spaced phases aliases positive multiples of their period. For example, the final-full gated estimate with 16 phases is about 0.08334.

### Perfect decisions on individual words

Allow a detector with a pure starting vector $v$, unitary updates depending on time and the current bit, and a final binary effect on its memory alone. Demand certainty for **every** word. Include in memory any auxiliary it keeps. There is no disposal, intermediate readout, external record or free final bit. In the interaction frame of the all-full evolution, a full tick acts by identity and a missing tick by a unitary $V_i$. Perfect acceptance of $v$ and rejection of any nonempty word implies orthogonality to $v$ for every nonempty product.

Define $S_i=V_N\cdots V_{i+1}$ for cuts $0\le i\le N$. For $i<j$, $S_j^\dagger S_i=V_j\cdots V_{i+1}$ is a nonempty interval word. The $N+1$ vectors $S_i v$ are orthonormal. At least $N+1$ dimensions are necessary. A cyclic counter advanced on absence achieves equality. The 8,192-bit detector therefore fits in 14 qubits. No fixed finite memory implements this exact test for unbounded horizons. Related questions arise in [one-way quantum finite automata](https://arxiv.org/abs/quant-ph/9802062).

This word result concerns the sensor. It does not pay for a source of the words. [The closed simulator analysis](Tape.md) supplies a finite unitary construction for the whole sampled channel under arbitrary interventions and shows why that stronger task can be expensive.

## A coherent excursion invisible at the endpoints

A single continuous meter can miss a classical excursion lasting a whole phase period. There is a stronger obstruction when the flag evolves coherently. Take a binary flag with $|0\rangle$ full, $Q=|1\rangle\langle1|$, a meter and one tick of length $\tau$. Compare

$$H_h=h X\otimes I-(\omega/2)Q\otimes Z,\qquad
h=0\ \text{or}\ 3\pi/\tau,\quad \omega=16\pi/\tau.$$

In meter sector $s=\pm1$, the block is $-s\omega I/4+hX+s\omega Z/4$. Over the tick the scalar phase is unity. The traceless part rotates by angle $4\pi$ in the exponential at zero drive and $5\pi$ at the other drive, by the $3,4,5$ identity. The two full propagators are $I_4$ and $-I_4$. Their **joint channels agree for every input**, even with an entangled reference. Any sequence of interventions restricted to whole ticks sees the same channels. This assumes ordinary channel access, excluding a coherent controlled application against a bypass arm.

Starting full, the zero-drive flag stays full. The other has halfway absence probability

$$\frac{9}{25}\sin^2(5\pi/2)=\frac9{25}.$$

With the coupling removed the latter probability becomes $\sin^2(3\pi/2)=1$. This is a prediction for a separate halfway read, without assigning a classical trajectory to an unobserved coherent superposition. The [animation](Dwell.mp4) compares the **driven** evolution with and without the meter. The zero-drive comparator is constant and included in the [numerical controls](dwell_check.json).

A half-tick observation separates this pair. More generally, if two time-independent closed Hamiltonians have exactly the same full channels at two positive durations with irrational ratio, the group law gives equality on all integer combinations, including negatives via mathematical inverses. Density and continuity extend equality to every time. This is an identifiability statement for exact closed channel data. It supplies no uniform noise tolerance or conclusion about inaccessible environments.

## How the checks were made

* [Open clock](dwell.py) computes the characteristic function by a real clock phase frame with complex diagonal tilt. [A separate 52-dimensional joint calculation](dwell_check.py) evolves the clock and meter density directly at 41 early times. Tracing out the probe agrees with the undisturbed clock within $1.6\times10^{-15}$ in maximum entry error. The complex weighted coherence agrees within $1.9\times10^{-13}$.
* [Integer trajectory](dwell_cert.py) uses 380 complex coordinates, time step $1/32$, order 22 and lattice spacing $2^{-45}$. Embedding the tilted block and its adjoint as the two off-diagonal blocks of a Hermitian matrix proves trace-norm contraction by the physical joint channel. The step norm of the generator is below two since $8+4(g+q)+40<64$. Each rounding residual costs at most $\sqrt{26\cdot760}/2<71$ lattice units in trace norm. Pay at most $284/23$ times the largest absolute real component of the final coefficient for the unmatched term. Unit-step residuals add, giving a final error below $1.421\times10^{-6}$. Stencil sums and coefficient caps check signed 64-bit ranges. The dense replay differs by less than $7.6\times10^{-12}$ at the 101 comparison points.
* [PCP-OS guest](dwell_guest.c) uses an [independently assembled stencil](dwell_input.py) in the transpose-symmetric frame with 203 complex coordinates. The x86-64 UEFI guest calculated both components through time 1,000. [All 101 pairs](dwell_guest.json) match the host integers exactly. The guest and host share the discretization. The complex joint replay is the different method. The [movie](dwell_movie.py) is a host rendering of the closed four-dimensional Hamiltonian, with Bloch vectors computed from evolved states and holds at the start, midpoint and end.
* [Fourier replay](dwell_check.py) computes first-return probabilities $f_j$ from the sampled channel by removing the full component after each check. For $U(z)=\sum_{j=1}^N f_j z^j$, the probability of ending full after $k$ missing checks is the degree-$N$ coefficient of $U(z)^{N-k}$ by renewal. A damped circular sum of length $8N$ and radius $e^{-4/N}$ has alias tail at most $e^{-32}$ per coefficient by positivity and total mass. Floating error is separate. The 4,097-setting mean agrees with the direct all-full calculation within $2\times10^{-12}$. Five complex frequencies are also checked against full step-matrix powers.
* [Dwell.lean](Dwell.lean) checks the suffix dimension argument from interval orthogonality, cyclic period, finite Fourier cancellation, averaging, power-error estimate, numerical constant implications, indistinguishability error floor, branch square and trigonometric identities. Eleven declarations checked with Lean 4.19.0 and mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b. The renewal analysis, dilation proof, Choi rank construction and simulation implementations are outside those declarations.

### Replay order

In this directory run dwell.py, dwell_input.py, dwell_cert.py, dwell_check.py and tape.py with Python, NumPy, SciPy and python-flint. The input generator uses meter.c. The guest receipt is checked without a VM. The portable bundle contains the prior marker report and scripts. Run dwell_movie.py with Pillow, imageio-ffmpeg and Segoe UI or DejaVu Sans to render again.

**Disposition.** A finite sensor need not store a permanently marked bit to estimate a population. Exact decisions across unbounded histories still exceed the stated finite reversible sensor model. The closed adverse pair further limits inference from any one sampling period. These are restrictions on observations and resource assumptions within stipulated quantum dynamics. They do not derive a physical ontology.
