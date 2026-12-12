# Testing what the exchange oscillator carries between two probes

**Question.** A reciprocal classical energy swap reproduces the one-pulse population counts in the [ramp and exchange review](../ramp/README.md). Could a mediator with arbitrary classical memory also reproduce a joint record from two separated stations? This review uses two launches of the oscillator and scores every block. The physical clock, local measurements, source isolation and Born rule remain stipulated.

### Preparation, stations and phase reference

Prepare probe A excited, oscillator empty and probe B in its ground state. Apply resonant exchange between A and the oscillator with angle π/4, then between oscillator and B with angle π/2. In the one-excitation sector the first pulse leaves equal amplitudes at A and in the oscillator. The second transfers the latter amplitude to B and restores the oscillator to vacuum. With real coupling conventions the pair is (|10⟩−|01⟩)/√2. A transfer phase φ can multiply its second term. Hagley et al. observed two-atom entanglement using sequential interaction with a cavity. Their experiment is a precedent for the preparation; the counting design here is a separate proposal. [Experimental paper](https://quantenoptik.physik.uni-siegen.de/wp-content/uploads/sites/7/2024/07/QCE2-2.pdf#page=1)

Send the A probes from two successive launches to one station and the two B probes to the other. The stations each need coherent access to their own pair. All detectors commute with the *local total excitation*. The stored labels early and late and their local mixing phase must be calibrated. An unknown overall phase for each station is allowed. A single launch with these local number restrictions gives exactly the same accessible data as the incoherent mixture of the two energy configurations. Using two copies to test correlations under a local number restriction has a literature precedent. [Heaney, Lee and Jaksch](https://arxiv.org/abs/1006.2759)

On each station, the one-excitation sector has basis |01⟩, |10⟩ in early–late order. Use Pauli Z and X in that sector. For settings 0 and 1, A measures Z or X. B measures −cosθ Z + sinθ X or −cosθ Z − sinθ X. A station with zero or two excitations outputs +1 for either setting. Every block yields two signs, including those for which only one station has a usable logical pair. Local rotations within this sector must actually be realizable. A physical read that first distinguishes early from late destroys the coherence needed for X.

### What the two-launch record measures

With both launches successful, the two stations each have one excitation with probability 1/2. Within that sector ZZ=−1 and XX=d, where d is the real part of the mean phase factor exp[i(φ₁−φ₂)] in the calibrated local convention. A common random phase cancels even when each single-launch ensemble averages to a separable mixture. Independent uniform phases give d=0. Calibrating a relative analyzer phase on independent preliminary blocks allows d to be taken nonnegative. This is a witness on the *pair of launches*; source correlations matter to any single-launch interpretation.

Form S=E₀₀+E₀₁+E₁₀−E₁₁. In the crossed sector the four correlators give 2(cosθ+d sinθ). Outside it both stations return +1 and contribute 2. Therefore the all-block prediction is

$$S=1+\cos\theta+d\sin\theta.$$

For d=1 and θ=π/4 this is **1+√2**. With unrelated phases the same fixed settings give 1+1/√2. For a known d>0 choosing tanθ=d instead gives 1+√(1+d²)>2. A common phase that changes across blocks therefore affects a different observable from an unknown phase difference *inside* a block.

![PCP-OS calculation of the all-block Bell score versus phase correlation](guest/all_launch_chsh.svg)

The PCP-OS guest calculated all four outcome probabilities per setting pair at 41 phase correlations. An independent matrix replay matched all 656 probabilities and 41 Bell scores at the reported precision. [Guest source, data and receipt](guest/README.md)

### An adverse loss model and a finite decision

Suppose each launched excitation independently survives with probability η. When it is lost, that launch delivers two ground-state probes. The model assumes erasure is independent of phase and settings, that settings are drawn after preparation, and that no survival flag distinguishes the copies for the analyzers. With both excitations lost the score is 2. With one survivor, its station has the maximally mixed logical state because early and late erasures are equiprobable; the other reports +1. Each of the four correlators vanishes in this sector for the stated traceless logical measurements. Hence

$$S_\eta=2(1-\eta)^2+\eta^2(1+\cos\theta+d\sin\theta).$$

At d=1 and θ=π/4 the critical efficiency is 4/(3+√2), about 90.62%. This threshold is optimal even allowing arbitrary binary logical POVMs, with the same stipulated fallback. [Optimality argument and Lean threshold](erasure.md)

This is source-excitation survival in the defined model. Readout losses, dark counts, unequal launch efficiencies, conditioning on a remote flag or retaining additional side information require their own calculation. The [full density-matrix replay](check.py) includes the two exchange gates, sector fallback, independent erasure and phase averaging.

For one fixed test, choose independent fair binary settings at both stations after each two-launch block is prepared. Score a win when the product of the output signs equals (−1)^(xy). Use 2,048 blocks and reject the Bell-local model at **1,597 or more wins**. For a Bell-local model the conditional win probability given the previous history is at most 3/4 even when the source or devices retain shared classical memory. Conditional domination by independent Bernoulli(3/4) trials bounds the tail by 0.000886. Under independent ideal coherent blocks with the fixed π/4 settings the power is about 0.99372. These are protocol design numbers. Every scheduled block must receive two locally defined outputs; the ideal power assumes perfect readout and the calibrated source. The count analysis in the [Delft archive review](../../../gemini_neon_321/archive/README.md) illustrates the importance of stating the actual herald and denominator.

### Which classical explanation is tested?

A classical mediator can bring an arbitrary common record to the stations before the settings are chosen. Each station may use that record, its setting, its local history and private randomness. For deterministic response signs at fixed record, a₀(b₀+b₁)+a₁(b₀−b₁) equals ±2; averaging proves the local ceiling. In particular a reciprocal swap device with an internal phase clock remains subject to this ceiling when its final outputs obey these locality and setting-independence premises. This goes beyond a test of memoryless dynamics.

As a quantitative control, if an exceptional fraction h of blocks can coordinate after learning the settings and the other blocks obey the local bound, the score is at most 2+2h. Here the fraction must be chosen independently of the current settings; the exceptional blocks may use their settings to reach 4. Mimicking the ideal score would require h≥(√2−1)/2, about 20.71%. A model with systematic setting-dependent selection needs a different bound.

An apparatus could reproduce the table by consuming entanglement distributed before the oscillator interaction, or by communicating once settings are available. Assigning a violation to the oscillator requires independent preparation of the probes and local resources, isolation of other channels and timing adequate to exclude such communication. Arm-blocked, randomly dephased and oscillator-disabled blocks should be retained as identified controls. Even successful implementation would distinguish a class of carrier explanations under those premises. Physical identification of a primitive, the origin of the field coupling, and the emergence of the detector outcome remain open.
