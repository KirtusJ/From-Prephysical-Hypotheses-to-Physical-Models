# Production of Dirac particles in an expanding spacetime

**S3 · 17 December 2026 UTC.** Save [DiracSpectrum.html](DiracSpectrum.html) as a local file and open it in a current browser with JavaScript, local workers and WebAssembly. When viewing the GitHub source, choose *Download raw file*. The application is self-contained. It makes no online requests. SHA-256 of the original S3 file is `5ede9ee38ffa71601da5e19174a813f9deea324dc5888f9706d5ae1dbfa1e262`.

## An experiment to try

At the default pulse, time evolution distinguishes two matter lists that agree in all ordered generator traces of lengths one through five. Compare both settings, or exchange the third and fifth components of the potential with **X′**. The separation disappears. The exchanged charge lists coincide and the two models give exactly the same result at each momentum. Restore **X**, then set $A=0$ and run. Expansion still produces pairs, but loses the distinction between these two lists. Set $d=0$ as well. Both mechanisms are now absent. **Reset** returns to the specified comparison.

[The observable](Test.md) is an inclusive spin sum averaged over particles and antiparticles. It can exceed one. The detector average uses uniform weight in $ds\,dz$, where $s$ denotes squared transverse momentum and $z$ longitudinal momentum, both in the outgoing comoving kinetic convention. Multiply the mean by $m_0^3/(400\pi^2)$ for the comoving number density in the bin. A local observer's late physical density is smaller by $(1+d)^3$. Changing $m$ holds the reference $m_0$ and detector coordinates fixed.

Playback shows a basis-dependent projection onto instantaneous positive energy states. The momentum coordinates label the same final modes throughout. The out state uses the asymptotic projector. The color range is shared across times for a fixed quantity and run. Check its labels after changing quantity or parameters. The visible rectangle is a guide to the region integrated. The displayed map is interpolated. Its values are never used to estimate the detector mean.

The numerical decision in [S2](Calculation.md) applies to the two stated hypotheses in the specified parameter box. The wider range of the controls is for exploration. In particular, a larger range is not covered by the error guarantee. The universal discrimination theorem in [the calibration note](Directions.md) uses separating directions. These two integer directions do not satisfy that condition.

## Reproduction

From this directory run the [S2 checks](Calculation.md) for the analytic comparison, control runs and interval bounds. Additional commands are

```text
python -IBO simulation/directions.py
python -IBO simulation/check_guest.py
python -IBO simulation/package.py fresh-output
node simulation/check_web.cjs
```

The [builder](simulation/package.py) needs Python, Clang and LLD with the WebAssembly target and support for a native shared library. It compiles [one C integrator](simulation/pulse.c) twice. A native reference map and time series fill the display during initialization. The worker performs the actual run using the embedded import-free binary. A fresh build goes in `fresh-output`. The Node check uses the delivered file, matches its source includes and challenges the embedded solver against the analytic expression. For a browser integration check with Playwright Core and a local browser, set `PULSE_TEST_DRIVER` to the module directory and `PULSE_TEST_BROWSER` to the executable. Run `node simulation/browser.cjs DiracSpectrum.html fresh-screenshots`.

Each run evolves 21,123 modes, including 2,304 independent quadrature modes and a separate map of 18,819 modes before reflecting the even distribution. Each mode advances two occupied spinors. The bin uses 4,096 time steps and 16 nodes per axis. The map uses 1,024 steps and a spacing of 0.1 in $z$ and 0.05 in $s$. The time interval runs from $-16\tau$ to $16\tau$, with the central eight pulse widths shown in playback.

For five checks at nominal, two varied, expansion-only and stationary inputs, Node 26.15.0 gave maximum absolute out-state differences from the analytic formula below $5\times10^{-8}$ at the map nodes and $1.3\times10^{-10}$ at identical quadrature. Across those tests, bilinear interpolation at cell centers differed by up to $0.0423$ in the displayed occupation. Do not infer the precision of a detector integral from a map pixel. The quadrature, finite time and continuum checks are separate. The offline interactive test passed in Chrome and Edge 159 with viewport widths from 320 through 1,536 pixels. It checks the exchange, playback, data download, stationarity, a setting outside the calibration box, reset and selected layout conditions.

## Additional execution in PCP-OS

A network-free x86-64 UEFI research guest ran [the application](simulation/guest.c) through [the loader](simulation/guest.py). The [serial output](data/pulse.serial) and [build record](data/pulse.json) are supplied for offline replay checks. Orders 8, 12 and 16 account for 4,176 quadrature modes. Across 27 charge means the largest discrepancies were below $4.85\times10^{-15}$ against the host and $3.02\times10^{-12}$ against the formula. The serial values are rounded to 14 decimal places.

The optional live guest command, `python -IBO simulation/guest.py --work WORK --out NEW`, needs the lab's Windows QEMU and firmware, research image, linker layout, compiler and PyFatFS. It writes a temporary copy and checks the immutable input hashes. The guest safety checks and the shared source do not constitute independent attestation. The browser application does not require PCP-OS.
