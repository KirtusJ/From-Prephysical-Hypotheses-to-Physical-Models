# Two-probe Dicke-bus survival and thermal transfer

**Independent adjudication.** The five submitted finite-N vacuum survival probabilities and the harmonic limit reproduce for resonant collective exchange. At N=1 the reported unit survival is a coherent revival. Halfway through the pulse the survival probability is exactly zero. The two finite-temperature transfer examples also reproduce, specifically for a thermal state restricted to the maximal-spin Dicke ladder. Low population-transfer probability alone neither identifies bus saturation nor determines a Bell score.

## Vacuum spectrum and midpoint control

Use the rotating-frame interaction H=(σ_A⁺+σ_B⁺)J₋/√N+h.c., equal resonant probe couplings, vacuum of N initially down spins, pulse time T=π/√2 and unit normalized one-excitation coupling. Conservation of total excitation and permutation symmetry give a collective ladder with h_n=√[n(N−n+1)/N]. This is an excitation-conserving exchange model. The two-qubit probes and absence of detuning, counterrotating terms and dissipation are physical stipulations. [Tavis and Cummings, collective resonant exchange](https://doi.org/10.1103/PhysRev.170.379)

In the one-excitation vacuum-input sector the antisymmetric probe state is dark and the bright probe combination couples to the bus with √2. Thus |10,0⟩ transfers to −|01,0⟩ at T for every N. In the symmetric two-excitation block use |11,0⟩, |bright,1⟩, |00,2⟩. Consecutive couplings are c₁=√2 and c₂=2√(1−1/N); there is no third basis state for N=1. For N≥2 the eigenvalues are 0 and ±√(6−4/N). The orthogonal antisymmetric-probe state is also dark. The return amplitude for |11,0⟩ is [c₂²+c₁² cos(t√(c₁²+c₂²))]/(c₁²+c₂²). At N=1 this reduces to cos(√2t), with symmetric-block eigenvalues ±√2. The exclusion of a second excitation *on the bus* does not prevent transfer of the first.

| Bus size | Double-probe vacuum survival at T |
|---|---:|
| 1 | 1 |
| 2 | 0.134595306 |
| 4 | 0.491206773 |
| 8 | 0.655864945 |
| 16 | 0.727090749 |
| Oscillator | 0.789806011 |

## Which thermal state and which readout?

Use Gibbs weights for the uncoupled bus H₀=ωn and quote βω. With a uniform transverse drive the retarded linear-response ratio is the thermal commutator weight 1−2⟨n⟩/N, since every transition is at the same ω. On the full spin tensor product n is binomial, giving tanh(βω/2) for *every* N. On the symmetric ladder there is just one state per n=0,…,N, with weights proportional to exp(−βωn); these ensembles differ already for N=2. At N=1 both yield 0.761594, 0.462117, 0.244919 at βω=2,1,0.5. A linearly driven ideal harmonic oscillator has a state-independent retarded commutator.

For initial probes |10⟩ and symmetric-ladder bus occupation n, the dark probe combination has amplitude 1 and the bright return amplitude is cos(t√[2(h_n²+h_{n+1}²)]), with h₀=h_{N+1}=0. Hence the final occupation probability of exactly |01⟩ is (1−cos[π√(h_n²+h_{n+1}²)])²/4 at T. This readout includes the bus trace and requires both probe occupations to match the stated output. A read of B alone also counts final |11⟩ events.

| N | P(01), symmetric Gibbs, βω=1 | P(01), full Gibbs, βω=1 |
|---|---:|---:|
| 1 | 1 | 1 |
| 2 | 0.853371 | 0.685588 |
| 4 | 0.687630 | 0.655281 |
| 8 | 0.648761 | 0.623846 |
| 16 | 0.659202 | 0.611512 |

For full Gibbs, each lower total-spin j=N/2−d block carries multiplicity binom(N,d)−binom(N,d−1) and physical occupation offset d. Summing these weights gives the full column; explicit site-basis propagation independently checks N=1 through 4. The symmetric result already exceeds 1/√2 at N=2. Furthermore, the thermal harmonic bus with the same two-level probes at βω=1 gives 0.670767 in this readout. Its number-dependent exchange rotations can reduce probe-transfer probability even while its linear susceptibility remains temperature independent.

## Population transfer cannot substitute for Bell-mode overlap

An exact N=1 control separates these observables. For bus n=0,1 the transfer |10,n⟩→−|01,n⟩ is deterministic at T. For a vacuum probe input |00,n⟩ the output phases are +1 for n=0 and −1 for n=1. Tracing the thermal bus suppresses the magnitude of the vacuum–transfer coherence by |p₀−p₁|=tanh(βω/2), which vanishes at infinite temperature despite P(01)=1. With independent thermal resets between launches, these random relative phases can remove the two-copy interference. A shared stable sign can instead cancel between launches. The thermal Bell question requires the actual joint channel, initial bus preparation/reset, vacuum backgrounds and number-sector readout. The vacuum two-launch overlap threshold cannot be applied directly to the thermal population table.

[Executable replay](dicke_check.py) uses NumPy for independent site-basis diagonalization and standard Python for analytic collective-block and thermal calculations. The supplied note contained the figures in text; this reconstructs their conventions without relying on its original code.
