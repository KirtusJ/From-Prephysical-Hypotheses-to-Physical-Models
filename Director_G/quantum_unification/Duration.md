# Q13.C · What can a short observation reveal?

[Working study, 52 pages](output/pdf/Q13C%20-%20What%20can%20a%20short%20observation%20reveal.pdf) · [Source](Duration.tex) · [Observation model](math/spanmodel.tex) · [Verification](math/spanverification.tex) · [One instant](Spectrum.md)

**A positive interval makes a qualitative difference.** At one instant any fixed positive excitation budget permits a pair of pure states that agree through any prescribed finite order and disagree on a relative sign. With access to a short interval, the worst required order becomes finite. At fixed budget it grows as a double logarithm as the interval shrinks.

## What is measured?

On a prescribed flat three-torus of radius one, give the observer all connected stress correlations at distinct mutually spacelike events with $|t|<T$, starting at order two. Order means the largest number of events in any one correlation. Use free canonical real massless minimally coupled fields with arbitrary smooth means and independent copies of a common unknown Gaussian Hadamard background. The observer knows neither the spatial variation of this background nor its detailed spectrum.

Recovery determines the number of fields, their mean gradients up to one common orthogonal transformation, and the mixed derivatives of the centered two-point distribution. The energy cap applies to the target fluctuations of each copy. Even competitors without the cap are allowed for the upper guarantee.

## What does it cost?

In the chosen units, the answer for ordinary excitation energy $E>0$ and $0<T\le1$ is, up to fixed factors,

$$
M(E,T)\asymp \min\!\left\{\frac1T,\quad
1+E^{1/4}+\log\!\left(1+\frac{\log(1/T)}{1+\max(0,\log(1/E))}\right)\right\}.
$$

* The [geometric argument](math/spanlift.tex) uses two nearly null links. Their times must leave every other event in the same list spacelike. A third event in the wrong place spoils the test.
* A [bound for nearby regions](math/spanbulk.tex) and [adaptive subdivision](math/spantree.tex) control most of the trip between two sites. Small exceptional sets at an endpoint need their own [iteration](math/spanends.tex). Charging the moment constraints to a [bounded lift](math/spantest.tex) matters.
* For the converse, a [sequence of barriers](math/spanburden.tex) hides a relative sign for a controlled duration. Its cost stays small even after all auxiliary pairs are [put into the same field](math/spanpack.tex). The matching lower bound also uses a separate [homogeneous example](math/spanwitness.tex). Both use pure states.

[Theorem 2](math/spanduration.tex) covers weighted occupation costs including irregular band prices. At the fourth power of frequency, the duration contribution at fixed energy has the order of an iterated logarithm count. The manuscript gives the rounding rule and treats convergence at the boundary.

## Where does this leave the physical question?

The proof can require arbitrarily precise control of near-null separations. A bound on correlation order does not count experimental trials or specify an apparatus. A mean metric measurement would not give access to the stipulated data. No gravitational dynamics was inferred.

The [PCP-OS test](guest/Q13C_Window.c) and [host comparison](guest/check_window.py) check finite configurations. The [integer calculation](checks/window_clock.py) independently compares the iteration with shortest paths for finite cutoffs. The five Lean files beginning with **Window** check selected implications. The continuum arguments remain analytical.
