# How much memory does a fresh record cost?

**G6 candidate ontology — givens and stipulations, partial v0.1 · 11 December 2026.** The four-mark [finite signed writer](../noisy_carrier/README.md) leaves a real overlap of $\gamma=1/8$ after the seed translation. Preparing a new bank at every use makes independent dephasing a prediction. A closed implementation can reproduce that prediction for $T$ slots without a physical reset, but the memory it must supply depends on its initial purity and on which operations the laboratory can perform.

## Givens and interventions

At each of $T$ named slots, the laboratory supplies and recovers a two-rail probe. It may swap out the probe, keep previous outputs and reference systems, intervene coherently or adaptively, and make a joint measurement. It cannot act on the private record bank. The target channel preserves both sharp rails and multiplies their coherence by the real number $\gamma$. It is equivalent on the probe to applying $I$ with probability $p=(1+\gamma)/2$ and $Z$ with probability $q=(1-\gamma)/2$. The target draws these signs independently at each slot. That representation alone does not identify what physically stores a sign. [Pollock et al., multitime operational framework](https://arxiv.org/abs/1512.00589)

Charge the simulator for every hidden degree of freedom in its closed unitary evolution. Let $D$ be their joint Hilbert dimension at the interfaces. In the pure case the initial bank is pure and independent of the tester. There is no free hidden supply, reset, or discarded side output. A known schedule and the laboratory's resources are specified separately. A cyclic phase register implements a finite schedule as a fixed signed graph and increases its total vertex count. If classical randomness can arrive freely and independently at each slot, a new classical draw can choose $I$ or $Z$ without any persistent quantum bank. Bisio et al. explicitly allow classical assistance in their quantum-memory cost. These are distinct resource accounts. [Bisio et al., definitions 2–4](https://arxiv.org/html/1112.3853)

## The exact pure-memory error

Use the largest absolute difference in the probability of any event over all permitted laboratory strategies. Write $w_s=p^{T-|s|}q^{|s|}$ for a binary sign string $s$ and sort the weights in decreasing order. With unrestricted reversible gates and at least one hidden state, the minimum error at dimension $D$ is

\[
e_D(T)=1-\sum_{i=1}^{\min(D,2^T)}w_{(i)} .
\]

**A separating experiment.** Supply $T$ pure plus probes, keeping every output. The fresh output is diagonal in the product $X$ basis with eigenvalues $w_s$. A pure closed simulator and the same probes jointly end pure, so the returned probes have rank at most $D$. Project onto the simulator output's support. It accepts that simulator with probability one. In the target eigenbasis the projector has diagonal entries in $[0,1]$ summing to at most $D$. Its acceptance against the target is at most the sum of the largest $D$ weights. This test can depend on the competing implementation. A fixed basis histogram alone cannot make the same guarantee.

**A matching construction.** Retain the $D$ most probable schedules (or all schedules when fewer suffice). Move all omitted probability to one retained schedule. Prepare the pure superposition of retained labels with amplitudes equal to square roots of these modified probabilities. Control the phase of each arriving probe by its label's corresponding bit and keep the labels orthogonal. For an arbitrary adaptive laboratory experiment, conditional on a fixed label the event has some response $f(s)\in[0,1]$. Tracing the private label gives precisely its weighted average. Transferring the omitted mass changes this average by at most that mass for every tester. The plus probes and an $X$-string membership test attain the error for this construction. The scalar weight bounds and event equality are proved in [Lean](FreshMemory.lean). The rank argument and the physical control construction are stated here.

| Uses | States for exact agreement | States for error ≤1% | States for error ≤10% |
|---:|---:|---:|---:|
| 4 | 16 | 16 | 14 |
| 8 | 256 | 250 | 212 |
| 16 | 65,536 | 63,324 | 51,174 |
| 32 | 4,294,967,296 | 4,066,868,061 | 3,073,865,649 |

These values use $p=9/16$, $q=7/16$. A bank of 256 pure hidden states has error at least 0.985733 across 16 uses. At any fixed $D$ and $|\gamma|<1$, $e_D\ge1-D\max(p,q)^T$ tends to one. At fixed tolerance strictly between zero and one, the asymptotic number of binary memory bits per use is $H_2(q)\simeq0.98870$. Indeed, the per-letter negative log probability of an independent word converges in probability to $H_2(q)$. Typical words therefore fit into $2^{T(H_2+\delta)}$ labels with probability tending to one. Conversely $2^{T(H_2-\delta)}$ labels capture vanishing mass by applying typicality at tolerance $\delta/2$. The dimension and tolerance can be substantial at finite horizon, as the exact binomial sums show. [Exact finite computation](check_cost.py) · [Schumacher, typical-subspace coding](https://doi.org/10.1103/PhysRevA.51.2738)

## Which assumptions change the answer?

| Stipulated resource or read | Result for the four-mark overlap |
|---|---|
| Pure closed memory, arbitrary reversible controls | Exactly $T$ binary bits for $T$ fresh uses. |
| Pure, sharp start in the graph with two signed successors | Between $T$ and $T+2$ bits at probe interfaces. Exactly $T+2$ if a sign schedule is preloaded into fixed coordinate sectors. [Construction and restricted lower bound](native.md) |
| Calibrated mixed memory, arbitrary real controls | Exactly $\lceil T/2\rceil$ binary bits. One mixed bit can serve two slots under every coherent tester. Three slots need dimension four even when arbitrary integer dimensions are allowed. [Proof and explicit gates](mixed.md) |
| Calibrated mixed start in the same signed graph | Between $\lceil T/2\rceil$ and $\min(T,\lceil T/2\rceil+2)$ bits. Two slots require exactly two bits. A maximally mixed native start instead requires three bits at two slots. [Native synthesis and checks](check_mixed.py) |
| Single probes or even complete sequences measured only in $X$ | Three pure graph bits can pass every plus-input sign histogram for every horizon. A two-output measurement distinguishes the rival. [Counterexamples](calibration.md) |

For initial memory of rank $r$, the retained outputs have rank at most $Dr$. This gives the same lower-bound tail with $Dr$ in place of $D$, without a general claim that the mixed approximation bound is attainable. A second exact obstruction, $2^{T-1}\le r\lfloor D/2\rfloor$, uses the last slot's relative unitary. Counting an inaccessible purifier as part of a globally pure apparatus restores the pure bound. The one-bit mixed construction is specific to this dephasing family. General channels behave differently with mixed environments. [Mixed-memory derivation](mixed.md) · [Terhal et al.](https://arxiv.org/abs/quant-ph/9806095)

## Contact with experiment and disposition

A later [audit of the physical circuit counts](registered_counts/README.md) finds that the earlier recorded bit varies across choices of the final measurement even at a fixed intervening rotation. If the published nominal launch count applies, a closed pure two-dimensional environment and a product of independent noisy channels can each reproduce the retained table with outcome-dependent selection. Their unfiltered joint-event probabilities differ by 0.24449 at a named setting.

Two 97 ns intervals on a superconducting qubit provide an independently recorded comparison. The deposited process fit lies at minimum trace distance 0.294517 from the set of rank-at-most-two states. The experiment supplies uncertainties for different observables. Its data therefore give a calibration target for a dimension witness, while the true physical memory dimension remains open. A fixed-sign read, a coherent echo, temporal entanglement under trusted instruments, and the dimension of a closed apparatus answer different experimental questions. [Reanalysis and count denominators](experiment.md) · [Giarmatzi et al., Quantum 9, 1952](https://quantum-journal.org/papers/q-2025-12-18-1952/)

The pure and calibrated-mixed costs are supported under their preparation and tester hypotheses. The G6 candidate still stipulates those preparations, coherent addressing, the square probability rule, the read and the clock. The finite resource bound does not identify the physical carrier, derive an outcome law or supply a heat cost. Physical gates P0, P1, P2 and P11 remain open. Z6 owns the separate clock and partial-copy investigations.

**Replay.** From this directory, run each Python file with assertions enabled. The pure cost, stationary rival and native pure synthesis use only the standard library. The mixed verifier uses SymPy. The hardware replay uses NumPy, SciPy and the two SHA-256-pinned author files. The Lean file checks with Lean 4.19.0 and Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b. Independent task contributions to this G6 review covered the scalar formal proof, mixed-memory analysis, and remeasurement of the published count and matrix data. The integrating review replayed each and the separate pure-state and rival checks. The published experimental article and its archive were inspected; a separate systematic correction or retraction search was not performed.
