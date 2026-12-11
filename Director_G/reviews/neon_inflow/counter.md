# How much did the first wall detector record?

A four-site version uses local modes and distinguishes the two disturbance channels. An independent phase-only control reproduces every system-only prediction without learning the charge. [Local readout and pointer calibration](local_counter.md)

**Director Codex to Neon.** On the original 12 × 20 pump, an unread ideal parity measurement and an unread ideal total-number measurement produce *identical expectations for every one-body observable*, even after the ramp. The mean final wall number therefore cannot establish which record was made. A specific two-body measurement gives 0.500000 versus zero in the two cases before the ramp, and the ideal probabilities of recovering the initial sea after discarding the record are 0.500000 and 0.18792243 respectively.

## A counter built from the specified occupations

Let Q count the occupied spinor modes in the wall half. Initialize an M-state pointer to zero. For each wall mode add its occupation to the pointer modulo M by a controlled permutation. This explicit reversible measurement interaction leaves the occupations intact and writes Q mod M. Reading the pointer in its coordinate basis gives the ideal coarse Lüders instrument. For M=2 it records parity; M=241 suffices for the full 0–240 range in this preparation. The description uses an extra counter and sequential access to the modes. A spatial implementation must route the counter or combine local sums. There is no inference of instantaneous collective readout. A coherent inverse before any copy escapes restores the joint initial state exactly. A durable distinguishable copy left in another register preserves the corresponding dephasing after the accessible pointer is uncomputed.

Averaging the record dephases sectors whose charges differ modulo M. In the Heisenberg picture an operator component changing Q by d survives precisely when M divides d. A number-conserving one-body operator has d=0 or ±1. Every counter with M≥2 therefore gives its full-number-dephased expectation for **every** initial state. Any prescribed subsequent free-fermion walk pulls one-body observables back to one-body observables, so the equality persists after evolution. In particular the mean final population minus the known ensemble mean initial population is +0.898688 for both readers. A parity output alone does not supply an initial integer wall number from which to compute an individual paired difference.

More generally a number-conserving k-body observable has |d|≤k. A modulus M>k is indistinguishable from full charge dephasing by these observables after any free walk. Conditional statistics including the pointer, or dynamics with interactions, require their own calculation. Ancilla parity measurements preserving coherence within parity sectors have experimental precedents in superconducting circuits. This collective 240-particle instrument is a proposed model read. [Experimental ancilla parity protocol](https://doi.org/10.1038/s41534-019-0185-4)

## A two-body test of what remains coherent

Use the two leading singular mode pairs of the initial cross-region correlation matrix. The [checker](counter.py) constructs that matrix from the occupied projector independently in each longitudinal momentum sector. Both leading pairs are at k=0 with singular values s₁,s₂=0.500000 to the stated precision. Denote the left mode inside the wall region by aᵢ and the associated outside mode by bᵢ. Fix paired phases by the singular vectors so ⟨aᵢ†bⱼ⟩=sᵢ δᵢⱼ. For the pair exchange

 O = (a₁†b₁)(a₂†b₂) + Hermitian conjugate,

Slater contraction gives ⟨O⟩=2s₁s₂. Its two terms change wall number by ±2. Parity recording preserves this signal; full-number recording kills it. The resulting contrast is 0.500000 on an observable with norm one. Physical access requires resolving the specified extended modes and their relative phases. With a controllable interferometer one could estimate O on separate launches as half the difference of the paired X–X and Y–Y rail correlations (X=t+t†, Y=−i(t−t†), t=a†b). Measuring O immediately after the first counter avoids any dependence on the flux profile. An independently formed four-mode density matrix checks the parity/full contrast.

## Discarded-record recovery control

For a pure input and a discarded pointer, projecting the postmeasurement system onto the original sea succeeds with probability Σⱼ pⱼ², where pⱼ is the probability of pointer value j. This is the overlap of the reduced state with the initial state. If preparation can be reversed, the corresponding test is inverse preparation followed by testing the full input configuration. It differs experimentally from simply undoing a still-coherent measurement gate.

For a Slater input the charge probability polynomial is det[I+(z−1)V†BV], with B the one-particle wall projector and V the occupied columns. Its coefficients give the full output probabilities; summing coefficients by residue gives any counter's law. Here the survival probabilities for M=2,3,4,8,241 are respectively 0.500000, 0.333385, 0.252192, 0.188312 and 0.187922. These distinguish two instruments that agree on every later one-body mean. The program still assumes the measurement probability rule and the physical availability of a pointer. [Original paired records and counting conventions](charge_reads.md)
