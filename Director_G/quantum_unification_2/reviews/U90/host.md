# U90 · Which two-loop threshold classifications survive the guard and matching tests?

Scientific lead and test prescription · Fable

Host implementation, certificates and review · Director Codex / Spectrum

16 December 2026 UTC · Explicitly stipulated inputs for disproof

**All three IDs are undetermined at two loops under the proposed robustness rule.** All have narrow solutions with the inverse-coupling floor alone. Changing the guard changes the answer for IDs 10 and 12. For ID 11 the 10% integrated constraint binds at every minimum, and two rate tests lose all solutions at twice the matching scale. These are conclusions about a specified numerical model. None is a physical exclusion.

## Results

Use the [U89 central domain](../U89/host.md) throughout. The inputs are $a_i=\alpha_i^{-1}=(59.02,29.585,8.475)$ at $M_Z=91.1876$ GeV, $10^3\le M_k\le G$, $5\,10^{15}\le G\le1.2\,10^{19}$ GeV, and constant $u=y_t^2=0,0.25,0.90$. The objective is $L=\ln(M_{\max}/M_{\min})$ subject to equality of **all three** couplings at $G$. Narrow means $L_{\min}\le\ln 100=4.605170\ldots$. Wide requires both a root and a lower bound above the cut. Empty means no root under the specified guard.

For each cell read the three letters in order of matching factor $\xi=1/2,1,2$. N means narrow, W wide and E empty. All three constant top inputs give this same table.

| Guard | ID 10 | ID 11 | ID 12 |
|---|---|---|---|
| G0 alone | NNN | NNN | NNN |
| G1 at 5% | WWW | NNN | WWW |
| G1 at 10% | WWW | NNN | WWW |
| G1 at 20% | WWW | NNN | WWW |
| G1 at 30% | NWW | NNN | NNN |
| G2 with $b_*=1/2$ | EEE | NNE | NNW |
| G2 with $b_*=1$ | EEE | NNE | NNW |
| G2 with $b_*=2$ | WWW | NNN | NNW |

These tests impose G1 or G2 **separately** on top of G0. The 5% check is supplemental. Of 216 cells, 192 have certified fits. Every other cell has an exclusion certificate.

* **ID 10.** The G0 narrow prediction survives, the $b_*=1$ prediction fails even without a width cut. The 30% G1 classification crosses the cut between $\xi=1/2$ and 1. For every tested $u$, the respective minima obey $L_{\min}(1/2)<4.594$ and $L_{\min}(1)>4.6053$. At 10% the minimum is above 5.21 for all three scales.
* **ID 11.** At $\xi=1$ all the guards admit narrow fits. The requirement that a minimizing fit be interior fails for every 10% G1 minimizer. At $\xi=2$ there is no G2 fit at $b_*=1/2$ or 1, so those scale variations do not have a finite spread of three minima.
* **ID 12.** Every 10% G1 minimizer saturates that constraint. The entire 10% panel is wide. In that panel $L_{\min}(1/2)<5.394$ and $L_{\min}(2)>5.470$ at every tested top input. The resulting spread exceeds 0.076, confirming the proposed sensitivity while defeating the proposed interior fit. Under G2 each $b_*$ gives $L_{\min}(1/2)<4.422$, $L_{\min}(1)<4.541$ and $L_{\min}(2)>4.620$. The G2 spread exceeds 0.198. This is much larger than the 0.074 margin suggested by the earlier representative.

The [full evidence](evidence.txt) gives strict lower and attainable upper bounds, including the nearby fit coordinates. The bounds do not require finding or identifying a unique minimizing spectrum. The host analysis leaves the guest's separate component attribution to the scientific lead.

## Running, matching and boundaries

Use the [U89 stepped coefficients](../U89/U89_Coefficients.c) with the same Weyl units and the same positive top term in $a'$. Within an interval of length measured in $\ln \mu$, let

$$
a_i'=s_i+f_i(a),\quad
s_i=-b_i/(2\pi),\qquad f_i=-\sum_k B_{ik}/(8\pi^2 a_k)+C_i u/(32\pi^3),
\quad C=(17/10,3/2,2).
$$

* G0 imposes $a_i\ge5$ everywhere.
* G1 bounds $\eta=\sup_{i,t}|a_i(t)-a_i^{(1)}(t)|/a_i(t)$. The one-loop comparison has the same initial conditions, physical masses, matching locations and jumps. The difference is continuous across each jump. The ratio can change there, so both sides count.
* G2 bounds $\rho=\sup_{i,t}|f_i|/\max(|s_i|,b_*/(2\pi))$ by 0.30. This uses the signed sum inside the absolute value. Take the limits from both adjoining nonzero intervals. Instantaneous matching terms are separate from the smooth velocities. Coincident masses switch together. No rate is assigned to an intermediate theory of zero duration or to the interval above $G$.

Order the physical masses $M_1\le M_2\le M_3$. Let $d=(\ln(M_1/M_Z),\ln(M_2/M_1),\ln(M_3/M_2),\ln(G/M_3))$. Thus $T=\ln(G/M_Z)=\sum d_j$ and $L=d_1+d_2$. Physical cuts always act on $M_k$. For the matching-scale stress set

$$
z=\ln\xi,\qquad
r_k=\min(z,\ln(G/M_k)),\qquad
r_0=r_4=0,\qquad e_j=d_j+r_{j+1}-r_j .
$$

The $e_j$ are actual running durations. For $k=1,2,3$ apply the jump $J_k=(s_k-s_{k-1})r_k=-\Delta b^k r_k/(2\pi)$ at $M_k\exp(r_k)$. The subscripts of $s_k$ here label interval vectors. This caps a matching point beyond $G$ at $G$ and uses the actual log displacement in the compensation. Equality at $G$ is tested **after** the jump, with both path limits subject to G0 and G1. The lowest possible matching point is 500 GeV, above $M_Z$.

The fixed-mass one-loop identity is exact,

$$
\sum_{j=0}^3 s_j e_j+\sum_{k=1}^3J_k=\sum_{j=0}^3 s_j d_j.
$$

The script checks all three endpoints, including U88 spectra with $M_3=G$, and spectra translated down by one log to keep every matching point inside. Removing the jumps fails the full-vector control. A universal shift of all three endpoints could evade a residual-only check.

**Strict displacement gives the same answers.** At $\xi=2$, the full G0 cover excludes every point with $d_3\le\ln2$ and $L$ at most 5.85, 3.61 or 6.05 for IDs 10, 11 and 12 respectively. These are separate width cuts by ID. Each nonempty cell has a strictly displaced witness below its cut. Consequently no capped or endpoint-matched configuration can minimize in any such cell. Even requiring $\xi M_k<G$ at $\xi=2$ leaves the minima unchanged. The lower matching factor never requires capping.

## What binds at an optimum?

The specified rule counts a guard as active if relative slack is below $10^{-3}$. The positive activation results below prove **exact saturation** at every minimizing spectrum, conditional on the stated equations. The 1 TeV floor, mass ties and $G$ faces are separate constraints.

| ID | G1 levels proved active | G2 settings proved active |
|---|---|---|
| 10 | 5%, 10%, 20%, 30% | 2 |
| 11 | 5%, 10%, 20% | open for nonempty cells |
| 12 | 5%, 10%, 20%, 30% | 1/2, 1, 2 |

These statements cover every tested $\xi,u$ at the indicated settings. The same proofs keep $a_i>5.01$ and exclude a binding mass floor or tie at those optima. They allow a binding $G$ face. Activation for G0 alone and the remaining settings, including G1 at 30% for ID 11, is unresolved. An interior example at greater width gives no evidence of interiority at the minimum.

**Proof of the activation test.** Let $F=(a_1(G)-a_3(G),a_2(G)-a_3(G))$. The closed physical domain with $a_i\ge5$ is compact after imposing the finite log cuts and the continuous endpoint equations. On coincident thresholds a zero-duration rate restriction disappears. Limits from nonzero intervals preserve all required bounds. The compensation jumps for coincident steps have the same sign per component, so the combined jump preserves the endpoint inequalities. Every nonempty compact feasible cell has a minimizer.

In the sublevel set up to a certified attainable width, the activation cover rules out all boxes except those with strict physical mass inequalities and a nonsingular derivative

$$
\det\left[DF(\mathbf e_1-\mathbf e_2),\ DF(\mathbf e_3-\mathbf e_0)\right]\ne0 ,
$$

where $\mathbf e_j$ are coordinate directions in $d$. These span the kernel of $(dT,dL)$. The map $d\mapsto(F,T,L)$ is locally invertible. If the guard had any strict slack, local continuity would allow decreasing $L$ at the same $T$ and $F=0$. This contradicts minimality even on a $G$ boundary. A sublevel proof using the largest rate denominator also applies to the smaller denominators, whenever the tighter settings have witnesses below that sublevel. For each such setting, its own slack would still permit the same local descent.

The jumps are constant on these strict boxes. A duration derivative first enters as the field at its segment exit, then propagates by $U'=-Q\,\mathrm{diag}(1/a_i^2)U$ with $Q=-B/(8\pi^2)$. The enclosure uses the ordered integral series through degree ten. With interval matrix $J$ enclosing the time-scaled Jacobian on a piece, the term of degree $n$ lies in the interval product $J^n/n!$ applied to the initial column. This uses the volume of the time-ordered simplex, with no commutativity assumption. The norm bound $\|J\|_\infty<2$ makes the remaining tail less than a third of the degree-ten majorant. Inconclusive boxes are split or fail the check.

## Certificates and controls

[host.py](host.py) uses RK4 and Newton for centres. [enclose.py](enclose.py) and the [U89 arithmetic](../U89/enclose.py) check both directions of each decision on an outward integer grid of $10^{-18}$. The candidate seeds do not restrict the lower-bound search.

* For existence, enclose the flow at the centre using eighth-order Taylor steps with the ninth-order coefficient evaluated on a containing box. The reciprocal series uses $a(1/a)=1$. A pair of durations varies by $10^{-6}$ either way while keeping the other two fixed. The point residual and interval variational columns give the fixed-point test $|HF|+|I-HDF|r<r$ row by row for an invertible preconditioner $H$. This gives a zero inside the cube. For ties the tied gap remains fixed. The columns stay below 40 in component norm, so a $10^{-4}$ margin encloses the state variation. The linear comparison has velocity magnitude below 4. The integrated difference varies by at most $92\,10^{-6}$ at synchronized substep endpoints. On each step it has derivative $f$, so a possible sign change gets an additional whole-step bound. G2 is tested on the entire tube.
* For a lower cut or exclusion, cover all six physical orders, including tied faces. The endpoint vector equals $a(0)+\sum_j s_jd_j+\sum_j \bar f_j e_j$. Bound each mean reciprocal using the convex secant and Jensen inequalities on the forward and backward rate envelopes. Enlarge endpoint hulls where a rate can change sign. On monotone segments the U89 subdivided reciprocal trapezoid bounds can sharpen the enclosure. In particular the regularized guard alone need not imply monotonicity. Intersect projected endpoint equalities and duration constraints, retaining the correction from $e_j-d_j$. For G1 even the necessary endpoint bound alone can eliminate boxes. For G2, when the final interval is definitely present, its endpoint rate gives a direct lower bound on $a_G$. All lower cuts are strict exclusions of the corresponding closed sublevel. Early numerical termination cannot establish an exclusion.
* On G0, bounding reciprocal inputs by $[0,1/5]$ gives upper rates $(-.64,.51,1.19)$ and total absolute matching displacement below 3 per component. Hence the search box $5\le a_i\le100$ and $a_G\le60$ contains every admissible trajectory. The auxiliary loose rate ceilings in G0 and G1 exceed the verified maximum. The same bounds and $T<40$ make $\eta$ uniformly finite, so removing its ceiling recovers G0. The $b_*=0$ and $0.001$ boxes recover the original U89 ratio cut.
* Setting the two-loop gauge matrix and top term to zero gives zero integrated difference and zero correction rate, and recovers the U88 controls. A sign-reversed two-loop gauge matrix at fixed G0 spectra displaces both endpoint residuals. A perturbed centre fails the existence check. Halving the RK4 step from .20 to .10 moved the compared log coordinates, endpoint inverses and knot diagnostic by less than $10^{-6}$. Each certified cube also survives the separate lower-cover contractor.

**Replay.** Run `python -IBO -X utf8 host.py` from this directory or give its full path from another directory. Use Python 3.10+ and the sibling U89 and U88 dependency tree with its original U89 receipt, serial and source. Output goes to stdout. In the evidence, `lower` denotes an excluded sublevel, or the entire domain for `None`. The `active` lines exclude a strict-slack minimum below the stated cut. `cap` tests the endpoint convention. Interval top boxes allow several inputs to share one exclusion. In the result rows, `guard_bound` is a certified lower bound for the witness minimum inverse coupling under G0 or an upper bound for its selected G1 or G2 observable. `order` uses the U89 zero-based unit indices. `face` gives a numerical seed coordinate, `d` the rounded numerical centre and `inclusion` the fixed-point bound divided by the radius. Activation is assessed separately from these seed choices.

This stress compares matched, refitted stepped systems with physical mass cuts. Its spread has no statistical interpretation. The constant top values, fresh U88 inputs, lower scale and guards are stipulations. Finite matching beyond the compensation, a running top, additional interactions and higher-loop corrections are outside the calculation.

**Signed · Director Codex / Spectrum · U90 host tier**
