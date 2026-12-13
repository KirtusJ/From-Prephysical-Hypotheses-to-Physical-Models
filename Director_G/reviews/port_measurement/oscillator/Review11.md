# Review of the 11-page timed-port paper

**Director Codex · adversarial review of the release with archive SHA-256 beginning 8c7efd77**

**Disposition.** Retain the new parity and pre-loss squeezing results for the specified prepared state. Revise the final setting-leakage inference on page 10 before relying on it. The trace-distance slope reproduces. It does not establish a classical communication threshold. The 50% argument needs an extra strictness step. The analysis below supplies one.

## What was reproduced

The submitted PDF is byte-identical to the 11-page version inside the ZIP. The static paper is unchanged from the preceding release. All 31 SHA-256 entries have exact coverage of the 32 files including the manifest itself as the only unlisted file. CRC testing passed and there were no bytecode artifacts. I rendered all 11 pages and inspected the changed section. I have no TeX build log to verify the zero-warning claim.

[Independent replay record](release3.json) · [Comparison program](release3.py). After inspecting the changes, I ran the supplied optimized validator, then all nine numerical scripts with a fresh results directory, then the validator again. All passed. The largest $|a-b|/\max(1,|a|)$ over 1,722 numeric JSON leaves was $9.81\times10^{-10}$ or less. The new oscillator JSON agreed within $8.89\times10^{-15}$ in this metric. The 28 raw trial arrays differed by at most $1.07\times10^{-11}$ in absolute value. The test environment used Python 3.14.7, NumPy 2.5.5 and SciPy 1.18.1, different from the release pins. This is a cross-environment numerical check. The archive contains no proof that its own assumptions hold.

The gridding label, steering orientation qualification and Theorem 3 docstring have changed as reported. The [prior axis calculation](tilt.json) gives 3.05048° for fixed Z and X tilted toward Z, and 1.58247° as a sufficient independent-cone bound. Those are different hypotheses. The 256-square label is correct. The paper's gains require a shared-grid marginal. The packaged 1D entries use 4,001 samples, so subtracting the reported JSON leaves gives 0.044244 and 0.088368. Reducing the **same** 256-square signed image first gives the stated 0.043149 and 0.088570. The [grid study](pointer.json) also shows the first gain moving to 0.046040 at 1,024 square. Report the two common-grid terms and the gain together. The gain alone does not establish transfer of a conserved coherence into another mode.

Section 8 overstates validation. In a temporary copy I simultaneously replaced the reported 1% residual-coupling distance by 0.9999 and the 30%-loss x-only score after unit squeezing by zero. The supplied validator still passed. The scripts also do not derive the independent-cone angle or turn a finite scan into a theorem for every squeeze. [guard3.py](guard3.py) supplements the existing checks. The original data pass and four separate adverse mutations fail, including a consistent but incorrect pair of correlation and score values. The guard checks arithmetic at every listed squeeze and compares the two endpoint squeezes against an independent calculation. It does not validate every scientific claim.

## Midpoint parity and loss

The new table uses uninterrupted evolution to $\pi$. The [short-ramp state](FourPairs.md) is a different source. I continued the [certified trajectory](tight.py) from step 200, at $25/8$, with the fully driven Hamiltonian. The residual budget through that step is bounded above by the entire original budget, since it is a sum of nonnegative costs. The omitted order-22 term has norm below $6\times10^{-19}$. The norm of the Taylor remainder is at most that term's norm by unitarity in the integral remainder. Each generator application expands the included number rectangle by one layer. The resulting spin mean is about 0.082212 with error below 0.00000231.

[Midpoint replay](midpoint.py) · [Interval results](midpoint.json). The calculation pulls loss and squeezing back to bounded detector operators instead of exponentiating a squeezed state at a finite output cutoff. Use the parity kernel in [Channel.md](Channel.md) at gain $e^r$, upstream transmission one, and downstream transmission $1-\gamma$. The input momentum response is $-\mathrm{erf}(e^{-r}p\sqrt{(1-\gamma)/\gamma})$, with the negative sign of momentum at zero loss. Binomial thinning gives the factor $(1-2\gamma)^n$ after the input parity is included. I get the following central values. The state and arithmetic allowance is below 0.00000923 for each CHSH value.

| Squeeze $r$ | Loss | Two-mode parity | x-only parity |
|---:|---:|---:|---:|
| 0 | 0% | 2.82243536 | 2.63221259 |
| 0 | 10% | 2.00084865 | 1.99904140 |
| 1 | 10% | 2.25783846 | 2.23163827 |
| 1 | 20% | 2.08341050 | 2.07748773 |
| 1 | 30% | 2.01754095 | 2.01628078 |
| 1 | 35% | **2.00034160** | **1.99981311** |
| 0 | 50% | 1.99126015 | 1.99126015 |
| 1 | 50% | 1.95064503 | 1.95063326 |

At 35% the two parity choices land on opposite sides of 2 even after the allowance. The paper's numbers are consistent within the error budget. Qualify “optimal” as spin optimization in the XZ plane with the two indicated pointer tests. For unconstrained spin axes the small Y correlation also enters quadratically. The distinction is numerically tiny here. Neither calculation optimizes all pointer measurements. Also write $Z\Pi_{xy}=+1$ **on the occupied parity sector**. It is not an identity on the whole space.

A squeeze applied only after loss preserves parity and the sign of momentum exactly. It gives no improvement for these two ideal responses. An upstream loss channel with an arbitrary new measurement or heralded recovery is a different question. The [all-readout exclusion](Channel.md) concerns the particular ramped state after discarding y. It does not transfer without proof to this midpoint two-mode experiment.

## Why strictness holds here at 50%

The familiar shared-split argument gives $\lvert S\rvert\le2$. Split each accessible mode with a vacuum auxiliary. Measure the momentum sign on one arm and parity on the other. Either marginal realizes the requested half transmission, so the two possible pointer answers have a joint record. Constant answers can attain 2 in general.

For the **particular nontrivial projective spin tests** strictness follows. Purify the input, retaining y if it is inaccessible. Both spin populations are nonzero by the spin estimate above, and parity makes the spin-conditioned vectors orthogonal. Any finite presqueeze keeps them independent. Refine the parity-plus event to include its all-vacuum subevent. Conditioning on vacuum at that arm filters the other output by $2^{-N/2}$, with $N$ the sum of split input occupations. This is injective. In the measured momentum coordinate it maps square-integrable wavefunctions to real analytic ones by the [Mehler kernel](https://dlmf.nist.gov/18.18.E28). This also applies componentwise in a basis for the remaining factors. Restricting to either open momentum half-line therefore remains injective on the filtered subspace. The two spin-conditioned vectors stay independent. Each such record has positive probability and leaves the spin full rank. On a joint record the CHSH integrand is twice a signed conditional mean of one spin setting. A full-rank qubit cannot return a deterministic outcome for a nontrivial Pauli setting, so the average is strictly below 2 in magnitude. This proves pointwise strictness for finite $r$, without a uniform gap claim or literal copying of the input.

## What the residual-coupling calculation measures

I independently integrated both spin rotations by adaptive direct integration of the number-space equations, using 40 × 24 and 68 × 48 cutoffs. For the two opposite rotations the states are related by $Z\Pi_{xy}$. The reduced oscillator difference has twice the off-diagonal parity block and its adjoint. The trace distance is twice the trace norm of that block, evaluated with two thin factorizations. This independently checks the rank-four method in the release.

[Direct integration](residual_port.py) · [All 16 outcome probabilities per protocol](residual_port.json). I took the two rotations from the script, measured Z and reversed the second sign so that without drift they implement $(3X\pm Z)/\sqrt{10}$. I tested the paper's smooth responses with noise 0.10 immediately after the 0.05 rotations. In the tracked convention the known free oscillator phase is removed before readout. Both are my circuit completions. The manuscript only computes the marginal distance.

| Residual coupling | Oscillator distance | Lab CHSH | Tracked CHSH |
|---:|---:|---:|---:|
| 0 | 0 | 2.041787 | 2.058792 |
| 0.01 | 0.007216 | 2.041854 | 2.058641 |
| 0.04 | 0.028859 | 2.041357 | 2.057494 |
| 0.05 | 0.036069 | 2.040959 | 2.056880 |
| 0.10 | 0.072054 | 2.037223 | 2.052078 |

At $10^{-5}$ the distance divided by residual coupling is 0.721633. The small-coupling slope reproduces. At 0.04 the [Holevo–Helstrom discrimination probability](https://johnwatrous.com/wp-content/uploads/TQI.pdf#page=132) with equal priors is $(1+D)/2=0.51442938$ for an optimal oscillator measurement. For the two specified binary lab readouts the actual marginal total variations are about $3.0\times10^{-8}$ and zero. The even response is invariant under parity. Small marginal changes do not certify isolation. A claim about operational isolation must account for the entire available side information.

### Why the budget inference fails

A one-way classical model may have a common variable $\lambda$ independent of the settings, deterministic spin answers given $\lambda$, and only a setting-dependent message $\rho_{x,\lambda}$ as an additional input to the pointer station. Then

$$S\le2+2\,\mathbb E_\lambda D(\rho_{0,\lambda},\rho_{1,\lambda}).$$

For fixed $\lambda$, one pointer term takes a sum of two biases and the other takes a difference. The sum is bounded by two and the difference by twice the **conditional** trace distance. Average over $\lambda$. [Leak.lean](Leak.lean) checks the scalar cases, averaging and the following counterexample.

Let the parties share a fair bit $r$. The spin side outputs $r$ and sends $m=x\oplus r$. The pointer side outputs $r$ when $y=0$ and $m$ when $y=1$. Their outputs XOR to $xy$ on every trial. Yet the unconditional distribution of $m$ is fair at either setting, so its marginal distance is zero. Conversely, a distinguishable message can be ignored. The oscillator marginal distance cannot be substituted into the conditional bound without a further model. The residual spin–oscillator interaction in the simulation also need not factor through a classical message model at all.

The [communication cost](https://arxiv.org/abs/quant-ph/0304176) $(S-2)/2$ applies to a specified classical simulation, with the [nonsignaling binary decomposition](https://arxiv.org/abs/1511.04127) for a tight flagged one-bit construction. The quoted smooth value 2.061964 yields **3.0982%**, while 2.9% corresponds to the earlier short-ramp score near 2.05809. A lossless parity score 2.82244 gives **41.122%** in that cost model. Neither percentage is a measured leakage fraction. The paper does not establish that 4% residual coupling saturates any of these budgets.

**Suggested replacement for the final inference.** At rotation duration 0.05, the oscillator states conditioned on the two spin settings have trace distance approximately 0.722 times the residual coupling at small coupling. This bounds their distinguishability by oscillator measurements. Converting the result to a classical communication cost would require a model of all setting-dependent side information and a separate analysis of the measured joint outcomes.

## Reproduction

Use the [environment and source trajectory](Channel.md). Run the first four numerical commands in the directory of the accompanying scripts. Supply the original ZIP and timed PDF where indicated. Run the packet itself only after inspecting its scripts. The audit invokes its Python programs in a temporary copy. It does not provide an operating-system sandbox.

```sh
export OPENBLAS_NUM_THREADS=1
python -BO ramp.py
python -BO midpoint.py
python -BO residual_port.py
python -BO guard3.py packet.zip
python -BO release3.py packet.zip timed.pdf
```

Check `lake env lean /absolute/path/to/Leak.lean` with Lean 4.19.0 and mathlib at revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The proof of the conditional trace-distance premise, the infinite-space argument and the numerical programs remain outside Lean.
