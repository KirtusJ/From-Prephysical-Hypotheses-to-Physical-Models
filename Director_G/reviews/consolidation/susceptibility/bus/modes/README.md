# Can local response calibrate a shared exchange mode?

The two-probe exchange test assumes that the oscillator excited at A is accessible at B. Two degenerate oscillators give a simple counterexample to identifying this property from local susceptibility. The same model gives a positive calibration using a cross-port read and an adjustable source pulse.

### Givens and stipulations

Use two independent harmonic coordinates with the same frequency, mass normalization, and damping in the linear calibration. Let port A drive and read a unit real vector a in their two-dimensional coordinate space. Let port B drive and read a unit vector b. In these units the retarded response matrix at frequency ω is

$$\chi(\omega)=L(\omega)\begin{pmatrix}1&r\\r&1\end{pmatrix},
\qquad L(\omega)=(\omega_0^2-\omega^2-i\gamma\omega)^{-1},\qquad r=a\cdot b.$$

This follows by solving the two forced scalar equations and projecting the displacements onto each port. The diagonal measurements agree for every frequency and every drive waveform whether the ports use the same coordinate (r=1) or orthogonal coordinates (r=0). At a regular frequency a calibrated drive at A and read at B instead measures r through the complex ratio χ_BA/χ_AA. Green functions in macroscopic electrodynamics likewise distinguish the observation position from the source position. [Macroscopic QED Green tensor and source definition](https://doi.org/10.1103/PRXQuantum.3.030327)

Using this r in an exchange prediction requires an additional premise: the strong, timed exchange gates must address the same linear combinations, keep their degeneracy, and have negligible dissipation during the pulses. Independent ringdown and full-transfer tests are relevant. In the vacuum one-excitation model a complete emission followed by a complete extraction then transfers population k=r². Neither local response nor a nonzero cross response alone demonstrates quantization.

### Mismatched modes and the choice of pulse

Start at A with one excitation. Emit with probability u=sin²θ_A and allow B to extract its entire bright mode. Trace out the oscillator. Its inaccessible orthogonal mode retains probability z=(1−k)u. The probabilities for A and B to carry the excitation are p=1−u and q=ku. The retained two-probe state has vacuum weight z and an unnormalized coherent component with amplitudes of magnitudes √p and √q. This trace differs from symmetric loss of an already balanced two-probe state.

Repeat on a fresh vacuum, with stable relative transfer phase. Apply the [two-launch analyzers](../README.md) at angle π/4 and assign +1 whenever a station has local total excitation other than one. The events where both logical qubits exist have weight 2pq and give 2√2. Both excitations on the same side, or both left behind, contribute 2 with total weight p²+q²+z². When only one excitation arrives, early and late are equiprobable at its station, so the traceless analyzer gives zero mean. Including every block,

$$S=2(p^2+q^2+z^2)+4\sqrt2\,pq.$$

Write A=√2 k−1 and B=k(1−k). Direct expansion gives S−2=4u[A(1−u)−Bu]. Some send fraction violates the local ceiling precisely when **k>1/√2**. For that range the maximum excess is A²/(A+B) at u=A/[2(A+B)]. At k=0.8 the balanced pulse gives 1.971371. Reducing the emitted fraction to 0.225436 raises the score to 2.059231. At k=1 the optimum returns to 1/2. The threshold is for this preparation, these detectors and their fallback rule. [Four-mode exchange matrices and end-to-end replay](check.py)

Lean verified the strict threshold and maximizing pulse across 0≤k≤1. The PCP-OS guest separately evaluated both fixed pulses over 41 overlap values. Tracing the inaccessible modes in the independent six-mode calculation matched all 82 plotted margins at the reported precision. [Lean certificate](ModeMismatch.lean) · [Guest observations and replay](guest/README.md)

![Change in Bell score above or below the local bound for two emitted fractions](guest/mode_mismatch.svg)

### Why a mean cross response still leaves an ambiguity

Allow a real transfer sign to change between launches. Compare two sources with k=1. The first draws a fair sign once per block and retains it for both launches. The second draws it twice independently. Each gives identical single-launch local spectra, zero mean cross susceptibility and unit full-transfer probability. Their two-launch Bell scores differ: 1+√2 versus 1+1/√2 at the fixed settings. This example averages over signs; individual signed transfer measurements within a block can distinguish the sources.

More generally let d denote the calibrated real mean cosine of the inter-launch phase difference. The crossed-sector contribution becomes 4pq(cosθ+d sinθ). For known d≥0 the best angle in this family is θ=arctan d. Replacing √2 by √(1+d²) in the margin then shows exactly when changing the emitted fraction can recover a violation. The requirement is k√(1+d²)>1. This assumes k fixed across both launches. An intensity-only pilot cannot establish d.

There is a conservative check even when the two launches are dependent. If their unit transfer phases Z₁,Z₂ have the same measured complex mean m, then positivity of E|Z₁+Z₂−2m|² gives d≥2|m|²−1 for d=Re E[Z₁ Z̄₂]. This is sharp: after an overall phase rotation take Z₁ and Z₂ at opposite angles ±arccos|m| and randomize their order. The lower bound is useful only when its sign and magnitude support the chosen analyzer. An independent calibration of the phase-difference moment addresses the shared-mode premise more directly. The source must retain the same law when pilots give way to science operations.

**Physical disposition.** Drive at one port and read at the other, check extraction into a fresh probe, and measure sign or phase stability over the actual two-launch separation. The three records constrain distinct assumptions. This construction explains why the scalar susceptibility section and the oscillator-transfer section cannot be joined on the strength of a common resonance frequency alone. It supplies a testable interface within a stipulated model. Identification of an underlying physical carrier remains open.
