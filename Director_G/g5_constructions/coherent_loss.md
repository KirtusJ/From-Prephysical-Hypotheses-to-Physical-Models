# A detector that passes sharp calibration and hides every late arrival difference

The [35/39 threshold](acquisition.md) requires an efficiency floor for the signal states at the terminal read. Calibrating each sharp rail and sheet separately can give a much better apparent threshold and still miss the effect. For either sheet order 29 or 30, one fixed detector reads the correct well on every sharp basis state with probability at least **211/216**. Yet it makes the entire coherent and hidden-copy flight records identical. The counterexample acts only between internal modes of the same well. It never reports a wrong position.

At terminal well x let a and b be the real integer rail-and-sheet amplitude columns routed through early wells 2 and 4. The passing early aperture has one coherent column a+b. After a persistent well copy the column populations add incoherently. Their local unnormalized state difference is D=abᵀ+baᵀ. All reported probabilities below divide by 16,384 original launches. The column norms also reproduce the archived finite source counts. [Original flight](../Two_scales_on_one_flight.md) · [Exact signed-history and detector checker](check_coherent_loss.py)

## A common position detector

Put d=tr D=2aᵀb. At a well with d=0 retain the ideal read. At every other well take the componentwise sign vector w=sgn(a+sgn(d)b), with zero mapped to zero. Define α=d/[2(wᵀa)(wᵀb)] and the effect Eₓ=I−αwwᵀ on that well. This is a construction for these two flights. The denominator and positivity must be checked at each occupied well. For the readout use one result per well and collect the complements I−Eₓ in a single erasure result. The equation tr(EₓD)=0 gives equal detected mass at every well. Early failure branches were identical before this shared terminal channel, and erasure probability agrees by normalization. One detector per order suffices for both aperture hypotheses, all early outcomes and every launch. The construction does not give an implementation from the primitive gate set.

| Well | Ideal coherent, copied counts | Smallest sharp-basis efficiency | Largest eigenvalue of loss |
|---:|---:|---:|---:|
| −4 | 15, 15 | 1 | 0 |
| −2 | 104, 94 | 211/216 | 5/9 |
| 0 | 233, 233 | 1 | 0 |
| +2 | 468, 420 | 87/88 | 35/88 |
| +4 | 285, 337 | 66/67 | 33/67 |
| +6 | 288, 292 | 1321/1323 | 20/441 |
| +8 | 73, 75 | 299/300 | 11/150 |
| +10 | 6, 6 | 1 | 0 |

For instance the shared +2 read retains 7895/22 counts in expectation under either hypothesis. Its efficiency on every basis vector is at least 87/88. Along w the efficiency drops to 53/88. A diagonal calibration constrains the diagonal, while a universal floor on signal states constrains the smallest eigenvalue. At the extremes, a completely ideal read separates the two models and a completely erased record conceals every difference. This example locates the ambiguity inside the interval relevant to the proposed calibration.

## A terminal intervention with a checkable effect

After the last step, independently draw uniform r∈{0,1} and s∈ℤ/Mℤ, and phase each internal basis vector (j,y) by (−1)ʳʲ exp(2πisy/M), with the rail encoded by j=0,1. Average the read over the draws. Summation of the two finite characters annihilates each off-diagonal element of Eₓ. The ideal position projectors commute with the intervention. The resulting diagonal effects obey an operator lower bound eI whenever every sharp efficiency is at least e. Thus the separation implication above 35/39 applies to the two finite flights, even if the *effective* efficiency within a coarse bin differs between preparations. The general threshold's sharpness assumes separately fitted nuisance responses and need not hold for the smaller class of shared phase-averaged devices.

There is a stronger design if a single diagonal response applies numerically to the two compared preparations. At well −2 the nonzero *microscopic* diagonal differences 2aᵢbᵢ are exactly 2, 2 and 6. All other differences there vanish. For any common microstate efficiencies ηᵢ≥e this named well therefore has a detected contrast of at least 10e/16384. Every positive e separates the population laws under this paired design. At e=0 the always-erasing detector is admissible. Using a common class of possible devices in two unpaired fits would not enforce this common response.

For the constructed detector, averaging restores a +2 difference of 521/(11·16384) per original launch. This provides a population-level check with the ideal, undisturbed, and phase-averaged detector on the same preparation. Physical realization requires a calibrated terminal phase intervention, independent randomness and a stable detector that cannot change its response with the random setting. A finite random sample needs uncertainty bounds. Zero readout crosstalk between wells and faithful launch accounting remain premises. The project's randomized-position calibration is related and uses a different symmetry intervention. [Existing terminal calibration](../Calibrating_a_position_read_after_flight.md)
