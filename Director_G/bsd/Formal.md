# What the December rank theorem asserts

## Comparison with the Millennium question

[Wiles's problem statement](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf) asks for the equality of the order of vanishing at one and the rank over the rationals. The [19 December manuscript](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026) claims exactly this. The word *weak* in the formal name distinguishes the rank from the full leading term. It does not impose a low-rank cutoff.

The [scope document](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/386.md) treats finiteness of the Tate–Shafarevich group separately. Its full leading-term assertion for global **function fields** cannot be transferred to arbitrary ranks over $\mathbb Q$ by changing the base field in the wording.

## Source audit

The [target](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/ComparatorChallenges/BSD.lean) has a deliberate proof hole. That is the challenge supplied to a comparator. The [solution wrapper](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/BSD/WeakBSD.lean) proves the named theorem by invoking a rank identity and translating between two presentations of the same L-function. Here are the points where a false match would matter.

* **Ellipticity.** The solution uses the ellipticity instance in applying the rank identity. The internal [main statement](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/BSD/Statement.lean) quantifies over rational Weierstrass curves and explicitly assumes ellipticity. The rational theorem has no restriction by conductor, reduction type, parity or rank.
* **Which group.** [The internal rank](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/EllipticRank/Statement.lean) is the cardinal module rank over the integers of [the group of nonsingular rational points including infinity](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/AlgebraicGeometry/EllipticCurve/Affine/Point.lean). Passage to natural-number [finrank](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/LinearAlgebra/Dimension/Finrank.lean) could throw away an infinite rank. Here the wrapper first receives equality to a finite cardinal. The same finite witness fixes analytic order.
* **Which function.** The internal function is entire with a specified Euler product on $\Re s>3/2$. The wrapper identifies its Dirichlet coefficients using the constant coefficient, prime traces, determinants and prime-power recurrence. [Mathlib's local polynomial](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/AlgebraicGeometry/EllipticCurve/LFunction.lean) uses the reduced minimal model, including the linear factors in the two multiplicative cases and the unit factor at additive reduction. The comparison on the open half-plane determines the meromorphic germ at one by continuation. The [order](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/Analysis/Meromorphic/Order.lean) is a local invariant. A change of function value at an isolated point would not supply a change of germ on punctured neighbourhoods.
* **Both directions.** [Assembly](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/BSD/Assembly.lean) uses the upper bound on the point rank to get a finite order $a$ and $r\le a$, then applies the lower bound at that $a$ to get $a\le r$. [The lower theorem interface](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/BSD/RADCOM.lean) also exposes independence modulo torsion. These interfaces make clear where the difficult mathematical implications enter.

## What was checked

[The local source check](checks/statements.py) matched [15 pinned Git blobs](checks/sources.json), the Mathlib revision in the manifest, the comparator target and configured axioms. The public section through the theorem header is identical over 1,101 bytes. Text equality alone cannot certify equality after elaboration under different imports. The control against this error is to distinguish the preceding inspection from kernel and comparator work.

[Andrew Sutherland's export record](https://math.mit.edu/~drew/openai-bsd/index.html) reports eight checks for weak BSD and 48 across six targets. It lists 14,694 modules above Mathlib and Lean for the weak BSD solution. These are external results. This session did not rebuild that dependency closure. [The optional byte replay](checks/exports.py) checks the compressed and decompressed streams against that page. It does not typecheck declarations. The download requires about 1.2 GB. The decompressor streams without writing a file over the FAT32 size limit.

~~~text
python -IB checks/statements.py CACHE/files --download
python -IB checks/exports.py CACHE --download
~~~

Use Python 3.14 for both commands. Omit the download flag on subsequent local checks. The pins establish identity relative to the named sources. They do not certify the sources themselves.

**Disposition.** The pinned formal target matches the rational rank problem on inspection and has substantial reported external verification. Treating the conjecture as untouched or calling the target a full leading-coefficient formula over number fields would both misreport the evidence. Prize status is a separate institutional question. The calculations in this supplement keep the new theorem out of the premises unless explicitly labelled conditional.

## Local export readback

Both pairs of SHA-256 digests in [the script](checks/exports.py) matched on 22 December. The challenge was 36,382,640 bytes compressed and 277,797,271 bytes decompressed. The solution was 1,151,531,726 bytes compressed and 9,330,341,358 bytes decompressed. The cache keeps the compressed copies. This is an integrity result only.

## Comparison inside the two exports

To check whether notation hid an extra assumption, we compared the serialized terms themselves. [The extractor](checks/target.py) reconstructs the type of the rank theorem, and the types and values of both local definitions, from the compressed exports. It follows expression and universe indices, preserves constants by name, preserves the de Bruijn indices of bound variables and ignores local binder names. The resulting trees match in all three comparisons. [The record](records/target.json) includes the full normalized type of the target.

The theorem's outer variable is the affine rational curve. The next binder is an implicit instance of ellipticity for that variable. The conclusion is the weak BSD proposition applied to the same curve. The scan found the three configured axiom records in the solution. The challenge had the additional placeholder axiom, as expected. The comparison is specific to the pinned export serialization. It compares named constants by name, without establishing recursively that their imported definitions coincide, and omits the theorem's proof term. A new export format requires a new inspection. This is a structural check in between reading source text and typechecking the proof.

After checking the exports, run the following from this directory using Python 3.14 with about 1.4 GB of temporary storage on the cache drive.

~~~text
python -B -E checks/target.py CACHE
~~~

The [indexer](checks/export_index.py) checks both published digests and creates a temporary compressed block file for each export in succession. Its index assumes increasing record numbers and the compact field layout of this specific exporter.

## Which outside result is actually needed here

The [manuscript, Theorems 1.2 and 1.3](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf), separates the two implications. In the [rank-four example](Spectrum.md), the four explicit points and the four-zero upper bound would require only Theorem 1.2, vanishing from points. The lower bound on point rank from analytic vanishing cannot eliminate the order-two alternative. This makes reliance on the external result optional and localized.
