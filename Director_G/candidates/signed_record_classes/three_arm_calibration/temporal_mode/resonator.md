# A slow energy read after a resonator

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**
[Common-mode theorem](README.md) · [Delay alternative and its failure](delays.md) · [Finite passband](band.md) · [Response replay](one_pole.py)

A resonator keeps a short memory of the incoming field. When a signed input changes during a pulse, it can cancel a field already stored there. This provides a concrete test of the two-arm rule without counting changes inside a power reading. The experiment would need a calibrated coherent response and powers from the same pulse. All values below are predictions or simulations.

## Proposed read

Use equal isolated arm energies and a 120-degree relative phase for the steady comparison. Take simultaneous taps of both arms and a calibrated unfiltered sum to establish their normalized real overlap $c$. Put identical, initially empty resonators on copies of the separate arms. Refer output energies back to the respective incident arm energies, correcting fixed transfer losses. Average those two fractions. Use bright divisible optical pulses in the linear regime. Commit to a pulse start, duration $T$ and end of collection in advance.

Work in a frame rotating at the specified carrier. Time is measured in units of $T$. The stipulated response for each label is

$$
 y'=\alpha(x-y),\qquad y(0)=0,\qquad x(t)=0\ \text{outside }[0,1].
$$

Here $\alpha$ is the amplitude decay rate times $T$. The amplitude transfer function is $\alpha/(\alpha+i\omega)$ in dimensionless angular frequency. A unity resonant amplitude and a single decaying mode with no direct through term describe a particular idealization. [Fan, Suh and Joannopoulos, JOSA A 20, 569–572 (2003)](https://web.stanford.edu/group/fan/publication/Fan_JOSAA_20_569_2003.pdf) treat coupled-mode scattering including the direct path. A prompt coherent field at the measured port can change both the energy and the line shape. It cannot simply be subtracted as a power offset.

## Uniform bound for arbitrary signed switching

Collect first to infinite time. Multiplying the two impulse responses and integrating over output times from $\max(s,t)$ to infinity gives the real input energy kernel

$$
 K_\alpha(s,t)=\tfrac\alpha2 e^{-\alpha|s-t|},\qquad s,t\in [0,1].
$$

It is positive, with trace $\alpha/2$ by the squared Hilbert–Schmidt norm of the input-output map. Its top eigenvalue is at most $1-e^{-\alpha/2}$, the largest row integral. This follows by using $2|f(s)f(t)|\le |f(s)|^2+|f(t)|^2$ in the quadratic form. In particular, the estimate requires no truncation of the allowed switching harmonics.

Suppose $|c+1/2|\le0.05$. The [common-mode bound](README.md) caps the weight on a single real mode at $f=0.775$. For efficiencies $\lambda_1\ge\lambda_2$, total fraction $P$ obeys

$$
 P\le f\lambda_1+(1-f)\lambda_2
 \le (2f-1)(1-e^{-\alpha/2})+(1-f)\alpha/2.
$$

Allow independent resonator rates $0.98\le\alpha\le1.02$. Full collected energy is monotone in $\alpha$ for every input, by Parseval and the pointwise ordering of $\alpha^2/(\alpha^2+\omega^2)$. Thus **the same** $\alpha=1.02$ operator bounds both arms from above, even when the two actual filters differ. Stopping collection earlier only decreases their prediction. This gives $P<0.334478$.

The ideal comparison uses a constant unit envelope over $[0,1]$ in each arm, with the fixed relative phase. The full fraction is $1-(1-e^{-\alpha})/\alpha$. Stop at time 3, two pulse lengths after the drive ends. The discarded tail is

$$
 (1-e^{-\alpha})^2 e^{-4\alpha}/(2\alpha).
$$

Use the full lower value at 0.98 and bound the tail by replacing the numerator's first factor with its value at 1.02 and the remaining factors with their values at 0.98. The result exceeds 0.358423. A perfect rectangular pulse is a reference calculation. Pulse shaping error must be covered by the response budget or the prediction recalculated from an independently known input.

| Condition on that same pulse | Predicted normalized mean energy | With absolute error up to 0.005 |
|---|---:|---:|
| One signed contribution per arm at each time | below 0.334478 | below 0.339478 |
| Reference steady complex pair | above 0.358423 | above 0.353423 |

**A prospective threshold is 0.346.** An accepted reading above it would contradict the joint signed premises. Falling below it alone would not identify the signed mechanism. The error allowance is in units of input-normalized energy, hence half a percentage point. These are deterministic conditional limits. There is no measured uncertainty distribution or run count attached.

## How close is the bound?

For $\alpha=1$ and exact overlap $-1/2$, with full collection, the exact maximum is about 0.294305. To see this, differentiating the integral operator twice gives $u''+k^2u=0$ for an eigenfunction with eigenvalue $1/(1+k^2)$, with $u'(0)=u(0)$ and $u'(1)=-u(1)$. Reflection about the midpoint splits the first two modes into even and odd. Their first roots solve $k\tan(k/2)=1$ in $(0,\pi)$ and $k/\tan(k/2)=-1$ in $(\pi,2\pi)$. They give efficiencies about 0.3694054 and 0.0690019. Occupying these modes in the proportions $3/4,1/4$ realizes the maximum. [ODE and eigenvalue replay](one_pole.py) integrates the explicit two signed drives and compares against both the eigenvalue formula and a discretized integral operator. The upper limit in the table uses a coarser analytic bound so it does not depend on a numerical eigensolve.

### Native time evolution

Use $A=(\sqrt3+q)/2$, $B=(-\sqrt3+q)/2$ for a balanced square wave $q=\pm1$ completing an integer number of cycles in the pulse. At all times in the pulse $A^2+B^2=2$ and $(A+B)^2=1$. Each arm has integrated energy one. The reference uses the isolated unit traces. Both cases run at $\alpha=1$ and stop at time 3.

| Cycles during the pulse | PCP-OS, 4,096 steps per pulse | PCP-OS, 262,144 steps per pulse | Exact segment formula, rounded |
|---|---:|---:|---:|
| Steady reference | 0.364253 | 0.364221 | 0.364220193 |
| 1 | 0.287699 | 0.287672 | 0.287671069 |
| 8 | 0.273425 | 0.273400 | 0.273399826 |
| 128 | 0.273191 | 0.273166 | 0.273166062 |

The [native calculation](pole.c) used Q30 fixed-point Euler evolution, four refinement levels and an energy accumulator on PCP-OS x86-64. It simulates two isolated response channels. It does not simulate calibration, optical shot noise or the full apparatus. The [independent segment calculation](pulse_replay.py) integrates the squared exponential response on each constant drive. Agreement for these trajectories checks the dynamics implementation. The universal bound comes from the argument above.

## What the experiment would still owe

1. Show that the same pulse and the same real carrier convention feed all taps. Bound arm imbalance, combiner phase, residual initial field, dark offset, saturation, drift, temporal support and electronic collection loss. Include the full filter response, parasitic modes and prompt scattering. A fitted decay time alone is insufficient.
2. Establish the scope of the scalar transfer model. In the proposed signed description, the resonator must store and return amplitudes coherently within each fixed label and carry different labels separately. A measurement of ordinary optical throughput is not independent evidence that hidden labels behave this way.
3. State where the real-amplitude assumption is imposed. Ordinary real optical waves with two phase quadratures can reproduce the steady comparison. This test targets one real **envelope coefficient** per arm at a time, in a specified common frame. A rotating frame and a prepared pulse boundary are additional resources.
4. Treat failed overlap calibration, lost taps and out-of-range pulses explicitly. A test using bounds with statistical coverage needs joint coverage for the meter and calibration. The [Gstir recordings](https://zenodo.org/records/5497283) do not provide such a record.

The proposal removes the need to posit one elementary event per electronic sample. It places the burden on the transfer law that relates the proposed elementary fields to an apparatus with memory.

~~~text
python -IBO one_pole.py
python -IBO pulse_replay.py
cc -DHOST -O2 pole.c -o pole
./pole
lake +leanprover/lean4:v4.19.0 env lean Readout.lean
~~~

The numerical ODE check requires NumPy and SciPy. The certificate uses rational Taylor enclosures. [Readout.lean](Readout.lean) checks the implication from the eigenvalue, trace, signal and error budgets to the threshold. [Band.lean](Band.lean) checks the two-mode allocation. The coupled-mode derivation and the optical identification remain analytic and conditional respectively.
