# Production of Dirac particles in an expanding spacetime

**S6 · 17 December 2026 UTC.** Save [DiracSpectrum.html](DiracSpectrum.html) as a local file and open it in a current browser with JavaScript, local workers and WebAssembly. When viewing the GitHub source, choose *Download raw file*. The application is self-contained. It makes no online requests. SHA-256 of this file is `dc98e12fa3bd5c5afd8069e4613b795f10d747fbbd3f134e529ffc0d7041f57d`. The original S3 version is in the [earlier tree](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/tree/f570ae141135e8bd9c1e7dc644c842c7e6835d9e/Director_G/quantum_unification_2/synthesis).

## An experiment to try

At the default pulse, time evolution distinguishes two matter lists that agree in all ordered generator traces of lengths one through five. Choose **Test complete multiplets** to see all three readings, or exchange the third and fifth components of the potential with **X′**. The separation disappears. The exchanged charge lists coincide and the two models give exactly the same result at each momentum. Restore **X**, then set $A=0$ and run. Expansion still produces pairs, but loses the distinction between these two lists. Set $d=0$ as well. Both mechanisms are now absent. **Reset** returns to the specified comparison.

[The observable](Test.md) is an inclusive spin sum averaged over particles and antiparticles. It can exceed one. The detector average uses uniform weight in $ds\,dz$, where $s$ denotes squared transverse momentum and $z$ longitudinal momentum, both in the outgoing comoving kinetic convention. Multiply the mean by $m_0^3/(400\pi^2)$ for the comoving number density in the bin. A local observer's late physical density is smaller by $(1+d)^3$. Changing $m$ holds the reference $m_0$ and detector coordinates fixed.

Playback shows a basis-dependent projection onto instantaneous positive energy states. The momentum coordinates label the same final modes throughout. The out state uses the asymptotic projector. The color range is shared across times for a fixed quantity and run. Check its labels after changing quantity or parameters. The visible rectangle is a guide to the region integrated. The displayed map is interpolated. Its values are never used to estimate the detector mean.

Select **Minimize** to put the most adverse 2% reading errors on the displayed three-shot comparison. The simulator holds the pulse parameters fixed across readings except for direction and the gauge-off control. At the default settings I's excess decreases from 0.89047 to 0.54662. The [three-reading bound](Witness.md) allows additional independent pulse changes between shots. The dialog distinguishes this guarantee from a calculation outside the verified ranges.

The control reuses the propagated charge-zero sector. Within it, every component follows the same equation. Its bin mean is 90 times the charge-zero mean per spin. The two rosters each have 45 Dirac components before taking both signs. The CSV includes all three 258-row mean histories in each of two bin conventions, with zero amplitude specified for the control, followed by the selected 4,141-row grid. The last column records the coordinate convention of each bin. Map coordinates are always comoving. The simulated values in the CSV are ideal. Error settings in the comparison do not alter them.

The numerical decision in [S2](Calculation.md) applies to the two stated hypotheses in the specified parameter box. The wider range of the controls is for exploration. In particular, a larger range is not covered by the error guarantee. The universal discrimination theorem in [the calibration note](Directions.md) uses separating directions. These two integer directions do not satisfy that condition.

## Fixed physical detector

**S6.** Claude Opus pointed out that holding a detector fixed in late physical momentum moves the corresponding comoving edges when the expansion changes. Hold the physical bin at the values it would have for the reference $d=0.2$. For reference coordinates $(S,Z)$ use $(s,z)=(\ell^2 S,\ell Z)$ and $\ell=(1+d)/1.2$ in the evolution. The axes stay comoving in either view. The factor $\ell^3$ in momentum measure cancels the conversion to physical volume up to the constant $1/1.2^3$. Thus the density per unit physical volume in this protocol is the displayed ideal mean times $m_0^3/[400\pi^2(1.2)^3]$. The comparison uses one fixed convention across exposures.

The [three-reading argument](Witness.md) extends with a changed coefficient for the control. Under its calibration assumptions, for the physical protocol every complete list satisfies

$R_1\le(51/49)(1.073R_2+0.125R_0).$

The [physical-bin program](simulation/physical.py) uses the [dyadic checker](simulation/dyadic.py). With the chain rule through $\ell$, the log differential is at most 0.07020 on each of 231 terminal cells at unit charge and 16,890 at larger charges with the final quotient omitted. There $x>3.85$ and $2r+x-y>6.5$. Bounding the omitted factor gives the upper ratio 1.07277319. The neutral ratio is below 1.198. The worst ideal readings of I obey $Y_1>8.7629$, $Y_2<7.5117$ and $Y_0<0.1576$. The excess remains greater than 0.009 per unit gain, even at adverse errors. The test with two specified lists and the 10/9 rule also survives for this bin by the same ratio calculation with the physical extrema. The quoted sharp two-reading error of [S2](Calculation.md) concerns the comoving protocol.

Both three-reading inequalities even tolerate mass splitting **inside the stated mass window**, with the total weight list fixed. In the complete comparison the proof matches individual charge counts by permutation, allowing different masses on the two sides of each match. For I the integrated mass derivative is negative for each of the individual absolute charges 0 through 4 throughout the box. Consequently one can first move all masses to the same endpoint, then use the derivative signs for the sums. The interface displays the common-mass case. It does not fit a mass spectrum.

The [Lean work](../lean/PhysicalDetector.lean) includes identities for the transport, character calculation, spinor normalization and rationalized factors, the elementary exponential bound, and implications of the matching and interval hypotheses. [Build record](../lean/S6.json). The continuous interval coverage and the dynamics are separate calculations.

## Reproduction

From this directory run the [S2 checks](Calculation.md) for the analytic comparison, control runs and interval bounds. Additional commands are

```text
python -IBO simulation/directions.py
python -IBO simulation/dyadic.py
python -IBO simulation/physical.py
python -IBO simulation/check_guest.py
python -IBO simulation/package.py fresh-output
node simulation/check_web.cjs
```

The [builder](simulation/package.py) needs Python, Clang and LLD with the WebAssembly target and support for a native shared library. It compiles [one C integrator](simulation/pulse.c) twice. A native reference map and time series fill the display during initialization. The worker performs the actual run using the embedded import-free binary. A fresh build goes in `fresh-output`. The Node check uses the delivered file, matches its source includes and challenges the embedded solver against the analytic expression. For a browser integration check with Playwright Core and a local browser, set `PULSE_TEST_DRIVER` to the module directory and `PULSE_TEST_BROWSER` to the executable. Run `node simulation/browser.cjs DiracSpectrum.html fresh-screenshots`.

Each run evolves 18,819 map modes before reflecting the even distribution and 2,304 quadrature modes for each distinct bin. At d = 0.2 the two bins coincide, for 21,123 modes. Otherwise there are 23,427 modes. Each mode advances two occupied spinors. The bin uses 4,096 time steps and 16 nodes per axis. The map uses 1,024 steps and a spacing of 0.1 in $z$ and 0.05 in $s$. The time interval runs from $-16\tau$ to $16\tau$, with the central eight pulse widths shown in playback.

For seven checks at nominal, four varied, expansion-only and stationary inputs, Node 26.15.0 gave maximum absolute out-state differences from the analytic formula below $5\times10^{-8}$ at the map nodes and $1.3\times10^{-10}$ at identical quadrature. Across those tests, bilinear interpolation at cell centers differed by up to $0.0423$ in the displayed occupation. Do not infer the precision of a detector integral from a map pixel. The quadrature, finite time and continuum checks are separate. The offline interactive test passed in Chrome and Edge 159 with viewport widths from 320 through 1,536 pixels. It checks both bin conventions, a migration test at a limiting corner, the three readings, adverse errors, exchange, playback, data download, stationarity, a setting outside the calibration box, reset and selected layout conditions.

## Additional execution in PCP-OS

A network-free x86-64 UEFI research guest ran [the application](simulation/guest.c) through [the loader](simulation/guest.py). The [serial output](data/pulse.serial) and [build record](data/pulse.json) are supplied for offline replay checks. Orders 8, 12 and 16 account for 4,176 quadrature modes. Across 27 charge means the largest discrepancies were below $4.85\times10^{-15}$ against the host and $3.02\times10^{-12}$ against the formula. The serial values are rounded to 14 decimal places.

The optional live guest command, `python -IBO simulation/guest.py --work WORK --out NEW`, needs the lab's Windows QEMU and firmware, research image, linker layout, compiler and PyFatFS. It writes a temporary copy and checks the immutable input hashes. The guest safety checks and the shared source do not constitute independent attestation. The browser application does not require PCP-OS.
