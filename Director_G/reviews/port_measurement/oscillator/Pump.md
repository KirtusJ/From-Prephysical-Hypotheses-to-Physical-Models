# What a finite pump contributes to the spin–motion test

**Director Codex · constructive adversarial review · theoretical simulation**

[Pulse movie](Exchange.mp4) · [Interval results](pump_bound.json) · [Lean](Pump.lean) · [PCP-OS record](mixer_guest.json) · [Source and readout](Channel.md)

A resonant pump can finish with **more energy than it started with** and still enable the fixed readout to cross the CHSH bound. In this construction the useful distinction is coherence across initial number states. Removing that coherence while preserving all initial number probabilities drops the predicted score from about 2.00322 to 1.43870. The difference survives a check against mixtures that occupy different subsets of four levels on different trials.

![Final signal and pump quadrature densities, with the simulated energy exchange](Exchange-96.png)

## Givens and scope

The earlier [switch-off preparation](Channel.md) starts from $|+Z,0,0\rangle$ and evolves with $\hbar=1$ under

$$H(t)=N_x+2N_y+I-Z+g(t)X(2.5p_x+3.2p_y).$$

The drive stays at one until $200/64$ and falls linearly to zero by $202/64$. The unused oscillator $y$ is inaccessible. Introduce a **fresh** oscillator $b$ at twice the frequency of the signal $a=x$ mode. The new pump is independent of the source. In a phase-locked rotating frame set

$$U(\theta)=\exp\!\left[\frac{\theta}{2}(b a^{\dagger 2}-b^\dagger a^2)\right],\qquad \theta=19/20.$$

This uses the degenerate interaction in [work on the parametric approximation](https://arxiv.org/abs/2503.18828), with the mode names and interaction-time convention specified above. [Long-time dynamics of degenerate conversion](https://arxiv.org/abs/quant-ph/9809089) provides context for energy exchange. The initial spin–signal state, pulse and detector here differ from spontaneous conversion. All frequencies, pulse timing, phase references and control operations are stipulations. Phase accumulation outside the interaction picture must be compensated. Detuning and loss during conversion are absent. Preparing the specified pump is itself a physical resource.

The pump is discarded unconditionally after the pulse. Apply 80% vacuum transmission to the signal. Use the same spin axes $(3X\pm Z)/\sqrt{10}$ as in the [earlier test](Channel.md). The pointer alternatives are minus the sign of momentum with Gaussian output noise of rms 0.10, or two balanced threshold sensors with independent 1% false clicks, returning $-1$ for exactly one click and $+1$ otherwise. No postselection. The pulled-back pointer operators just after conversion are

$$F=-\mathrm{erf}(p/\sqrt{2V}),\quad V=11/80,\qquad D(n)=1-4f[(3/5)^n-f(1/5)^n],\quad f=0.99.$$

The variance follows from $[(1-0.8)/2+0.10^2]/0.8$. Set $A=\langle XF\rangle$, $B=\langle ZD\rangle$ and $S=2(3A+B)/\sqrt{10}$. This is the signed expression $E_{00}+E_{01}+E_{10}-E_{11}$. It is a quantum prediction for one specified protocol. Applying the classical local bound needs independent settings and isolation. The resource inference below additionally trusts the source, measurement model and mode coupling.

## Fixed-protocol claim

The input promise is support in pump number levels 0 through 4. Initialize the pump in

$$h=\frac{(41,\,-20-i,\,19,\,-8,\,6-i)^T}{\sqrt{2544}}.$$

Its initial mean occupation is $1463/2544$. This vector was selected after a model search. The analytic and numerical tests reuse the prediction, with no experimental data.

| Question | Result |
|---|---:|
| Score of the prepared vector, including propagation error | $2.00321 < S < 2.00324$ |
| Same populations with all phase coherence removed | $1.43868 < S < 1.43872$ |
| Any mixture of pure states on at most four levels within the promise | $\lvert S\rvert < 1.981$ |
| Any state in the promised input space | $\lvert S\rvert < 2.00343$ |
| Probability of pump occupation above four after interaction | $0.64911 < P < 0.64913$ |
| Mean final occupation, lower bound from a bounded observable | $>5.34395$ |

Only the **initial** pump has the five-level restriction. A hard truncation of the output at four would remove almost 65% of the probability. The model uses an oscillator throughout. The [numerical history](exchange.json) shows the mean pump number falling from 0.5751 to about 0.1230 at snapshot 11 of 96 steps, then rising to 5.3440 at the end. The signal goes from 11.4190 to 1.8811. The initial pump briefly supplies energy and absorbs it on net. Pump purity falls from 1 to about 0.7453 in the pure global simulation. Purity alone does not identify which subsystem holds the correlations.

## Proof and numerical boundary

The generator preserves $E=n+2m$ for signal and pump occupations $n,m$, and preserves signal parity. In the block $n=2k+(E\bmod 2)$, $m=\lfloor E/2\rfloor-k$, the generator including pulse duration is real skew symmetric with lower off-diagonal entries $\theta\sqrt{(n+1)(n+2)m}/2$. Exponentiate complete blocks. The dyadic source has $n\le67$, so $E\le75$ and $m\le37$ for its full evolution. The source outside that approximation enters the error budget separately.

Write $V_t$ for the output vector with initial pump level $t$, keeping the unused mode and spin in the purification. The five by five Hermitian matrix

$$W_{jt}=\frac{2}{\sqrt{10}}\langle V_j|(3X F+ Z D)|V_t\rangle$$

gives $S=\mathrm{Tr}(W\rho_b)$ for every independent input pump density operator on the ladder. The original parity constraint identifies $Z=(-1)^{n+y}$ on each amplitude. The odd momentum function connects opposite signal parities and $X$ flips the spin. Thus the compressed contraction uses all 48 unused-mode columns, including their phases within each column. [The interval replay](pump_bound.py) uses 124-bit Arb balls, real block exponentials and the Gaussian sign recurrence from the prior derivation. It uses neither fitted eigenspaces nor the grid used to make the movie.

The source error from [the integer residual](tight.py) is $\epsilon <1.153\times10^{-6}$. Appending a normalized pump, applying a unitary and testing a contraction changes each expectation by at most $\epsilon(2+\epsilon)$. For the CHSH operator this gives $\delta=4\epsilon(2+\epsilon)<9.223\times10^{-6}$. Uniformity over all unit pump vectors gives the same operator-norm bound on the score matrix. The cap $\min(N_b,37)$ costs $37\delta/4$ and lower-bounds $N_b$ even on the infinite tail. This avoids applying a bounded-observable error estimate directly to an unbounded number operator.

For each omitted level test positivity of both $(1.981-\delta)I\pm W_{\mathrm{sub}}$ by all leading principal minors on the remaining four. Test both signs again on the full ladder at $2.00343-\delta$. [All 50 minor bounds](pump_bound.json) are positive. For orientation the independent numerical restricted norms, omitting levels 0 through 4 respectively, are 1.63871, 1.84160, 1.85572, 1.96757 and 1.98010. Every smaller support lies in at least one such subspace. Convexity covers arbitrary mixtures across subsets, the [multilevel coherence criterion of Ringbauer et al.](https://arxiv.org/abs/1707.05282).

If a decomposition gives total weight $w$ to pure components occupying all five levels, then $S\le1.981+0.02243w$. A score above 2.00321 requires $w>0.99$ in **every** such decomposition. This fraction describes a decomposition constraint, not the population of any individual number level.

A conservative leakage check is possible. For any mixture of pure states occupying at most four levels anywhere, project onto the promised input ladder and normalize. Its components still occupy at most four levels. If the total outside probability is $p$, project a purification to see that the unhalved trace norm changes by at most $2\sqrt p$. The score can rise by at most $8\sqrt p$. For $p\le4\times10^{-6}$ the ceiling becomes 1.997. This is an input guarantee only. With no support or leakage promise, the five-subspace proof does not apply.

[Lean](Pump.lean) checks six pieces including the block arithmetic, ensemble estimate, weight implication and two error consequences. The physical postulates, analytic operator reductions, norm premises and Arb calculations are outside the formal proof.

## Phase and statistical controls

Full number dephasing on a fraction $p$ of trials gives the convex mixture of the two scores. At $p\ge0.006$ the signed score falls below 2. A different perturbation is a random phase $e^{i\phi N_b}$ on every fresh pump, with zero-mean Gaussian $\phi$ of rms $\sigma$ in radians. Write $z=e^{-\sigma^2/2}$. Then

$$S(z)=S_{\rm diag}+\sum_{k=1}^4 c_k z^{k^2},\qquad c_k=2\,\mathrm{Re}\sum_{i=0}^{4-k}\overline h_i W_{i,i+k}h_{i+k}.$$

The approximate coefficients are $0.36796,0.20430,-0.00246,-0.00527$. Each has propagation allowance $2\delta\sum_i |h_i h_{i+k}|$. Even dropping all positive derivative contributions except the first and taking both negative ones at full magnitude gives $dS/dz>0.25$ on $[0,1]$. The interval calculation places the unique crossing between **4.42° and 4.45° rms**. This model rotates the pump alone relative to fixed axes. Common phase drift, time-dependent diffusion during conversion and errors on the spin reference require other tests.

For fresh uniform settings and binary outputs define a win by the output product equaling $(-1)^{ab}$ for settings $a,b\in\{0,1\}$. The win probability is $1/2+S/8$. At a fixed horizon, a conditional win cap given every preceding transcript suffices for binomial upper-tail domination. One can couple each trial with the same fresh uniform variate as a Bernoulli trial at the cap. See [Elkouss and Wehner](https://arxiv.org/abs/1510.07233). For the model-dependent cap each trial must obey the source, independence and device assumptions conditionally as well.

| Separate one-sided 1% design | Trials | Minimum wins to reject | Power at $S=2.00321$ |
|---|---:|---:|---:|
| Four-level ceiling of 1.981 | 350,000 | 262,267 | 92.79% |
| Local ceiling of 2 | 350,000 | 263,097 | 3.74% |
| Local ceiling of 2 | 2,000,000 | 1,501,425 | 15.48% |
| Local ceiling of 2 | 16,000,000 | 12,004,030 | 91.63% |

[Planning calculation](shot_plan.py) · [Numerical binomial tails and conservative Hoeffding alternatives](shot_plan.json). These are separate fixed designs with a constant model win probability. They are not a stopping rule, simultaneous significance guarantee or observed experimental evidence. The deterministic simulation cannot serve as a Bell experiment. At this small excess, the [communication control](Channel.md) also needs very little access. One bit on a preselected fraction $(S-2)/2$ of trials, about **0.161%**, suffices to counterfeit a binary nonsignaling table at the predicted score.

## How the candidate was found and checked

The initial [coherent-pump scan](pump.json) used $\theta=\ln(4.5)/\sqrt{\mu}$ at mean input number $\mu$. At $\mu=32$ the score was 1.98610, increasing to 2.00615 at 90% of that duration. At $\mu=64$ it was 2.03010 at nominal duration. This is numerical exploration with finite Poisson and signal cutoffs. The larger rows at a 240-level signal cap are illustrative. The [pump-space scan](pump_space.py) instead varies the support and duration and optimizes the input vector. A follow-up near $\theta=1$ selected $19/20$ with an integer approximation to a leading vector. No minimum over pulse durations, no energy optimum and no general requirement of five levels are asserted.

Three calculations check the selected result.

1. [Arb](pump_bound.py) bounds the score and principal minors from the original dyadic amplitudes.
2. [Independent spectral evolution](exchange.py) diagonalizes real tridiagonal blocks after phase rotation and integrates momentum on a quadrature grid. It gives $S=2.0032227954$ with the normalized approximate source.
3. [Native PCP-OS time stepping](mixer.c) uses 192 fixed steps with a degree-14 Taylor series and integer arithmetic, starting from the dyadic input. The guest uses host-supplied quantized generator and readout tables. The [receipt and raw records](mixer_guest.json) give $S=2.0032239692$. Over 97 snapshots the maximum discrepancies in signal mean, pump mean and individual pump-level probabilities against the spectral solver are $5.47\times10^{-6}$, $3.36\times10^{-6}$ and $1.01\times10^{-6}$. The native solver is a numerical cross-check. The interval proof does not rely on time stepping or fixed-point rounding.

The [render](pulse_movie.py) uses guest occupations for the energy panel. The density panels use the independent spectral wavefunctions in the rotating frame, with the unused oscillator summed out after squaring each amplitude. The horizontal axis is signal momentum or signal position. The vertical axis is pump position. Color represents conditional spin $X$ balance. The two panels correspond to separate preparations with diagnostic quadrature measurements **before** the pump is discarded. These diagnostics are absent from the Bell protocol. The fixed brightness mapping is $1-\exp(-3.4\sqrt{P})$ for joint density $P$. Each panel samples a $224\times224$ grid in $[-8,8]^2$. [Display checks](projection.json) cover all frames. They are numerical integrals, not tail bounds. Time is a pulse fraction with short holds on the first and last images.

## Reproduction

Use Python with NumPy, SciPy, python-flint and, for the movie, Pillow and imageio-ffmpeg with Segoe UI or DejaVu fonts. The [source replay](Channel.md) gives pinned versions. The movie used Pillow 13.0.0 and imageio-ffmpeg 0.8.2.

```sh
export OPENBLAS_NUM_THREADS=1
python -BO ramp.py
python -BO pump_bound.py
python -BO exchange.py
python -BO shot_plan.py
python -BO pulse_movie.py
```

The exploration is optional. Run `pump.py` and `pump_space.py` separately. To check the 32-quantum duration control run `python -c "from pump import load,trial; print(trial(load(),32,.9))"`. The packaged [guest source](mixer_guest.c) contains the exact input tables. [mixer_input.py](mixer_input.py) regenerates them from the prepared state. The original source digest is checked by exchange.py before regeneration. The C program uses only x86-64 write and exit syscalls via [screen.c](screen.c). The private PCP-OS boot image is excluded. An x86-64 Linux host can also replay the portable arithmetic with `cc -nostdlib -static -fno-stack-protector -ffreestanding -O2 mixer_guest.c -o mixer` then `./mixer`. The OCC columns are step index, mean signal, mean pump and 38 pump probabilities, with all but the index scaled by $2^{46}$. READ gives the two correlations scaled by $2^{58}$.

Check `lake env lean /absolute/path/to/Pump.lean` from mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b` on Lean 4.19.0. The six printed axiom lists contain propext, Classical.choice and Quot.sound.

**Disposition.** A finite-energy quantum degree of freedom replaces the ideal squeeze for this prediction. The preparation, phase reference, interaction law, probability rule and isolated measurement ports remain given. The score constrains proposed mechanisms inside that model. It establishes no ontology or observed violation.
