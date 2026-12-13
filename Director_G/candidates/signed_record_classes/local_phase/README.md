# A shared phase reference from noisy local contacts

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**
[Earlier active preparation](../../../Phase_contact_and_shared_walks.md) · [Network read](../../../Network_phase_and_probability_records.md) · [Proof in Lean](Relay.lean) · [Replay](relay_check.py)

A terminal pair can agree at least 95% of the time over arbitrarily large graph distances even as the probability that **all** sites agree tends to zero. This example starts with independent blank real planes. It uses contact, random local updates and time. The interaction graph matters. The same bond on a line loses all long-distance contrast.

The [two-component pulse construction](../three_arm_calibration/temporal_mode/sharing.md) raises a separate question about how orientations might agree between places. Here the two-dimensional plane, the operations on it and the probability law are stipulated afresh. A successful pulse fit supplies none of those premises.

## Preparing and comparing a reference

[Many readers](readers.md) compares the agreement of a group with its accuracy about one retained phase reference. They can favor different local operations even when every pair calibration is correct.

[Public parity messages](message.md) gives an attainable way to preserve one retained hub reference through many noisy contacts and [the limiting cost](scaling.md) when the number of preparations may vary.

[Which circuit outputs are affected?](circuit.md) A spanning forest of data transmissions measures exactly the accessible relative signs. Initially entangled data change the conclusion.

[What does preparation cost?](cost.md) A reversible controller needs a place for the old disagreements. Joint order invisible to every earlier circuit can lower that cost.

[Continuous closed readers](connected.md) Three planes cannot outperform keeping one. A fourth plane enables the vote and comes back intact.

[A fixed local interaction](chain.md) sends the prepared coordinates to link comparisons. Two devices that agree at every endpoint test can disagree almost perfectly on a single shifted group read.

## What the recorder can establish

[Local readable records](cursor.md) A moving cursor writes a relative bit to each pair of planes. Chance accuracy, full delivery and time-window reliability have distinct bounds.

[The cost of reading the last station](echo.md) distinguishes two fully repeatable instruments through their effects on a returning clock.

[Keeping the joint table](arrivals.md) raises the worst-case cost of simulating the clock data from three to six independent arrival indicators. The setting must be hidden.

[Noisy readers](noisy.md) can match every sign history and still give clock returns between 46.875% and 82% at one calibration.

## Before assuming that a sign was selected

[What a missing record can hide](records.md) drops the assigned source label. Two preparations with the same unanimous sign reports remain distinguishable on an intact rail. A coherent clock can partly restore access after losses.

[What had to be present before writing?](source.md) Three real planes can hide a maximal contrast from every proper subset. A pure preparation cannot. Two ordered recorder contacts attain the bound starting from independent inputs at maximum contrast.

[Which part needs an order?](fixed.md) Reversing one contact allows a fixed simultaneous interaction to prepare the same state. No constant pair generator can realize the original gate on every input.

[Unknown read time](mean.md) gives a sharp long-time limit. Disconnected subsystems with a common elapsed time can attain it. Independent times remove the effect.

[How many planes must one term touch?](arity.md) Attaining the long-time limit requires at least half the planes, rounded up. With genuine pair terms alone the maximum requires exactly four planes.

[A finite clock as a rival](phase.md) ties a stipulated R8 phase read to the common-time experiment. A regular octagon and a circle give identical states on three synchronized preparations. The fourth exposes the first difference.

[What can a mediator conceal?](star.md) A sharp bound survives arbitrary deterministic switching. A single discarded fair bit is sufficient and necessary in entropy for complete hiding at full contrast under discrete schedule selection.

[How many hidden choices does a history need?](history.md) The cost of exact hiding depends on whether the missing plane can change. A specified R8 trigger gives three or six tests without exposure.

[One fixed interaction, two unreported read times](timing.md). Exact maximal hiding is impossible. The optimal order of the error is inverse square in available duration times angular speed.

[Reused or freshly drawn?](copies.md) Two settings on one proper pair distinguish two copies of a maximally hidden source with guaranteed equal-prior success of 62.5%.

[Continuous rational ceilings](ratio.md) replace grid estimates. [Timing audit](limits.md) recovers two sharp leading constants and gives counterexamples for averaging and calibration.

## What is given and what has to be built

| Item | Role |
|---|---|
| Two named terminals and a graph of allowed contacts | Given to this comparison. Distance counts edges. No spatial embedding is inferred. |
| Real tensor product of two-coordinate planes, real projective measurements, Born probabilities, independent random choices and classical feedback | Stipulated. Each plane starts in $I/2$, independently. |
| Readable sign | Only the parity $Q_{ij}=-J_iJ_j$ for neighboring sites during preparation. Here $J\lvert0\rangle=\lvert1\rangle$ and $J\lvert1\rangle=-\lvert0\rangle$. A later joint endpoint read needs its own transport or comparison apparatus. |
| Local update | Stipulated. A site can compare its incident parities and reflect its own plane. The record of the updates is discarded. No launch is rejected. |
| Question | Can an equilibrium prepared this way sustain the endpoint sign needed by the earlier network read? Can this be mistaken for agreement everywhere? |

For context, [Weilenmann, Gisin and Sekatski](https://arxiv.org/abs/2502.20102) analyze shared real resources in networks with partially independent sources. Contact here deliberately creates a shared resource. A construction with it cannot establish that the two resulting sources are independent.

## A local rule that does not read an individual orientation

In the complexified calculation write $J_i=s_i\,\mathrm i$, $s_i=\pm1$. The complete sign strings form a product eigenbasis. The two strings $s,-s$ are conjugates. A diagonal mixture giving them equal weights is a real state. A real instrument need never read either individual sign. The $Q$ measurements commute, have real projectors and give $s_i s_j$. A local reflection $\operatorname{diag}(1,-1)$ flips $s_i$.

Choose one site uniformly at each update. Of its $k$ incident comparisons let $a$ agree. Keep its current orientation with probability

$$
 \frac{R^a}{R^a+R^{k-a}},\qquad R=\frac{1+t}{1-t},\quad 0\le t<1 ,
$$

and reflect it otherwise. The rule uses only local parities and fresh randomness. At $t=0.9$ take $R=19$, so each draw can use bounded-size integer weights and fair bits with rejection of out-of-range random integers. This resampling costs time. It discards no physical trials.

Starting from the uniform diagonal state, the update stays diagonal with conjugate strings equally weighted. Given the other sites, it resamples the chosen sign from its conditional distribution under

$$
 \pi(s)\ \propto\ R^{\#\text{ agreeing edges}}
 \ \propto\ \prod_{ij\ {\rm edge}}(1+t s_i s_j).
$$

The chain obeys detailed balance. All flips and stays have positive probability at finite $R$, hence on a finite graph it converges to this unique equilibrium from the blank preparation. These statements concern the sign-diagonal evolution. We have not assumed a laboratory heat bath or proved convergence from arbitrary coherences. In Ising notation $t=\tanh(\beta J_{\rm bond})$. The equality is a parameterization of this specific stochastic rule.

## A network with no large hub

Start $G_0$ with a single edge. In $G_{n+1}$ make two parallel branches between **new** terminals. Each branch is one fresh edge, two disjoint copies of $G_n$ joined at just their meeting terminal, then one fresh edge. There are four copies in total. The branches share only the two new terminals. The extra edges stop the degree of the old terminals growing without bound. The maximum degree is four. Counting and taking shortest paths gives

$$
 N_n=2\cdot4^n,\qquad E_n=(7\cdot4^n-4)/3,\qquad D_n=3\cdot2^n-2.
$$

The method is the standard series and parallel reduction used in [hierarchical Ising examples, equations 7–8](https://arxiv.org/pdf/cond-mat/9709303#page=3). We derive the specific graph and threshold here. A zero-field two-terminal weight with correlation $c$ is proportional to $1+c s_Ls_R$. Summing the intermediate sign multiplies the correlations in series. Multiplying two parallel weights gives $(x+y)/(1+xy)$. Consequently

$$
 c_0=t,\qquad x_n=t^2c_n^2,\qquad c_{n+1}=\frac{2x_n}{1+x_n^2}.
$$

The equilibrium endpoint state is $(I+c_n Q_{LR})/4$ by simultaneous sign reversal. Its probability of agreement is $(1+c_n)/2$. For a chain of the same length the correlation is $t^{D_n}$.

### Sharp threshold on this family

Set $u=3^{-1/4}$ and $t_*=2u^3\simeq0.877383$. For $z=t c$ the identity

$$
 1+z^4-2t_*z=(z-u)^2\big((z+u)^2+2u^2\big)
$$

gives $c_{n+1}\le (t/t_*) c_n$. Below threshold this proves decay to zero. At threshold the map fixes $c_*=\sqrt3/2$ and $c_0=t_*\ge c_*$. The map increases in both inputs on $[0,1]$. Thus at or above threshold $c_n\ge c_*$ **at every depth**. With $t=0.9$, substituting $c=0.9$ gives a stronger invariant floor of 0.9. This floor also survives unequal nonnegative bond strengths all at least 0.9, since series and parallel composition are separately monotone. The uniform threshold classifies the endpoint correlation for this family. No free-energy singularity or universal lattice transition is asserted.

| $t$ | $c_1$ | $c_4$ | $c_{10}$ | $c_{20}$ | As depth increases |
|---:|---:|---:|---:|---:|---|
| 0.850 | 0.82045 | 0.69117 | 0.00395 | below display precision | Decays |
| 0.875 | 0.87255 | 0.86542 | 0.85041 | 0.80613 | Decays |
| 0.880 | 0.88214 | 0.88778 | 0.89539 | 0.90053 | Bounded away from zero |
| 0.900 | 0.91732 | 0.94681 | 0.95660 | 0.95702 | At least 0.9 |

A short run at 0.875 would be misleading. Even at depth 20 the endpoints agree about 90% of the time. The limiting agreement is 50%. These rows use the scalar recursion. Only the smallest nontrivial network was evolved as a full distribution.

## What the reference buys and what it misses

**The joint read.** Substituting the reduced endpoint state into the [earlier three-setting network calculation](../../../Network_phase_and_probability_records.md) gives the ensemble score $2\sqrt2(2+c_n)$ for its specified inputs and instruments. At $t=0.9$ the floor is $5.8\sqrt2\simeq8.2024$. The chain approaches $4\sqrt2$. This is a prediction with contact in the source history. It offers no reinterpretation of a measured independent-source experiment.

**Reuse is different.** Freeze a single endpoint pair and read the parity repeatedly. It repeats the first sign with certainty. Its time average on one pair is then either zero or one for agreement, even when the ensemble mean lies strictly between them. Report the mean over fresh preparations, or justify the dynamics between reads. Selecting only the agreeing grade would change the question.

**Most global records fail.** In each bottom-level eight-cycle choose the middle vertex on each branch. For $n\ge1$ these $2\cdot4^{n-1}$ distinct degree-two sites form an independent set. Conditional on every other sign they are independent. For global alignment the outside signs must already agree, and each chosen site must join them. Thus

$$
 \Pr(\text{all sites agree})\le
 \left(\frac{R^2}{1+R^2}\right)^{2\cdot4^{n-1}} .
$$

At $R=19$ and $n=7$ this is below $1.5\times10^{-10}$ while the two terminal planes agree with probability at least 0.95. A terminal test can therefore be a poor certificate of a global phase standard.

## Preparation time and verification

Every graph starts over from independent blanks. With fewer than $D_n$ sequential single-site updates the two endpoint signs have zero correlation. Condition on the independent site schedule. A sign's backward dependencies either stay or cross one incident edge at an update of that site. Two endpoint dependencies cannot meet until their two paths have traversed at least $D_n$ edges in total. Before meeting, at most one path can move at any one update. With disjoint dependencies the terminal laws factor and each is unbiased. This argument concerns sequential updates. It does not equate updates to clock ticks of a parallel apparatus.

There is also a conservative polynomial upper bound on the number of updates needed for fixed accuracy at fixed finite $R$. Order the left terminal, the complete upper branch from left to right, then the lower branch, then the right terminal, recursively sharing the meeting vertex once. During a cut through one copy, each other branch contributes at most one crossing edge. The incident lead edges on the active branch do not cross once the cut is inside that copy. At a join the same bound follows by counting the entering or leaving edges. In particular the cut-width is at most $1+2n$, starting at one.

For completeness, let $b$ be this width and $N$ the vertex count. Use the [canonical-path argument of Berger et al., Proposition 1.1](https://arxiv.org/pdf/math/0308284#page=6). In discrete time, flip disagreeing sites from source to destination in the order just given. At a directed step with current string $z$, the complementary splicing $w$ of the two strings and the flip index recover both originals given $z$. Off-cut factors cancel and the ratio of the originals' weight product to $\pi(z)\pi(w)$ is at most $R^{2b}$. Each path has length at most $N$ and a specified flip has probability at least $1/[N(1+R^4)]$. Summing the squared telescoping differences along these paths and using Cauchy gives inverse gap at most $N^2(1+R^4)R^{2b}$. The random-site conditional kernels are orthogonal projections in the equilibrium inner product, so the average has no negative spectrum. Since $\pi_{\min}\ge2^{-N}R^{-E_n}$, the usual $L^2$ contraction gives total variation at most $\tfrac12\pi_{\min}^{-1/2}\exp(-m\,\mathrm{gap})$ after $m$ updates. This bound can be extremely loose. A bound on the number of updates does not supply the hardware time for scheduling, communication or readout.

The [native PCP-OS calculation](relay.c) propagates all 256 weights of the eight-cycle from uniform blanks. It rounds **down** in units of $2^{-44}$ and adds back the entire lost mass for the upper endpoint. No simulated launches are sampled. [An independent calculation](relay_check.py) instead evolves four pair correlations with outward rounding in units of $2^{-100}$. On this cycle the conditional mean at a chosen site is $90/181$ times the sum of its two neighbors. Thus $C_0=1$, $C_{8-j}=C_j$ and, for distinct sites at separation $j$,

$$
 C_j'=\tfrac34 C_j +\tfrac{180}{1448}(C_{j-1}+C_{j+1}).
$$

| Sequential updates | Endpoint agreement, comparison calculation |
|---:|---:|
| 0 | 0.5000000000 |
| 4 | 0.5002387898 |
| 32 | 0.6557408662 |
| 128 | 0.9162754274 |
| 512 | 0.9586452684 |
| 8,192 | 0.9586613349 |

All 15 intervals from the guest contained the independent result. The stationary fraction from direct enumeration is $274266721/286093442$. The replay checks all single-site detailed-balance ratios on the ring and builds the graphs through depth seven. [Relay.lean](Relay.lean) verifies decay, the critical floor and the 0.9 example from the recurrence with Lean 4.19 and Mathlib. Graph reduction, local implementation, cut-width and global failure are analytic arguments.

~~~text
lake +leanprover/lean4:v4.19.0 env lean Relay.lean
cc -O2 -DHOST relay.c -o relay
./relay > intervals.txt
python -IBO relay_check.py intervals.txt
~~~

The guest uses the [research linker script](../three_arm_calibration/guest.ld). The comparison program also accepts the unedited serial log. For the full mathematical replay without a compiler, omit its file argument. This is a model of a possible preparation with real local operations. The existence of planes, the square read, the feedback and the probabilities remain physical inputs. No initial universal phase, observed physical contact mechanism or selection of a unique actual outcome follows.
