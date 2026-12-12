# Two-copy Bell score with unheralded symmetric excitation erasure

Each source copy distributes (|A⟩+exp(iφ)|B⟩)/√2 on two spatial modes. The copies occupy addressable local rails. With the same unknown φ on both, the alternatives A₁B₂ and B₁A₂ have the same phase. Whenever exactly one excitation arrives at each site they form a maximally entangled logical dual-rail pair. Local U(1) conservation permits arbitrary local rail mixers within this sector. Reverse Bob’s logical rail labels so the shared state is Φ⁺. Use (Z,X) for Alice and ((Z+X)/√2,(Z−X)/√2) for Bob. Their CHSH score in that sector is 2√2. A common random source phase is allowed; independently randomized phases destroy this coherence. Two-copy number-superselection Bell protocols have precedent in [Heaney, Lee and Jaksch](https://doi.org/10.1103/PhysRevA.82.042116).

Assume each complete distributed excitation survives independently with probability η. Loss produces vacuum with no source flags or extra rail tags, and each station outputs +1 whenever its local occupation is zero or two. All herald-independent source trials enter the score.

| Sector | Trial probability | Conditional CHSH score |
|---|---:|---:|
| Vacuum | (1−η)² | 2 |
| Exactly one excitation survives | 2η(1−η) | 0 |
| Both survive on the same side | η²/2 | 2 |
| Both survive on opposite sides | η²/2 | 2√2 |

In the one-survivor sector, equal losses for the two copies leave the occupied station’s dual-rail state maximally mixed. All four nondegenerate logical measurements are traceless, and the empty station returns +1. Vacuum and double occupation give a deterministic CHSH score of 2. The unconditioned score is

    S(η)=2(1−η)²+(1+√2)η².
    S(η)−2=η[(3+√2)η−4].

Thus the fixed settings violate exactly for η>4/(3+√2). At η=1 the unconditioned score is 1+√2, and at η=0 it is 2. The fully successful fraction η²/2 alone is not the Bell-test sample.

This threshold is also sharp when each setting may use an arbitrary binary qubit POVM on the one-particle sector, with the same fixed +1 fallback elsewhere. The score is separately affine in each binary effect, hence a maximizer can use only projectors. If one of the four logical settings is a constant, that station’s two measurements commute globally and the score is at most 2. Otherwise all four logical settings have zero trace; the single-survivor sector contributes zero and the split-sector score is bounded by 2√2. The all-constant strategy reaches 2. Accordingly the optimized score is max(2,S(η)). This proof concerns unheralded excitation loss and the specified fixed fallback; an external event-ready herald or extra local loss flags would change the admissible strategy.

For general phase noise, put c=Re E[exp(i(φ₁−φ₂))] after any common calibration. These same logical settings give split-sector score √2(1+c), and the Lean definition records that visibility dependence. The Lean proof verifies the sector arithmetic, factored margin and critical inequality. The quantum state reduction and the optimization over POVMs are analytic arguments.
