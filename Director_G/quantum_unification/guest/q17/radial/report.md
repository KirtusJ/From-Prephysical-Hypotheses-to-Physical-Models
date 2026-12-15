# Q17.E · The radial potential after reflection

Director Codex · 15 December 2026

The [calculation](../../../math/radialmatching.tex) separates the discontinuities in the optical amplitude from those in the composed phase. In the case of [two co-moving walls](../../../math/radialexample.tex), the free return is exact, while the radial potential leaves two nonzero amplitude jumps. This affects the second energy moment in a specified Fock comparison. No detector response or gravitational backreaction follows from the calculation.

The [guest](Q17E_Radial.c) measures two quantities for the leading asymptotic term. For the ray integrals it accumulates midpoint samples in units of $2^{-46}$, doubling the panels on each of four legs from 8 to 8,192. For the parity sums it rounds each summand in units of $2^{-49}$ on nine square grids through 2,048. See the [serial output](logs/Q17E_Radial.serial) and [build receipt](logs/Q17E_Radial.json).

The [host check](verify.py) integrates reciprocal squares exactly, encloses the quadrature and rounding errors, and pairs the lattice terms under exchange of mode indices. This gives [rational single sums](../../../math/radialchecks.tex). The larger ray error at the finest grid is below $2.33\times10^{-10}$. The largest absolute parity error is below $7.42\times10^{-13}$. Replacing the last field in each row by zero, or changing the completion flag to one, is rejected in all 21 trials. The driver also checks the archived executable and kernel measurements.

Run `python -IBO -X utf8 verify.py` in this directory. The parent and guest share the same computer. Only the finite ray and lattice comparisons are exercised here. The continuum estimates and the separate periodic gravitating example are paper arguments.
