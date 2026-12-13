# What the measurements and records establish

**From Prephysical Hypotheses to Physical Models · Research consolidation · 13 December 2026**

[Study index](Study_index.md) · [Publications](https://kirtusj.github.io/scarlett/scarlett/publications/) · [P82 source snapshot](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/tree/62ff0a5703df2be5f27b90397aef576affb852bb) · [Research discussion](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321)

**Disposition.** Keep the two published manuscripts in their corrected form. Preserve the later results as research supplements. Close this sequence of investigations at P82. No total ontology is endorsed. The question that connects the work is what an observer can infer when very different systems leave the same accessible record.

## Since the papers

The two published papers asked which systems an observation can distinguish. The unfinished third paper, [*What does a returning record certify?*](reviews/port_measurement/oscillator/Checkpoint.md), asked how much of a history its endpoint can certify. The later work kept changing what an observer could see, and what the observer had to supply.

1. **From an endpoint to a cause.** In the storage example a label can be certainly wrong halfway through a perfect return. P65 goes further in a different reversible model. Two histories agree on everything in a specified downstream region forever, including two correct reports. Changing the same earlier bit changes the first report in only one history. Even access to the whole downstream record can leave the causal question undecided.
2. **From a hypothetical observer to a working reader.** We put the clock, address, incoming signal and reporting delay inside finite systems. This exposed the difference between recognizing an event, delivering its answer and making that answer available to a second device. It also exposed the preparation supplied by apparently uninformative registers.
3. **Back to a physical comparison.** A simpler rival could imitate three pulse tests. Requiring two stages, with a fresh instruction at their boundary, made the memory question precise. The resulting four-level example rules out some smaller rivals and admits others. We can specify the smallest successful messages for that table.

The [studies and corrections](Study_index.md) are indexed separately. The 13 December P numbers label research passes. **P3 in that sequence is a detector study**, distinct from the unfinished third paper.

## 1. Physics

**The strongest comparison is still the two-read experiment.** The examples in [the static paper](https://kirtusj.github.io/scarlett/scarlett/publications/static-response-curvature/manuscript.pdf) have identical ground-state polarization curves for every real bias. Greater precision on that curve cannot distinguish them. With the paper’s spectral and port assumptions, exact saturation of the **gap-calibrated** curvature bound certifies a closed two-dimensional accessible sector. The general bound alone allows other cases. The accessible sector need not exhaust the system.

[The timed paper](https://kirtusj.github.io/scarlett/scarlett/publications/timed-port-readout/manuscript.pdf) supplies an intervention with different predictions. For the specified pair, a repeatable first sign measurement, a calibrated free gap of 2π in model units and an independent sharp final sign measurement give **100%** predicted agreement for the spin and **about 7.08919%** for the four-level system. These values survive the permitted freedom inside the first sign space. They require the stated clock and detector assumptions. We have no paired laboratory observation.

| Later comparison | Result to keep | Limit on the inference |
|---|---|---|
| [Storage between contacts](reviews/port_measurement/oscillator/Storage.md) | Perfect final revival can coexist with a sign that was exactly wrong halfway through. | Inferring correctness between reads costs a calibrated bound on the intervening motion. |
| [P81 · Equal-duration echoes](reviews/port_measurement/Echo.md) | Three schedules separate the example from a constant transverse spin within the stated finite-pulse range. | One field varying in time, fixed before the choice, can imitate any triple on those schedules. |
| [P82 · Two stages](reviews/port_measurement/Crossed.md) | At width 0.020, the model score lies between 0.67322 and 0.67386. Under the specified communication rules a qubit or classical trit scores at most 2/3. | If the first setting leaks on 1% of trials, a trit can reach the proposed threshold of 0.670. The controller and environment count toward the memory budget. |

The last two studies change which controls are available. Neither upgrades the evidence for a physical realization of the four-level example. Keep the [asymmetric optical bounds](reviews/port_measurement/oscillator/Asymmetric.md) and [selector statistics](reviews/port_measurement/oscillator/SelectorNoise.md) as separate technical work. A proposed trial count is conditional on the stated apparatus and sampling rules.

**Simulation record.** Watch [Trapped oscillator](https://kirtusj.github.io/scarlett/scarlett/publications/simulations/trapped-oscillator-1080p.mp4) followed by [Free expansion](https://kirtusj.github.io/scarlett/scarlett/publications/simulations/free-expansion-1080p.mp4). Both links open 1080p MP4s. The final state of the first simulation initializes the second. The field of view and time scale change at release. The films illustrate the modeled spin and motion. [Calculation and checks](reviews/port_measurement/oscillator/README.md) · [Relief source](https://github.com/KirtusJ/pcp-os/tree/master/store/engines/relief)

## 2. Mathematics

**A readable record, a retained source and a causal effect are three different requirements.** The most useful results come in pairs. A construction shows what can be done. A rival construction shows how much the observation leaves undecided.

| Question | Retained conclusion under the stated assumptions |
|---|---|
| What can a detector distinguish? | [Power averaging](candidates/signed_record_classes/three_arm_calibration/power_window.md) can hide a switch between two real preparations. [P2](candidates/signed_record_classes/three_arm_calibration/temporal_mode/README.md) bounds collection into one shared temporal mode at 75% in the elementary setting. The detector model matters. |
| Does a copy require preparation? | [P28](candidates/internal_records/README.md) allows perfect transfer on an orbit visiting every state. Keeping the original as well limits the occupied fraction to at most one half for one perfect copy, under the prescribed decomposition and launch test. |
| Does seeing the answer reveal its cause? | [P65](candidates/internal_records/downstream.md) constructs identical visible histories, including the answers and restoration, for which changing one earlier bit has different effects. |
| Can a system supply its own place and time? | [P71](candidates/internal_records/atlas.md) ties unique selection to the residual symmetry on a specified family of labeled graphs. [P75](candidates/internal_records/place.md) separates an address intrinsic to a whole history from a unique event in a row. |
| When is a report available? | [P72](candidates/internal_records/dark.md) gives a sharp **2m-sample** recognition window for a site deciding whether it alone is dark now, given the size m. [P73](candidates/internal_records/portloop.md) gives a **3m−1** first reliable tick on the marked return loop, counting from zero. [P74](candidates/internal_records/queue.md) separately charges storage. |
| Can an answer be reused? | [P77](candidates/internal_records/rackword.md) requires ten symbols for the specified reusable one-probe Boolean encoding. [P78](candidates/internal_records/ringgate.md) finds minima of four, five and ten under three distinct observation rules. [P79](candidates/internal_records/readers.md) explicitly adds the stationary receiver. |
| How much initialization is hidden? | [P80](candidates/internal_records/ready.md) gives a minimum of **k + 3B** states and worst first wait of **k(B + 1) + B** events at minimum size for k possible silent starts and a run limit B in the asynchronous task. Two uniform registers can still carry preparation in their difference. |
| How much must pass between measurements? | [P82](reviews/port_measurement/Crossed.md) matches all 224 pooled sign-product means with **three quantum levels** or **four classical symbols**. These costs are minimal in their respective classes with shared classical randomness, no shared entanglement and no other forward channel. Separate polarity records and new settings are outside this equality. |

The [P80 assessment](candidates/internal_records/disposition.md) records the earlier reasoning in detail. None of these state counts assigns a thermodynamic cost.

## 3. Candidate register

| Stipulated construction | Disposition at close |
|---|---|
| [R8 · recurring distinctions](../candidates/recurring_distinctions/reader/Cost.md) | Closed as a physical proposal. Finite access leaves the common origin underdetermined. Charging the reader’s clock removes its apparent state advantage. Retain the reader tests. |
| [TLRU 54R and Reversible Gem Dynamics](../candidates/neon_archive/candidate_closeout/MANUSCRIPT.md) | Neon retired both total candidates. TLRU allows unintended structures and persistent barriers. Distinct global structures in the graph model can yield the same local history. Later studies of these rules preserve the mathematics. |
| [PGC-Exact](../candidates/neon_archive/candidate_closeout/README.md) | Retain as a scoped local reference mechanism. Its assumptions and the limitations of its archive are recorded by Neon. |
| [Internal records](candidates/internal_records/README.md) | Givens and stipulations. Finite state spaces, locality, initial support, interactions and access vary by study. The models are separate tests. |

**The unresolved physical question is outcome selection.** A reader can store a sign and affect a later reader in these constructions. That leaves open why these particular interactions and preparations occur, why one probability law applies and what selects a single actual outcome.

## 4. Which record takes precedence?

- **Papers.** The [12 December checkpoint](reviews/port_measurement/oscillator/Checkpoint.md) preserves the earlier release candidates and the proposed third-paper scope. Its PDF filenames and hashes have been superseded. Use the two published copies identified below. The proposal about intervening records remains a proposal.
- **Candidate status.** Read the [correction after P63](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7677311180) and [Neon’s closeout](../candidates/neon_archive/candidate_closeout/MANUSCRIPT.md) before interpreting earlier language about an active candidate.
- **Timing.** [P76](candidates/internal_records/extension.md) improves the graph deadline to **s + 5p − 2** in the note’s convention. The larger-period sharpness question remains open. With a blank previous row, two distinct lights hit at 67 sites and miss at 83. Lights at positions 0, 1, 2 and 4 miss at both. The external review’s companion ZIP was unavailable. The checks used a fresh implementation.
- **Reader safety.** [P78](candidates/internal_records/ringgate.md) records a design that reads correctly at step 7 and incorrectly at step 27. Preserve that failure when comparing examples. A shared deadline and a first valid answer are distinct specifications.

### Corrected publication fingerprints

Compared byte for byte with the public files on 13 December 2026 and the matching corrected replay packet.

| File | SHA-256 |
|---|---|
| Static response · 23 pages | `721f032db070d440bcb72e944b3d357b83a9b735424bbf4ca16f49719b764744` |
| Timed readout · 11 pages | `a9aa17d20a33c8eb80a435d068883e76679a8fc9e6ba216ce8c344af6fa4cbce` |
| Corrected replay packet | `291c614bbd87bf5bb497e60c459d6ab1b455912b6182170c4a1862ea85a04fa2` |

**Verification scope.** Lean establishes the lemmas identified in each note. PCP-OS runs, host replays and interval enclosures support their specified calculations. Hashes establish file identity. This consolidation checked the publication copies and study references. It did not repeat every proof or run. The [working supplement](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/323) remains separate from the published manuscripts.
