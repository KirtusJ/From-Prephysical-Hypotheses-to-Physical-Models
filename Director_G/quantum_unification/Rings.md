# Gravitating clocks and energy bounds for a circular scalar cavity

[Article, 27 pages](output/pdf/Q16D%20-%20Gravitating%20clocks%20and%20energy%20bounds%20for%20a%20circular%20scalar%20cavity.pdf) · [Source](Rings.tex) · [Main statements](math/rngresults.tex) · [Build](checks/compose_rings.py)

The [quantum clock comparison](TimeDecision.md) requires a relative time shift. This study asks what a clock could measure if the apparatus had to gravitate and support the field itself. The calculation uses [classical circular Einstein gravity in 2+1 dimensions](math/rngconditions.tex), two thin rings, vacuum inside and outside, and a real scalar multiplet in between.

## Results

* **Communication.** At fixed radii the inner proper rate relative to the outer is $e^{-z}$ where $z=4GE$ and $E$ is the annular scalar energy in wave time. [Pressureless transparent rings](math/rngdust.tex) cannot maintain the required geometry for a full crossing when the field energy is positive. [Two signals received between the rings](math/rngmeasurements.tex) pose a different problem. With [reflecting supports](math/rngreflecting.tex) a separate test signal can cross in a sufficiently long interval.
* **Support.** Let $a=A/B$ be the inner to outer radius ratio. Impose the dominant energy condition, keep the exterior cone open and allow both ring masses to vary. The supremum of $z$ for all time is $1-a$ with at least two real components. For one it is $(1-a)/2$ [outside a countable set](math/rnggeneric.tex). The [strict exceptions](math/rngresonances.tex) are dense in a specified range of small ratios. When radii and masses are given, use the [two separate restrictions](math/rngfixed.tex).
* **Duration.** For every number of components, the supremum over preparations allowed to depend on the duration tends to $1-a$ as the [wave time interval](math/rngfinite.tex) increases. This order of optimization differs from requiring a single solution valid forever. A [duration given at infinity](math/rngcalibration.tex) needs separate treatment.
* **Calibration.** The bounds permit [surface matter chosen for a given pressure history](math/rngwalls.tex). For fixed tension and conserved phase momentum on each ring, [nearby equilibria](math/rngclocks.tex) exhibit an opposite trend in the material tick ratio and the proper time ratio. The loaded rings change circumference. A phase still needs a calibrated conversion to proper time.

## A test of the pressure restriction

The [two-frequency example](math/rngfinitecase.tex) has $z$ above the generic one-field supremum at an exceptional shape. Reversing the seventh harmonic preserves the energy but changes the normalized peak load at the outer wall from 0.99 to 1.07421875. The second peak exceeds the upper limit even when the mass may be chosen again.

* [Root enclosure and stresses](checks/rings_values.py) with [values](checks/rings_values.json). A contraction on a box certifies the common geometry with interval arithmetic. The phase comparison is analytic.
* [PCP-OS program](guest/Q16D_Rings.c), [serial output](guest/logs/Q16D_Rings.serial), [host comparison](guest/check_rings.py) and [results](checks/rings_guest.json). The guest integrated the radial equation on five meshes using fixed point arithmetic. It shares the host, and its approximate values cannot establish an exact resonance.
* [Display check](checks/rings_table.py) covering the table and 580 plotted pairs. [Lean plan](checks/verify_lean.py) and [record](checks/lean.json) include selected steps in [the odd derivative argument](lean/RingsParity.lean), [elimination](lean/RingsMoments.lean), [the peak inequality](lean/RingsCrest.lean), [the gain](lean/RingsResonance.lean) and [clock calibration](lean/RingsRates.lean). See the [scope of verification](math/rngrecords.tex) and [replay instructions](README.md).

The rings are circular, the field is classical and the comparison pulses are test signals. The model leaves stability against bending, the quantum dynamics of a loaded boundary and nondisturbing readout [unresolved](math/rngdiscussion.tex).
