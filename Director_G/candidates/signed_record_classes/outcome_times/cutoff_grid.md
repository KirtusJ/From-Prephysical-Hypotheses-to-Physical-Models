# G6 candidate ontology — givens and stipulations · identifying a pair of potential detection times

**Readout extension, partial candidate.** Passive first-arrival evidence can support several incompatible physical mechanisms. Randomizing each detector's deadline separately adds a specific observation. This result concerns a detector that is eligible from the same start until its assigned cutoff and a comparator that returns the first *eligible* hit. If the earlier channel was disabled or had already closed, the other can still win. The clocks and the ordering of their potential times must be stable across settings. A silent absorber on a disabled arm that removes the excitation from the other arm can violate this premise. [Physical claim and measured controls](README.md)

## What is recoverable

Use a common finite grid $t_1<\cdots<t_m$ with an additional setting 0 that physically disables a channel. For the latent hits assign bins $I,J\in\{1,\ldots,m+1\}$, with overflow for times beyond the last deadline, including never. In a randomized setting $(i,j)$ record $E_{ij},A_{ij},B_{ij}$, the fractions of **all** heralds giving neither, an A award or a B award. Settings are independent of the source. Use a fixed, calibrated policy for unresolved order. Timed decisions at separated stations require a declared reference frame or a physical comparison after the two local records arrive.

A common pair of potential times implies $E_{ij}=\Pr(I>i,J>j)$. Append zeros along the far row and column $m+1$ solely for evaluating differences. Then each joint bin probability is

$$h_{ab}=E_{a-1,b-1}-E_{a,b-1}-E_{a-1,b}+E_{ab}.$$

Thus the full coarse pair law is identified, including the common overflow mass. A product of the two inferred marginal laws is the independent-clock prediction. One deadline per channel at a time yields just one rectangle. A finite number of cuts does not establish independence inside the bins.

**A complete population consistency check.** Require nonnegative normalized outcome triples, $E_{00}=1$, and $h_{ab}\ge0$. The part of A's award for which only A was eligible has mass $E_{0j}-E_{ij}$. Subtract it:

$$R_{ij}=A_{ij}-E_{0j}+E_{ij}.$$

The two axes of $R$ must vanish. Its cumulative mass consists of pairs within both cutoffs awarded to A. Finite differences give $q_{ab}=R_{ab}-R_{a-1,b}-R_{a,b-1}+R_{a-1,b-1}$ for $a,b\le m$. The conditions are

* $q_{ab}=h_{ab}$ when $a<b$, and $q_{ab}=0$ when $a>b$.
* $0\le q_{aa}\le h_{aa}$ on each diagonal cell.

These conditions are sufficient as well. Allocate the recovered mass to the bins. Put two distinct interior times in each common bin and assign its mass in the two possible orders with weights $q_{aa}$ and $h_{aa}-q_{aa}$. Put overflow at infinity, where no actual cutoff reads it. Forward summation gives all three original arrays. An instrument that admits only discrete tick times and enforces a known tie policy can impose additional equalities. Without that information, a strict order inside a bin and a tie resolved to the same winner are indistinguishable.

Another check uses the shorter cutoff $k=\min(i,j)$. If $i>j$, extending A alone beyond $k$ must give $A_{ij}=A_{kk}+E_{kk}-E_{ij}$ while $B_{ij}=B_{kk}$. If $j>i$, interchange A and B. A comparator that changes its tie priority when a remote cutoff changes can pass every empty-gate test and fail this winner test.

## Two rivals that agree even in continuous time

Transform each potential time by $U=1-e^{-T_A}$ and $V=1-e^{-T_B}$. Independent unit-rate exponential clocks give uniform independent coordinates on the unit square. For a correlated rival use density

$$c(u,v)=1+\tfrac12 f(u)g(v),$$

where $f$ is +1 on $[0,1/8)$ and −1 on $[1/8,1/4)$, and $g$ is +1 on $[1/2,5/8)$ and −1 on $[5/8,3/4)$. Both are zero elsewhere. The density is everywhere positive and both marginals are exactly uniform. The entire perturbation has $u<v$. At fixed $u$ it integrates to zero over $v>u$, so every A-first time density agrees with the independent law. Every B-first time density agrees as well, since the perturbed region cannot have B first. All solo and common-deadline winner, survival and time distributions therefore agree.

Cut A at the 1/8 solo quantile and B at 5/8. The joint probability of both potential hits changes from $10/128$ to $11/128$. The probability that neither reports changes from $42/128$ to $43/128$. Both experiments can be performed using only the resulting first report and an incident denominator. Preregistering a margin and a sample size would be necessary for distinguishing them with noisy counts. A second source can simulate the same full threshold law before the launch; identification of the law alone cannot localize the randomness. An unbounded stream of attempted hits randomly labeled by port can also implement an independent Poisson race. A fixed single immutable destination is a smaller class. [Tsiatis, Theorem 2](https://doi.org/10.1073/pnas.72.1.20) · [Poisson marking and thinning, Last and Penrose, ch. 5](https://stoch.math.kit.edu/img/Last/lastpenrose2017.pdf#page=55)

## Replay

The exact Python program reconstructs all 286 distinct two-cutoff panels formed from three equiprobable deterministic bin/order assignments. It rejects a negative joint mass and a gate-dependent priority despite its valid empty probabilities. With finite sampled counts, exact equalities need simultaneous uncertainty intervals or a fit constrained to the feasible set before declaring a violation. Lean checks the binwise counterexample, gate-order change and independent panels in 4.19.0. The continuous density argument and the general inversion are given above.

```text
python -OO check_outcome_times.py
python -OO read_arend.py "Fig 4.zip"
lake +leanprover/lean4:v4.19.0 env lean PortGateRace.lean
```
