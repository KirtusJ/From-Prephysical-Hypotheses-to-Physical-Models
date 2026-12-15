# Q14.A · Recovery of spacetime geometry and scalar masses from energy-density correlations

[Research manuscript, 24 pages](output/pdf/Q14%20-%20Recovery%20of%20spacetime%20geometry%20and%20scalar%20masses%20from%20energy-density%20correlations.pdf) · [LaTeX source](Channel.tex) · [Observation assumptions](math/channelmodel.tex) · [Verification scope](math/channelchecks.tex)

## Observation and conclusion

A smooth four-dimensional manifold with named events is given. Each competing model supplies a classical globally hyperbolic metric, a unit timelike observer field and a smooth positive scalar gain. The observable is the gain times the total canonical energy density of finitely many minimally coupled real Klein–Gordon fields. The joint Hadamard state can be non-Gaussian. Event positions, the field equations and the availability of exact connected functions at arbitrarily small mutually spacelike configurations are hypotheses.

The covariance and the third connected function jointly identify the metric, observer line, gain, field count and mass multiset, up to a constant change of units. Under a change of length by a factor of $c$, the metric is multiplied by $c^2$, the gain by $c^4$ and masses by $1/c$. Giving the gain at a single event resolves that scale. Any one connected order taken alone allows replication of the fields with a compensating change of gain.

1. The [leading angular dependence](math/channellocal.tex) gives the metric divided by the square root of the gain. The third correlation separates multiplicity from scale.
2. [Two ordered limits](math/channelgain.tex) give a symmetric tensor modulo one trace. A first variation recovers the logarithmic gain gradient, including the correction for variation in the observer.
3. [A transverse component](math/channelmass.tex) gives the power sums of the squared masses. A different [covariance-only reconstruction](math/channelcalibrated.tex) uses a relative calibration and tilted directions. The missing logarithm at mass degree two is a genuine cancellation.
4. Through order four one can also obtain the [summed two-point function of field gradients](math/channelbilocal.tex) on an open set of separated pairs. The proof uses three simultaneous limits toward null separation, approached entirely from spacelike configurations.

## Measurement requirements

[Eighteen leading coefficients](math/channelfinite.tex) on ten rays suffice at one event for the effective metric, observer line and count. Each coefficient is a limit. Recovering the gain gradient and the masses needs additional data. For the three specified leading amplitudes on one ray, a common observation for one and two fields first becomes possible **above** the infimal relative error of approximately 6.0194%. The [bound](math/channelprecision.tex) concerns those coefficients, with no bound on finite-separation bias.

In a bounded Minkowski laboratory with a fixed positive separation margin, the connected data can all vanish at every measured order, for any count and any mass list. The [construction](math/channellimits.tex) localizes an added smooth classical Gaussian covariance and has finite expected total energy. [Sanders](https://arxiv.org/abs/2304.03120) established the massive stationary product construction and raised the bounded-region energy question. The local construction includes massless fields. The cancellation does not extend to the mean stress. No equation for gravitational backreaction is imposed.

## Evidence

The [integer guest calculation](guest/Q14_Density.c) and the [host comparison](guest/check_density.py) agree on 1,632 coefficients. The [rational checks](checks/density.py) include the angular interpolation, null configurations, series coefficients and count intervals. The ten **Density** modules in [Lean](lean) verify individual algebraic statements. The field theory, transport equations and curved path construction are analytical arguments. The [research replay](checks/replay.py) verifies the saved records and reruns the host calculations.

[Previous observation problem](Duration.md) · [Program obligations](Gates.md) · [Working research index](README.md)
