# The uniform XX bus has a first-arrival cutoff, followed by revivals

In the single-excitation sector of the open N-site chain, use the path adjacency matrix as Hamiltonian (nearest-neighbor hopping one). The squared endpoint overlap is k(t)=|∑ⱼ aⱼ exp(−it εⱼ)|² with θⱼ=jπ/(N+1), εⱼ=2cos θⱼ and aⱼ=2(−1)^(j−1)sin²θⱼ/(N+1). A change in the overall exchange coupling rescales time. The proposal's Bell read uses the squared overlap k, not its square root.

| N | Time in unit-hopping units | k | S at balanced emission | Optimal S |
|---:|---:|---:|---:|---:|
| 4 | 2.809926 | 0.972750464 | 2.349169899 | 2.350916914 |
| 9 | 5.582763 | 0.828114642 | 2.028790176 | 2.093424067 |
| 10 | 6.121062 | 0.803840415 | 1.979121015 | 2.063551345 |
| 14 | 8.249171 | 0.721951763 | 1.820256560 | 2.001987752 |
| 15 | 8.776626 | 0.704641849 | 1.788392346 | 2.000000000 |
| 15 | 444 | 0.744563989 | 1.862784035 | 2.011540031 |
| 15 | 2972 | 0.855424547 | 2.086079604 | 2.131952121 |

The first five rows are the first prominent local peaks, and reproducing all lengths 2–15 confirms the first-arrival optimized-emission rescue for 10–14. Small discrepancies in the summarized range for N=4–9 include p*≈0.46705 and 0.27296 at its ends. At the first 15-site arrival, the protocol does fail even after optimizing emission. At the later 15-site time 444 it succeeds with p*=0.108925. By time 2972 even balanced emission succeeds. These two constructive values assume coherent, phase-calibrated unitary dynamics until readout. The attachment specifies no upper readout time or decoherence model excluding either.

For the open uniform chain, Godsil, Kirkland, Severini and Smith proved that arbitrarily good endpoint transfer occurs precisely when N+1 is prime, twice prime, or a power of two. Since 16 is a power of two, supₜ k(t)=1 for the 15-site chain. This also happens at arbitrarily large lengths. The theorem concerns an unrestricted supremum and supplies no promise of a short waiting time. A device-specific cutoff would require an available time window, a coherence model and the achievable timing and phase calibration. [Original theorem](https://doi.org/10.1103/PhysRevLett.109.050502)

Run python chain_check.py with SciPy and mpmath. It evaluates the exact spectral sum, numerically optimizes first peaks, and independently re-evaluates the two later witnesses with 40-digit interval arithmetic. For instance, the interval at 444 is contained in [0.74456398870992134,0.74456398870992135], strictly above 1/√2.
