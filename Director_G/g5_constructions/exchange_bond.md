# A two-particle coincidence test from one sharp sheet source

One-particle hopping leaves the exchange sign and the law for composing two carriers undetermined. A two-address extension of the [signed matching graph](gain_matching.md) gives three different coincidence records with identical one-body gates. A single herald bit suffices for an exact balanced-splitter test at sheet order eight. Both herald outcomes have predictions per original launch.

## Composition and source

Give the pair two binary addresses and **one** cyclic sheet of size eight. Each address in succession undergoes the signed matching H diag(I,T⁻¹) H using that sheet; the two operations constitute one pulse. On Fourier index m the shift T contributes a phase exp(iπm/4). Hence each pulse acts as Uₘ ⊗ Uₘ, with Uₘ having eigenvalues 1 and exp(−iπm/4) on its symmetric and difference bond modes. This follows by adding the two paths' sheet displacements. The operations commute on the full sheet and their product commutes with address exchange. Choosing a common sheet and allowing both addresses to occupy a port are composition premises. The [binary exclusion model](../Occupation_contact_from_composition.md) removes the double cells by construction.

Prepare address 01. A Hadamard on its first bit and a flip of the second bit controlled by the first give (01 + 10)/√2; a relative sign gives the antisymmetric control. An unobserved orthogonal order marker gives the ordered mixture. Read the Hamming weight of the two addresses with a pointer capable of resolving both occupants. Squared signed path norms and these source and pointer couplings are stipulated. The two binary addresses are path bookkeeping; physically available exchange preparation and detection require their own identification.

Start the sheet at 0. On an auxiliary bit apply H, a conditional shift T⁴, then H. Reading the bit measures (I ± T⁴)/2. Either outcome occurs with probability 1/2. The minus branch has sheet (|0⟩−|4⟩)/√2 and exactly the four odd Fourier indices. Each index gives a balanced splitter after **two** pulses. All four even indices give deterministic coincidence for an input with one occupant in each port at that time. Four unit translations implement the controlled half-turn. No continuous phase preparation or single-character selection is required. A sheet-blind occupation read sums the sector probabilities by orthogonality.

### What would justify the common sheet?

For two initially separate sheets define an isometry W from one sheet into two by

    W|s⟩ = (1/√8) Σᵣ |r,s−r⟩.

Each local increment acts on this subspace as the same total increment: T₁W = T₂W = WT. Conversely the vectors invariant under T₁T₂⁻¹ have constant amplitudes on each orbit of fixed sum. Each orbit has eight elements, so these eight vectors span the entire invariant subspace. Every local signed matching preserves it. Thus imposing *coherent invariance under moving a unit between the two sheets* yields the common-sheet circuit as an exact quotient, with no assumption of a preferred constituent. This applies to address-controlled increments because address projections commute through W. Preparing W uses a uniform three-bit register r and reversible modular subtraction from s. A finite joint operation at the source suffices for the later separate local increments.

Ignoring the relative sheet at readout is weaker. From two sharp sheets the probability to pass the invariant-sector projector is only 1/8, the squared overlap with W|0⟩. A random unobserved transfer of units leaves that probability 1/8, since each transfer commutes with the projector. In particular, independent phase ignorance cannot justify replacing the full tensor product by the quotient. The choice can be tested by coherently undoing the W preparation and checking the three-bit register for uniform-state acceptance (inverse Walsh and a zero read). The ideal encoded source passes with probability one; the sharp pair with the same total sheet passes with probability 1/8. These statements retain joint-source control as a physical premise.

### What the exchange read can certify about that source

Two independent audits supplied distinct source counterexamples. A uniform mixture of matched Fourier labels |m,m⟩ lies in the invariant subspace with probability one. The apparatus that preserves those labels, including the relative-register check, has the same transcript probabilities as on W|0⟩. Its overlap with W|0⟩ is only 1/8. Conversely the twisted pure state Σᵣ(−1)ʳ|r,−r⟩/√8 lies entirely outside the invariant subspace and passes the total-address-zero check. Its symmetric occupation laws agree at every depth and its even-depth laws agree on every common address input. An odd-depth antisymmetric preparation distinguishes it. Unequal one-body returns can also produce unequal left and right double probabilities for an ordered source. [Matched-label counterexample](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/317#issuecomment-7423692697) · [Unequal-arm correction](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/317#issuecomment-7423709728) · [Twisted source and odd-depth control](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/317#issuecomment-7423750482)

Together the two missing reads have a sharp calibration interpretation. Let P average the eight relative translations and let Q project onto total sheet zero. A relative shift preserves the total, so these projections commute, and PQ=|W0⟩⟨W0| since there is only one uniform vector on that orbit. For a repeatable sheet preparation with acceptance probabilities p and q on randomly allocated test launches, its squared target fidelity is at least max(0,p+q−1). This is the union bound for the joint spectral probabilities. The four joint eigenspaces are nonempty at order eight, so each attainable pair of marginals admits states saturating the bound. A trusted joint read gives the fidelity directly. This certifies the sheet marginal within the supplied representation and trusted test couplings; predicting the ensuing exchange experiment also needs the address preparation and controlled dynamics.

## Occupation law and controls

Let t = cos²(kπm/8) be the one-body return probability after k pulses. Assume two incident bosons with pure internal source labels of squared overlap μ, identical path evolution and a read blind to those labels. Tracing the internal state assigns symmetric and antisymmetric spatial weights (1+μ)/2 and (1−μ)/2. For identical labels the separated amplitude is the sum of direct and exchanged paths; its squared magnitude is (2t−1)². For the antisymmetric state the difference is the determinant, of modulus one. With B the probability of *each* double and C the probability of separation, this gives

    B = (1+μ)t(1−t),    C = 1−2B,    V = C−(2/3)√(B_left B_right).

For an odd-sector share w at k=2, B=(1+μ)w/4 and V=1−2(1+μ)w/3. The negative sign requires strictly (1+μ)w>3/2. Equality produces zero contrast against the bound. Thus a conserved sheet mismatch and a hidden order marker both attenuate the signal. The two-pulse table alone identifies their product (1+μ)w. For example, μ=0, w=1 gives the same full occupancy table as μ=1, w=1/2. A terminal measurement of T⁴ with the same calibrated ancilla coupling measures w separately, since it commutes with every flight operation.

| Symmetric address preparation | Left double | Separated | Right double |
|---|---:|---:|---:|
| Odd herald and output, per original launch | 1/4 | 0 | 1/4 |
| Even herald and output, per original launch | 0 | 1/2 | 0 |
| Herald ignored | 1/4 | 1/2 | 1/4 |

On accepted odd launches the symmetric V is −1/3; on the original-launch denominator its contribution is −1/6. For the delayed, fully marked control the odd-conditional V is +1/3. One pulse on any odd sector gives +1/3 for identical labels. The sign change therefore depends on time, exchange preparation and the sheet record. The [integer-path replay](check_exchange_bond.py) checks the fundamental-character calculation by polynomial reduction and both herald branches by direct sums of real squared paths. It runs with the Python standard library.

## Empirical contact and its scope

Peruzzo and colleagues measured two photons in 21 coupled waveguides, comparing overlapped and delayed inputs. Their unordered coincidence convention includes a factor of one half for double occupation. They report a maximum violation of their Eq. 5 of 76 standard deviations using propagated Poisson counting errors, and no violation for distinguishable inputs. Figure 5 covers adjacent and separated input ports. This is an external observation on a different array. The signed two-port predictions above are prospective; no raw counts from that array have been reanalysed here. [Primary article, Eqs. 4–5 and Fig. 5](https://arxiv.org/pdf/1006.4764) · [Journal record](https://doi.org/10.1126/science.1193515)

For an explicit classical comparator take equal unit input intensities and an independently uniform relative phase φ. Up to a phase offset, output intensities are 1 ± 2√(t(1−t)) cos φ. Use the mean product for the separated cell and half the mean squared intensity for each double. Then V=(2/3)[1−4t(1−t)]≥0, up to common normalization. The phase ensemble matters. At balance, selecting the two constructive phases with equal probability sends all intensity to one port or the other and gives a negative V with classical fields. Prepare-and-delay calibration must constrain that rival. Independent per-photon detection efficiencies multiply all terms of V by the common product of port efficiencies. Pair-dependent losses, backgrounds and herald-dependent sampling instead need measured bounds. Singles alone do not establish these.

P6/P11 retain the common-sheet composition, exchange source, square-law record rule and calibrated two-occupant read as open physical obligations. The experiment can discriminate specified acquisition laws. The observed array statistics do not select a prephysical sheet, a unique exchange ontology, or a gravity model.
