# Stepped Line · one walk, two predictions for position

**Kirtus Justus**, research program *From Prephysical Hypotheses to Physical Models*. Simulation development and computational checks by OpenAI Codex. Claude contributed the candidate specification and the linear-gain reference analyses. This is the working simulation for the program’s temporary flagship candidate ZG1. Physical selection of the probability rule, empirical correspondence and emergence of mechanics remain open. [Joint specification](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/293#issuecomment-7427562923) · [Simulation contract fixed before the runs](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/293#issuecomment-7427594095)

**First distinguishing record.** Start at site 0 on the right-moving input rail. With a linear phase slope π/4 per site, the two rules give exactly the same position law at ticks 0 through 3. At tick 4, site −2 has probability 6/16 under square and 4/16 under count. The total variation distance over all sites is exactly **1/8**. In the second preparation, a narrow band packet in a curved gain, count and square increasingly separate at the same scaled lapse. The square packet follows the prescribed ray on the four resolutions tested.

![Three panels showing exact count versus square distance by tick, the two full position predictions at the finest scale, and RMS displacement from the ray](results/stepped_line.png)

### Experiment

One tick applies a site phase, the real balanced Hadamard coin, and a shift of the first rail to the right and the second to the left. The quantum rule coherently sums signed amplitudes before squaring and sums the two output rail probabilities. The counting rule adds the nonnegative weights of exclusive paths, assigning equal weights to the outgoing rails. Both start with the same position and rail populations. Neither rule loses or postselects terminal outcomes. The primary distance is half the sum of absolute site-probability differences.

The localized linear-gain run enumerates exact amplitudes as integer polynomials in ζ₈ with common factor 2^(−t/2). Site probabilities have the form (a+b√2)/2ᵗ. The sign of each difference is determined by integer comparisons before summing total variation. A separate floating complex propagation matches the 33 full laws through tick 32 to a maximum TV discrepancy of 2.1×10⁻¹⁵. [Exact field solver](exact_field.py)

For the curved-gain run let q=εx, t=1/ε ticks and V(q)=q+(1−cos q)/4. Apply exp(−iV(q)) per tick. Prepare a Gaussian exp(−εx²/2+0.3ix) on the first rail, apply the positive-band projector of the free walk, normalize, truncate beyond ⌈14/√ε⌉ sites and renormalize. This assumes a source capable of preparing the coherent projected packet. From q₀=0, k₀=0.3, update k by −εV′(q), then q by ε cos(k)/√(1+cos²(k)). Both models are compared with this same predetermined ray. [Packet and readout](packet.py)

| Ticks | ε | Full position TV | RMS from ray, square | RMS from ray, count | Final population outside positive band |
|---:|---:|---:|---:|---:|---:|
| 16 | 1/16 | 0.839344 | 0.179003 | 0.750320 | 5.51×10⁻⁴ |
| 32 | 1/32 | 0.954719 | 0.124745 | 0.714783 | 1.35×10⁻⁴ |
| 64 | 1/64 | 0.995535 | 0.087590 | 0.696469 | 3.32×10⁻⁵ |
| 128 | 1/128 | 0.999944 | 0.061723 | 0.687161 | 8.26×10⁻⁶ |

### How much of the effect comes from curvature?

The two rules also disagree for a linear gain. To isolate the smaller curvature effect, remove the cosine term while keeping the packet, units and tick count fixed. At 128 ticks the square-rule mean shifts by −0.005812 when curvature is restored. The ray predicts −0.005796. The full square distributions for curved and linear gain differ by TV 0.038156. The RMS width about the curved ray is 0.061723, much larger than the curvature-induced mean shift. The mean contrast would therefore require repeated calibrated launches to resolve experimentally. The four-resolution trend gives numerical evidence over the specified horizon. No general varying-force theorem or physical data comparison is claimed.

### Controls and limitations

A challenge replaced the curved setting by zero curvature. The original norm, propagator-agreement and count–square checks all passed. That mutation still produced count–square TV 0.999944 at the finest scale, while the curved-versus-linear square contrast vanished. The replay now checks the declared gain settings and rejects numerically identical curvature controls. This regression check was added after the original run.

- The exact localized run and the band-packet run use distinct prespecified preparations. Their distances answer separate questions about the same update and readout.
- On the truncated packet the light cone fits strictly inside the numerical box. Doubling that box and replacing the coordinate shift by Fourier multiplication changed either complete law by less than 1.1×10⁻¹⁴ in TV. Norm drift stayed below 2.3×10⁻¹⁴.
- Two finite cyclic phase resolutions were checked at each packet scale, M=64t and 64t². Rounding the site gain to its nearest phase changes a single step by at most π/M in operator norm and the final position law by at most min(1,tπ/M) in TV. At 128 ticks, M=1,048,576 changed the square law by 0.00000309. These are changing-order carriers across resolutions. A single microscopic phase order has not been justified.
- The linear-gain calibration evaluates even-period and odd-double-period revival norms for ten periods and the localized-source RMS ballistic speed for five odd periods. Worst relative error for the revival norms was below 8×10⁻¹¹. Worst absolute squared-speed error was below 6×10⁻¹⁷. The independently differentiated two-band propagator also satisfied the sampled linear-ray remainder bound. Its derivative-supremum inputs come from the reference’s padded numerical mesh; this check does not certify continuum suprema. [Calibration code](calibrations.py) · [Corrected linear-gain analysis](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/tree/0c873bcb34be29202a2eb9267f102091a7619b53/Director_Z/findings/Z5-07_ray_bound_linear_gain) · [Cedzich et al.](https://arxiv.org/abs/1302.2081)
- The walk, gain, rail amplitudes, band preparation, geometry, clock and detector are stipulated. The laboratory correspondence concerns the linear-gain operator and uses an existing quantum system. No measured counts enter this simulation. Count remains a consistent rival pending physical calibration and discriminating data. [Laboratory correspondence](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/tree/0c873bcb34be29202a2eb9267f102091a7619b53/Director_Z/findings/Z5-08_electric_walk_correspondence) · [Genske et al.](https://doi.org/10.1103/PhysRevLett.110.190601)

### Replay and challenge

Run from this directory with Python, NumPy and Matplotlib. The recorded run used Python 3.14.7, NumPy 2.5.5 and Matplotlib 3.11.2.

```sh
python flagship.py --output replay
```

The command writes a figure and a JSON record containing the exact site tables, all packet and calibration rows, tolerances and phase-resolution controls. Compare the integer fields exactly and floating outputs to their stated tolerances across platforms. A mismatch in the exact witness, an independently reproduced violation of the calibration bounds, or a resolved discrepancy from the ray after the numerical controls merits review. Every conclusion here is scoped to its preparation and observable. [Complete reference results](results/result.json)

### Finite register and record retention

The register extension uses the same position, rail, phase and step as the ideal film. With a clean record bit, a controlled flip writes whether the walker occupies the origin. With both bits initially clean, copying the record bit into the apparatus memory yields two agreeing copies. This use of the memory requires a free bit. The memory-counterexample control uses it instead to store the rail. [Executable register checks](register_walk.py)

The localized launch at field π/4 gives an exact test of what this encoding preserves. In this control the origin is tagged at tick four. All desired undo operations occur immediately at that tick, before four more walker steps. The terminal position is read at tick eight. At tick four the two agreeing copies have sector weights 6/16 for yes and 10/16 for no. The weights in the table use the stipulated square rule.

| Tick-four intervention | Tick-eight origin probability |
|---|---:|
| Walk with no tag | 226/256 |
| Retain the tag in either bit, or retain both copies | 118/256 |
| Reverse all copying operations, in reverse order | 226/256 |

Leaving even one copy distinguishes the tick-four alternatives and changes their later interference. Reversing every copy restores the entire tick-eight position distribution. The historical film shows the uninterrupted walk. The control establishes reversible encoding and conditional loss of interference in this finite model. An irreversible macroscopic record, one observed outcome, the square rule itself and laboratory calibration remain open. Run `python register_walk.py` from this directory to check the complete laws, idle regression and two-tick memory controls.

### How much classical information can the two-bit register retain?

Take the film’s pure localized launch, both bits clean, and a closed sequence of unitary walker–register operations. Compare the reduced walker density operator with the one obtained by recording **both site and rail after every tick** and discarding each outcome. This comparison is stronger than the single binary origin read tested above. It asks for agreement under every terminal walker measurement. The terminal position histogram alone cannot decide it.

After any joint unitary word, the walker has reduced rank at most four: writing the joint vector in the four register basis states expresses the reduction as a sum of four rank-one operators. For the fully recorded balanced walk at tick t ≥ 1, the eigenvalues are C(t−1, k)/2ᵗ, twice for each k from 0 through t−1. Indeed, fix the last step and the number of right moves among the preceding t−1 steps. These two labels fix the end vertex, and every history has weight 1/2ᵗ. The fully recorded walker consequently has rank 2t.

Let the ordered target eigenvalues be p₁ ≥ p₂ ≥ ⋯. Its trace distance from every walker state obtainable with the clean four-dimensional register is at least 1 − (p₁ + p₂ + p₃ + p₄), with missing eigenvalues counted as zero. To see this, measure the support projector of the proposed walker state. That state assigns it probability one; the target assigns it at most the sum of its four largest eigenvalues. The bound is sharp among unrestricted rank-four density operators, by retaining and renormalizing the four largest target populations. Whether the prescribed gate set prepares that optimizer is a separate question.

| Ticks | Rank after complete vertex recording | Minimum trace distance over all states of rank at most four |
|---:|---:|---:|
| 2 | 4 | 0 |
| 3 | 6 | 1/4 |
| 4 | 8 | 1/4 |
| 8 | 16 | 29/64 |
| 16 | 32 | 9949/16384 |

For a fixed register this distance tends to one, because the largest binomial population tends to zero. In particular, the two bits cannot act as a complete dephasing environment for this launch from tick three onward. They can still encode the one origin predicate faithfully. Even a pure superposition can have the same site histogram as a classical mixture, so the rank bound alone gives no positive lower bound for a position-only experiment. The classical target assumes an external complete record at every tick; it supplies a comparison and leaves the origin of such recording open. The [exact check](readout_audit/record_capacity.py) reconstructs the vertex counts and compares all position totals with the archived count law through tick 32.

### Fresh and reused rail bits on the filmed launch

The ZG4 pinned check uses the same launch, field, balanced coin and shift as the film. Both prescribed words use the terminal square rule. After each of the first seven ticks, the first word writes the outgoing rail into a fresh zero bit. At tick eight the seven bits and the terminal rail distinguish all 256 direction histories, each with weight 1/256. In the second word a single bit is toggled on each left step, including the last. From the origin its final value is the parity of the number of left steps, (t−x)/2 mod 2. Histories that end at the same site therefore retain their interference in that word. [Pinned Y4 and Y5](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/570f0f2c/Director_Z/candidate/ZG4_Recorded_Line/FORM.md)

| Terminal event | Fresh rail bits | One reused rail bit |
|---|---:|---:|
| Tick 4, site −2 | 4/16 | 6/16 |
| Tick 8, origin | 70/256 | 226/256 |

The [replay](register_walk.py) gates the existing exact kernel and checks every site at each stopping time: fresh bits through tick 8, and the joint site/parity law for the reused bit through tick 32. The cutoff at eight bounds the size of this fresh-bit computation. This result explains how the count distribution arises **conditional on** the stipulated gates, clean bits, specific launch and terminal square rule. It does not derive that rule or classical mechanics. For general initial rail coherence the pinned Y4 statement includes a correction term.

The [Lean proof of the reused-bit invariant](readout_audit/ReusedRailRecord.lean) covers arbitrary tick count and integer starting site. It checks that filtering histories in a fixed endpoint bucket by the reused bit either preserves the entire bucket or gives the empty list. Summing the two sector weights therefore preserves any endpoint weight functional with zero empty weight, including the stipulated squared amplitude sum. The path count and phase arithmetic at the two film holds were also checked numerically above. A two-origin control shows why the common starting site matters: paths from 0 and 2 can end at the same site and rail with opposite tags. To replay with Lean 4.19.0, run `lean readout_audit/ReusedRailRecord.lean`. The result concerns the history representation; a machine-checked equivalence with the Python propagation kernel and a derivation of the square rule remain open.
