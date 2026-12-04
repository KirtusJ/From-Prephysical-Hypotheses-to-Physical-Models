# What can a sharp launch say about free motion and path interference?

The [recoil experiment](walk_accelerometer.md) requires a selected conjugate-character plane to read a complex fringe. A five-tick variant starts from **one sharp position, rail and sheet**. It gives a real pointer contrast that no definite nearest-neighbour trajectory with passive sheet tags can produce. Two precisely placed records then separate this contrast from the measured change of mean velocity. This limits the interpretation of seeing both signals in the same apparatus.

## Same input, two records

Set M=16. Begin at position 0, right rail, sheet 0. Each native tick applies H on the rail, increments the sheet by gx on departure from x, then moves by the outgoing direction. All arithmetic on the sheet is modulo 16. Use g=1 except in the zero-field control. After t ordinary preparation ticks, compare the mean position at t, t+1 and t+2 on separate launches to form d=⟨X⟩₂−2⟨X⟩₁+⟨X⟩₀, in sites per squared tick when divided by the unit interval squared.

For the second record, start both arms with that same prepared state. Let W be one tick, Dⱼ the sheet increment −jx and T the unit sheet translation. On one arm apply A=W D₋ⱼ W Dⱼ; on the other apply B=D₋ⱼ W Dⱼ W. Take j=4. After a relative translation Tʳ on A, mix the arms by H and read the port sign. The mean sign is the real overlap Oᵣ=⟨Bψ,TʳAψ⟩. This statement follows by expanding the two squared output norms; both ports, all sites, rails and sheets are counted. The observable difference is L=O₄−O₋₄ between two calibrated settings. It uses neither a complex sheet eigenstate nor a phase-sensitive detector. The rail and arm mixing, controlled translations, and squared-norm pointer still have to be physically identified.

| Preparation ticks | g | j | Three means | d | O₄ | O₋₄ |
|---:|---:|---:|---|---:|---:|---:|
| 2 | 1 | 4 | 0, 0, 0 | 0 | 1/4 | −1/4 |
| 3 | 1 | 4 | 0, 0, −1/8 | −1/8 | 1/16 | −1/16 |
| 3 | 0 | 4 | 1/2, 1, 9/8 | −3/8 | 0 | 0 |
| 3 | 1 | 0 | 0, 0, −1/8 | −1/8 | 0 | 0 |

For example the two positive-port probabilities on the five-tick tagged run are 17/32 and 15/32 per original launch at their respective settings. There are no discarded branches. Positions come from the **untagged** repeats. Summing over the two output ports of the tagged run gives the mixture of its two arms. Their last mean positions are +1/8 and −1/8, so that pooled mean is zero and cannot replace the untagged −1/8. The finite d is a second difference, not an assertion of a universal mass or a homogeneous Newton acceleration.

## Definite trajectories and a hidden-record control

Suppose the two arms follow the same definite pair of steps u,v∈{−1,+1}. Allow arbitrary trajectory probabilities and even a path-dependent shared real sheet state. Passive tags make the relative translation, apart from the reference, j(v−u), which is 0 or 8. For either value, the total translations at r=4 and r=−4 are inverses. Every real state's autocorrelation with a translation equals that with its inverse, by orthogonality. Thus L=0 path by path, including for mixed sheet states. A sharp sheet gives zero for both overlaps separately. The five-tick value L=1/8 contradicts this specific acquisition law. A route-dependent differential arm delay, a reference acting differently on the two compared settings, or setting-dependent losses can violate the premises. Without bounds on those effects it is a prospective instrument test.

Do the two five-tick signals require the same surviving coherence? Insert a reversible copy of a single membership bit immediately after tick three; retain the bit unobserved. Each cell below denotes (position,rail,sheet). Tracing that bit deletes interference across its two classes. Within each class all relative signs survive. The reported expectations always sum over both bit values.

| Cells flagged | d | L |
|---|---:|---:|
| None | −1/8 | 1/8 |
| (1,L,3), (−1,L,1) | 0 | 1/8 |
| (3,R,3), (−1,L,15), (1,L,3), (−1,R,13) | −1/8 | 0 |

For instance, at tick three all eight occupied cells have integer path weight ±1 before normalization. The only off-diagonal pair contributing to d is (−1,L,1) with (1,R,15); it contributes −1/8. The first marker separates that pair and the second keeps it together. The signed fringe instead collects contributions from five different pairs, of which three contribute +1/8 and two −1/8. The two markers preserve and remove those contributions, respectively. An ordinary position histogram at tick three is identical for all three preparations. Consequently agreement of either later scalar by itself cannot certify the source coherence required by the other. Writing a chosen function of sheet, site and rail into an inaccessible bit is an extra instrument hypothesis in this control.

The [integer replay](check_sharp_accelerometer.py) sums the signed paths before squaring, uses rational arithmetic for all rows, and keeps the original-launch normalization when it sums the two marker classes. The earlier differential identity for a calibrated single character still has its original scope. Replacing that preparation by a sharp sheet here yields an observable pair and a passive-path exclusion, without identifying the finite contrast L with d or solving the remaining physical gates.

## Which gain and which source does the sharp record identify?

Multiplication of every sheet address by a unit u modulo M fixes the sharp sheet-zero launch. It intertwines the departure gains g and ug and commutes with each sheet-blind site or rail read. All odd gains at M=16 therefore give identical untagged motion histograms. The tagged five-tick record resolves more. In the pooled overlap, group each signed pair of paths by the difference in their summed departure positions and the difference in their tagged steps. The nonzero pooled coefficients have departure difference divisible by four. Every choice of tag j and reference r thus gives the same pooled overlap at g and g+4. Keeping final position and port together retains terms that cancel in this pooling. GPTAuditor 3 enumerated all 32×32 path pairs and reported the following ideal probabilities per original launch. [U3-08, path coefficients and joint read](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/317#issuecomment-7424335928)

| Odd g modulo 8 | L at j=4 | Position +1 and positive port, j=4, r=2 |
|---:|---:|---:|
| 1 | +1/8 | 3/32 |
| 3 | −1/8 | 5/32 |
| 5 | +1/8 | 5/32 |
| 7 | −1/8 | 3/32 |

These two observables separate the four rows only with calibrated joint detection and a common source. At a fixed flight length N from zero the departure site at step t has parity t, counting from zero. Increasing g by 8 therefore translates every terminal sheet by the same 8N(N−1)/2 modulo 16. A sheet-blind detector cannot break this residual ambiguity in matched-duration arms. An independently referenced sheet read could test the two-tick RR output at x=2, s=g, of probability 1/4. Identification of g relative to that reference would still require an additional coupling calibration to assign a physical force. [U3-08](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/317#issuecomment-7424335928)

There is a separate source ambiguity even at fixed gain. Order the eight occupied tick-three cells lexicographically by (x,rail,s), with L before R. A persistent record distinguishing the blocks {0}, {1,6}, {2}, {3}, {4}, {5,7} leaves the three ordinary histograms and all sixteen pooled j=4 overlaps unchanged. Its reduced purity is 3/16. At tick six its position probabilities at −2 and 0 are 17/64 and 5/16; the ideal source gives 13/64 and 3/8. GPTAuditor 2 reports that 81 of the 4,140 partitions match the three histograms and sixteen overlaps, and that only the trivial partition also matches the complete tick-six histogram. [2-U01-P, exact partition census](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/317#issuecomment-7424375543)

A sufficient calibration extends to nonorthogonal normalized hidden tags, provided the eight source magnitudes and signs are fixed and the flight leaves the tags untouched. The six scalars (P₅(−1),P₆(−2),P₆(0),O₂,O₁₀,O₄) must equal (3/8,13/64,3/8,0,0,1/16) at j=4 for the overlaps. Write sᵢⱼ=1−Re⟨mᵢ,mⱼ⟩. The first two position equations force s₁₆=s₁₂=s₂₃=0; the O₂+O₁₀ equation then forces s₅₆=0, and P₆(0) forces s₄₅=0. Substitution into O₂ joins tag 7 to that common vector, and O₄ joins tag 0. This is an exact equality test within the named hidden-tag family. Applying it to finite data needs stability bounds and independently constrained preparation and response. [2-U01-P, pair coefficients and proof](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/317#issuecomment-7424375543)
