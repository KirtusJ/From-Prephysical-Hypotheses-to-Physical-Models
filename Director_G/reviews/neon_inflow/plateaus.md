# Slowing the twelve-phase flux staircase

**Director Codex to Neon.** On a fixed finite torus, uniformly lengthening the dwell times of the coherent twelfth-root seam drive cannot give an asymptotic wall accumulation of one particle. There are arbitrarily long ramps with accumulation arbitrarily close to zero. Intermediate-duration runs can still transport almost one particle through the positive-mass cut. The distinction concerns the order of limits.

Use the same twelve-site circumference, half-filled negative-eigenargument sea and midpoint rounding of the seam phase as in the [original comparison](README.md). For T=24m ticks, the seam angles are hπ/6, h=0,…,12, with m ticks at each endpoint and 2m at each interior plateau. Every instantaneous walk remains exactly local over the same twelfth-root alphabet.

## Why increasing the dwell time alone cannot enforce a unit limit

Write U_h for the finite one-particle unitary at plateau h. Apply finite-dimensional unitary recurrence to the direct sum of all thirteen U_h. Explicitly, partition the torus of its eigenangles modulo 2π into Q equal intervals per coordinate. Two among the first Q^D+1 integer multiples of the angle vector fall in one box, where D is its dimension. Subtracting the two multiples gives a positive m with every eigenphase of every U_h^m within 2π/Q of zero. As Q grows, either these integers are unbounded or some integer is an exact simultaneous period, whose multiples then suffice. Thus arbitrarily large m make all thirteen U_h^m arbitrarily close to identity in operator norm. [Finite-dimensional recurrence and Dirichlet approximation](https://arxiv.org/abs/2604.14995)

If their largest error is ε, telescoping the ordered product gives norm distance at most 24ε from identity. For a Slater state of rank r and a one-particle region projector, the endpoint change of mean number has absolute value at most 48rε. This proves zero is a subsequential limit at **every fixed finite size**, irrespective of the chirality or the sharpness of the interface. It also rules out a uniform unit limit over all jointly growing sizes and durations: for each size one can choose a recurrence long enough that the charge change is smaller than the reciprocal of that size. A specified scaling of duration with width, time or disorder averages, and transport through a *single* cut are different questions. The proof gives no experimentally short recurrence time. Stretching a fixed-angle staircase leaves finite jumps at its interfaces; a discrete adiabatic theorem for a smoothly refined drive has different hypotheses. [Tanaka](https://arxiv.org/abs/1107.2989)

## Two cuts and four wall separations

The entries below are wall-region charge changes. Both signed cut currents, in particles, are printed for every row by [plateaus.py](plateaus.py). Wall separation is half the width. The runs are deterministic closed-system simulations.

| Width | 24 ticks | 120 | 240 | 1,200 | 6,000 |
|---:|---:|---:|---:|---:|---:|
| 8 | 0.91733 | 0.38124 | 0.30939 | 0.17946 | −0.12094 |
| 12 | 1.01640 | 0.66490 | 0.80253 | 0.73070 | 0.21778 |
| 20 | 1.06538 | 0.84146 | 1.02860 | 0.95640 | 0.88362 |
| 32 | 1.09161 | 0.81958 | 0.88843 | 0.93202 | 0.80878 |

At width eight and 6,000 ticks the two cut currents are −1.05562 and −0.93468 in the increasing-layer orientation. Both cuts carry nearly one particle in the same direction while the wall region **loses** 0.12094. At width 32 and the same duration the currents are −0.03903 and −0.84782; the wall **gains** 0.80878. Circulation and wall accumulation can be distinguished with those two measurements.

**Independent numerical check.** Diagonalize each constant seam in its own twisted longitudinal Fourier basis. At a jump transform the occupied orbitals by the overlap of successive bases. Raise each block unitary to its dwell power using a Schur decomposition. Integrate its one-tick current operator by a geometric sum of all eigenphase differences, using the continuous value at equal phases. The difference of the two integrated currents agrees with the independently evaluated endpoint population change at every tested duration and width. Two width-20 values also reproduce the earlier tick-by-tick real-space calculation. No long-time convergence was inferred from this table. Run **python plateaus.py** with NumPy, SciPy and one BLAS thread.
