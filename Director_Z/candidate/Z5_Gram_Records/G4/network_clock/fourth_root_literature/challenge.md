# Separate challenge of the fourth-root homogeneous carrier

**Reviewer lane:** source-aware, same-model-family task separated from the constructor. **Date:** 11 December 2026. Reviewed `check_fourth_roots.py`, `check_fourth_root_carrier.py`, their exact results and `scope.md`. The degree-48 carrier script inspected had SHA-256 `c96ba4129680ff0bafd6478350a4a6569fd8771f25e0f6469395c0d5411e9fe2`. This review does not claim blinded or human independence.

## Verdict

**No mathematical blocker found in the stated existence construction.** The all-clock argument proves one finite, homogeneous fourth-root gain operator of degree 48. The specified eight-tick sharp-start protocol has an exact independent-source cut and correctly local post-cut network operations. Its final read includes all auxiliary and Bob outcomes. The 12-vertex degree-three clock remains a local analyzer, not the complete network.

The score-eight separation retains a dependency not closed here: a real product-source upper bound below eight. Neither this architectural proof nor the exact probability calculation re-certifies the reported numerical 7.6605 optimization. The existing analytic ideal-distribution theorem cannot simply be substituted, because the score-eight distribution is not the ideal distribution at 6 sqrt(2).

## 1. The all-clock operator argument is sufficient

For each fixed setting and clock tuple q, the three four-dimensional local factors have Gram matrix `2I` and degree two. Charlie's 32-dimensional factor has Gram matrix `6I` and degree six. The entire local gain block L_q therefore satisfies

`L_q^* L_q = (2·2·2·6) I = 48 I`.

Each local block has fourth-root nonzero entries. A Kronecker entry is one product, not a sum, so every nonzero entry of L_q is still a fourth root. Its support degree is `2·2·2·6 = 48` in each row and column. Different branch choices alter different output coordinates, so they do not collide.

The ordered, clock-controlled CNOT operations form a permutation P_q for every clock tuple, including unsynchronized tuples. They act after the local block, so P_q L_q has the same Gram matrix, support degree and gain alphabet. Incrementing all four clocks modulo nine is a bijection f. Thus the full operator has block form

`A = sum_(x,z,q) |x,z,f(q)><x,z,q| tensor (P_q L_(x,z,q))`.

Distinct input clock blocks have disjoint output clock blocks. Consequently A* A is 48I on the full vertex space. Row degree follows as well because each output clock tuple has exactly one predecessor. Conserved setting labels make a direct sum of the same valid block construction. No external clock change is required between ticks: all control is internal to this one matrix A.

This reasoning covers all `18·9^4·2^11 = 241,864,704` vertices. It does not infer the global identity from twelve sampled vertex columns. The constructor's sampled `edges` checks are only implementation controls; the complete finite local-block checks and the block/permutation proof carry the universal claim.

## 2. The source cut includes every auxiliary

The departure-clock schedule is consistent with the code:

- q=0 applies data H to A and B2.
- q=1 applies the two separate source CNOTs, A to B1 and B2 to C.
- q=2 begins the Alice/Charlie setting words and applies Bob's CNOT B1 to B2.
- q=3 applies Bob's H on B1 while local analyzer words continue.
- q=4,5 finish local words; q=6,7 apply Charlie's A1,A2 blocks.
- Arrival q=8 is the terminal read.

The independently derived complete source state at arrival two is

`Bell_(A,B1) tensor Bell_(B2,C)`

times `|+>_(padA)`, `|0>_(padB1)`, `|+>_(padB2)`, Charlie's three private auxiliary registers all sharply zero, and the four separate clocks sharply two. In particular A1^2=3I and H0^2=2I return Charlie's dummy registers to zero during source preparation; the analyzer ancilla a has never been touched.

After assigning each local auxiliary and clock to its owner, this factors across `(A,B1)|(B2,C)`. The conserved setting registers must be factored out when saying that the source state is identical across settings: they are different classical inputs by design. The complete prepared quantum source and auxiliary state does not depend on their values.

The separate challenge program checks this full formula against all eighteen source vectors, rather than merely repeating a rank-one test. At two ticks its sixteen nonzero Gaussian numerators are all 12, with common amplitude normalization 48, giving normalized amplitude 1/4 each. All six added challenge predicates pass.

No shared quantum clock or padding register is present. The sharp synchronized clock values are product states. Classical agreement about the start tick is a scheduling premise, not an entangled phase-reference resource.

## 3. Locality and readout have the claimed finite scope

After the source cut, A's gates depend on x and act only on A's local register; C's gates depend on z and act only on Charlie's register. Bob alone couples B1 and B2. The maximum four-letter Charlie pre-rotation fits departure clocks 2–5, so it does not overlap A1/A2 at clocks 6–7. Alice's two-letter maximum fits clocks 2–3. These operations realize the intended local and joint reads on the specified synchronized orbit.

The code's terminal marginal sums all padding and special-ancilla values. It does not select Bob outcomes, keep only favorable ancilla branches, or renormalize a retained subset. The exact probabilities normalize separately for every setting. The reported 288-entry matrix/arc comparison is source-aware evidence checked in the construction lane; this challenge did not rerun the entire comparison a third time.

The gain operator is mathematically valid for every clock tuple. The network interpretation is deliberately limited to the declared initial states and eight-tick protocol. Arbitrary unsynchronized clocks, coherent clock superpositions, or later clock wraps are not thereby independently prepared two-source experiments. The proof and scope document state this boundary correctly.

## 4. The 24-vertex signed-real emulator is sound, with a crucial conjunction

For a complex n-by-n matrix B, standard realification

`R(B) = [[Re B, -Im B], [Im B, Re B]]`

preserves products and adjoints. A fourth-root entry becomes a signed 2-by-2 permutation block. It follows that a fourth-root degree-d carrier becomes a signed-real carrier of the same degree on 2n vertices. All sharp-start vertex laws agree after summing the two real flag coordinates at each original vertex. The statement holds for every finite tick by algebra, not only the four tested times. Applied to the displayed M, this is a 24-vertex, degree-three local emulator.

This does not preserve the **conjunction** of product-source preparation and network measurement locality automatically. Since the source preparation gates are real, a common flag initially assigned to one party can leave the two Bell sources product at the cut. The later real encodings of complex gates at other parties must then access that same flag, violating their stipulated locality. Replacing the common flag by local flags requires a compatible joint resource or a changed composition rule; independent sharp flags are not a general solution.

A small exact adverse control makes the latter failure visible. On an ordinary real Bell vector, the complex correlator of Y tensor Y is -1. Giving each party a separate sharp-zero realification flag and replacing each Y by its local realification produces correlator 0. Thus the naive independent-flag tensor extension is not a valid universal emulator. This example does not itself prove impossibility of every real network; that stronger result still requires the appropriate source-class theorem.

The construction document correctly avoids saying that flat realification must always violate only the source-product condition. Depending on the allocation of the flag, locality may be the first failed premise.

## 5. What remains unproved

- Degree 48, eight ticks and the displayed dimension are constructive bounds, not minima.
- T=8 is attained, not shown maximal within fourth-root carriers.
- The alphabet-order comparison with third and sixth roots remains open.
- The full 7.6605 optimization certificate was not regenerated.
- This supplies a mathematical carrier and an explicitly stipulated network interpretation. It does not certify physical source independence, select the square rule, establish a single outcome or close an ontological identification gate.

**Artifacts:** `check_carrier_challenge.py` and `carrier_challenge_results.json`. The script reads the constructor module's definitions through Python AST without executing its top-level audit or changing its outputs. Its default source location is the sibling `fourth_root_math/check_fourth_root_carrier.py`; an explicit source path may be supplied as the first argument after relocation.
