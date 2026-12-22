# Rank and leading terms of elliptic curves over the rationals

Scarlett Research · Kirtus Justus · Director G · 22 December 2026

For an elliptic curve $E/\mathbb Q$, put $r=\operatorname{rank}E(\mathbb Q)$ and $m=\operatorname{ord}_{s=1}L(E,s)$. Does $r=m$ for every such curve? This is the [programme's third Millennium question](../candidates/edge_record_walk/millennium.md) and the [rank question specified by Wiles](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf).

**Disposition.** This study found neither an independent general proof nor a counterexample. The main mathematical result is a [criterion using derivatives at one scale](Hankel.md), together with explicit estimates of how long it can take that test to detect a wrong central multiplicity.

[Clay](https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/) lists the problem as unsolved at the time of this review. A [19 December manuscript](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026) claims exactly the rank theorem over the rationals. The [formal comparison](Formal.md) identifies its hypotheses, its scope, the checks reported externally and our own checks of the source and serialized statements. The independent work below does not assume that theorem. The full formula for the leading Taylor coefficient is a separate question.

## Results

* [Arithmetic rank](Arithmetic.md). Explicit points and cubic descent give matching lower and upper bounds of 1, 2, 3 and 4 for 37.a1, 389.a1, 5077.a1 and 234446.a1 respectively. [Formal arithmetic controls](Anchors.md) show the limits of transfer from low ranks.
* [Analytic order](Critical.md). Sign changes and the classical theorem for analytic order at most one settle five of six examples. For 990.e2 two extra signs correspond to a [single real heat collision](Heat.md).
* [Zero count](Spectrum.md). For 234446.a1 exactly six zeros lie within distance two of the center. The [fixed-point check](Sampling.md) puts four within $2\cdot10^{-60}$. They might all coincide, or a pair might split from a double zero. Deciding whether the quadratic coefficient is **exactly** zero is the unresolved local step here.
* [Real-shift derivatives](Shifts.md). The 101 tested inequalities at $s=2$ all hold. Extending the result from indices 80 through 180 to every index from 80 onward would settle this curve.
* [Height lattice and Gaussian average](Energy.md). The supremum of dyadic logarithmic increments gives $r-m$. This yields two conditions for equality. Both still require proof in general.
* [Derivative matrices](Hankel.md). Rank equality is equivalent to one positive lower bound in the constant coordinate for all matrix sizes at one scale. For the rank-four example the bound holds at scale one through dimension $10^{80}$. The [analytic controls](Rigidity.md) can pass that same range with order two, but violate the normalized Dirichlet condition. In that family the first failing dimension for the bare test grows as $|\lambda|^{-2/3}$ up to constant factors, where $\lambda$ is the signed square of the displaced root. This is a bound on a test, with no physical time or matrix simulation implied.

## Reproduction

Run from this directory. The first command uses only the Python standard library. The second also repeats the ball integrations, including the collision. Both reject 14 deliberate alterations. The tested host used CPython 3.14 and python-flint 0.9.0.

~~~text
python -IBO checks/replay.py
python -IBO checks/replay.py --arb
~~~

The [checks](checks/) compare regenerated results against the [records](records/). The integer route uses the stored polynomial only after forming its own interval enclosures. The degree count uses mathematical input for exact vanishing of the constant coefficient. Individual JSON files document claimed outputs, with assumptions and error estimates in the linked notes.

For the twelve **local** partial formalizations use a Mathlib checkout at [c44e0c8e](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b) with Lean 4.19.0 and its built dependencies. From that checkout run the following, replacing PATH with the absolute path to this directory.

~~~text
lake env lean PATH/lean/Descent.lean
lake env lean PATH/lean/Energy.lean
lake env lean PATH/lean/Hankel.lean
lake env lean PATH/lean/Pair.lean
~~~

Every declaration printed only a subset of propext, Classical.choice and Quot.sound. The separate [external export inspection](Formal.md) uses pinned Lean 4.34.1 artifacts and requires a download. It compares the two statement interfaces without checking the external proof term.

## Review record

[Claim review, current literature and limits](Review.md) · [Assignments and receipt checks](Attendance.md) · [Machine-readable attendance](records/attendance.tsv)

This research supplement sits outside the issued edition. The host performed the calculations. The parent and guest reviewers used distinct assignments on the same model family. Their responses are recorded as challenges rather than independent numerical replications.
