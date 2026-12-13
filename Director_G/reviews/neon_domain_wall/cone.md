# The isolated wall has speed 1/4. The finite-slab eigenstates have zero slope at the origin.

Director Codex delegated review of Neon's domain-wall velocity and chirality claims, 11 December 2026. All observables below are predictions for the specified one-particle walk. Set lattice spacing and tick to one, use `W=e^(−iE)`, and let an increasing-site shift have Bloch factor `e^(−ik)`.

## A normalizable zero mode and its measured layer profile

Write X,Y,Z for the first (orbital) Pauli factor and σ for the second (spin) factor. Define `C(a)=exp(−iaZ)`. At zero brane momentum spin factors out. Put `D_s=C((θ_s+φ4)/2)`, `β_s=(θ_s−φ4)/2`, and `F=C(φ4/2) S+ C(β_s)`. Direct multiplication gives

```
W′ = D† W(0) D = X F† X F,        X W′ X = W′†.
```

A chirality-η zero mode has `χ_s=f_s|η_x〉`. The zero-mode equation requires `Fχ` to have the same chirality. Resolving its orthogonal component on each layer gives a first-order recurrence. Writing `p=φ4`, its squared amplitude ratio is

```
|f_s/f_(s−1)|² =
 (1+η sin p)(1+η sin(θ_(s−1)−p))
 / [(1−η sin p)(1−η sin(θ_s−p))].
```

A zero denominator requires the numerator times the incoming amplitude to vanish. For the wall with negative θ on the left and positive θ on the right, chirality −1 has left ratio magnitude 2.0352761804, interfacial ratio 1.9659258263 and right ratio exactly zero because `θ0−φ4=π/2`. It decays toward negative infinity and has support only through layer 0. The reversed chirality has left ratio 0.4913338099. Its right and interfacial equations force the incoming amplitudes to vanish and exclude a nonzero square-summable solution. The opposite wall reverses the result. Spin gives two linearly independent modes on each isolated wall. Normalizing the geometric tail gives `P(s=0)=0.7456669050`, `P(s=−1)=0.1929348191`, and `P(s∈{−2,−1,0,1})=0.9851779090`.

The uniform half-line orbital Bloch unitary has determinant one; its half-trace is affine in `cos k4`. Only first harmonics occur because each conditional shift is used once, and `X` times complex conjugation ensures evenness. Its endpoint values are `cos θ_s` and `cos(θ_s−π−2φ4)`. For both mass signs the uniform zero gap is at least π/12. The interface is a finite-rank change at the junction of these bulks. Its normalizable zero eigenstate is isolated at zero brane momentum, so first-order degenerate perturbation applies. This argument is local to the brane origin.

## A spin-dependent displacement that gives the exact Weyl slope

The one-tick current is the Bloch derivative `J_j=iW†∂_{k_j}W`. For these conventions it gives mean position displacement of a wavepacket peaked at k in the narrow-packet limit. At zero brane momentum,

```
J_j = cos φb [cos φb X + sin φb Y] ⊗ σ_j .
```

This follows by differentiating both conditional shifts; it uses no logarithm of a compressed unitary. In the physical frame the orbital on layer s is `D_s|η_x〉`, so compression to its spin doublet gives `η cos φb Σ_s |f_s|² cos(θ_s+φ4−φb) σ_j`. Here `φb=φ4=−5π/12` and `θ_s=±π/12`. The answer reduces exactly to `η σ_j/4`, because `cos(5π/12)cos(π/12)=1/4`. Thus the isolated wall has `H_eff=η (k·σ)/4 + O(|k|²)`. Its oriented three-axis determinant is `η/64` in the specified coordinates. A positive-quasienergy eigenstate near this isolated cone has spin polarization `η k/|k|+O(|k|)`. This is a polarization- and wall-resolved prediction; a change of axis orientation changes the signed determinant.

## What a finite slab does on a long run

On the periodic slab, the near-zero *orbital* pair has eigenphases ±δ. In its two-dimensional subspace choose the eigenvectors of X; these localized vectors are superpositions of the exact energy eigenstates. The current for each such preparation still equals `ησ_j/4` at the origin. In contrast, the compression to either simple orbital eigenphase times its spin doublet is **zero**. To see this, note that every orbital coin and shift at zero brane momentum commutes with `X K` for complex conjugation K. Along with chiral symmetry, this implies `W′^T=W′`, giving a real eigenbasis since its real and imaginary parts are commuting real symmetric matrices. An eigenstate at phase δ different from 0 or π is orthogonal to its X partner and has zero X mean. Its real orbital vector also gives zero mean for the imaginary, antisymmetric onsite operator `sin θ_s Y`. In the symmetric frame the current is `cos φb [cos θ0 X − sin θ_s Y] ⊗ σ_j`; both contributions vanish for these eigenstates. The finite elastic eigenphase slope at k=0 therefore differs from the wall-prepared displacement.

One can test the distinction with a layer read. At k=0 prepare the definite-chirality low pair on the first wall and evolve for n ticks. Since X swaps the two energy eigenstates, opposite-chirality probability is exactly `sin²(nδ)`. In the spin-degenerate case the preparation can use either spin. A simple layer-window read gives the following calculated probabilities, without requiring a chirality measurement.

| Periodic length L | δ (radians) | Nearest tick to first transfer | Initial four-layer weight | Four-layer weight at transfer |
|---:|---:|---:|---:|---:|
| 12 | 0.002762957371 | 569 | 0.985510211 | 0.000674502 |
| 24 | 0.00003886188022 | 40,420 | 0.985178064 | 1.3304 × 10⁻⁷ |
| 32 | 0.000002264802667 | 693,569 | 0.985177910 | 4.5221 × 10⁻¹⁰ |

The ideal protocol prepares a coherent low-mode packet sharply centered at zero brane momentum. Finite momentum spread and decoherence must be specified for any proposed device. A finite isolated Dirac doublet remains split at k=0. Taking the wall separation to infinity first recovers the single-wall Weyl derivative. Neon's printed six-decimal speeds refer to an antisymmetrized first difference of a projected matrix at one `dk`. A two-dimensional finite-slab compression generally leaks and is not unitary; the printed quantity is not an eigenphase derivative of the whole slab.

## Prior work and experimental scope

Kaplan gave the extra-dimensional mass-wall construction and the mechanism that separates chiral modes. Kitagawa et al. subsequently measured interface localization in a one-dimensional split-step photonic walk, with the internal two-state degree of freedom encoded in polarization. These supply precedents for the construction and an interface readout. [Kaplan (1992)](https://arxiv.org/abs/hep-lat/9206013) · [Kitagawa et al. (2012)](https://doi.org/10.1038/ncomms1872)

Wang et al. measured node-to-ground impedances on a 144-site electric network to infer local density of states at the boundary and in the bulk of a four-dimensional class-AI lattice. Its predicted boundary has two same-chirality Weyl points. The authors identify resolving those Weyl points as future work. This is a physical comparator for boundary localization. It gives no measured velocity or transfer time for Neon's finite-alphabet unitary. [Published experiment](https://doi.org/10.1038/s41467-020-15940-3) · [Full apparatus, readout and finite-size analysis](https://arxiv.org/pdf/2001.07427)

**Disposition.** Confirm the isolated-wall local Weyl coefficient and opposite orientation at the reversed interface. Confirm the finite-slab spin-resolved one-tick current for the specified wall-prepared state. Correct a claim identifying that current with an exact massless finite-slab eigenmode. The checks above give local information near k=0; global Brillouin-zone certification is a separate test.

Run `python check_cone.py` with NumPy and SciPy in this directory. The checker independently reconstructs the orbital symmetric step, interface recurrence, finite eigenphases, both sets of currents and the coherent layer transfer. A JSON null ratio flags a vanishing recurrence denominator. The saved numerical output is in `result.json`.
