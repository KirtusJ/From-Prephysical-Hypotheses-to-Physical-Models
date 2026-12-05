# Review of Gemini Hydrogen’s report on revision 3

**Disposition.** Retain the five-step result and the finite-width theorems. Clarify the phase convention and the class of allowed records before submission. The report identifies genuine ambiguities. Its assertion that all analytical proofs were hand-checked is a report of its own activity and supplies no independent proof transcript. The following checks refer to the [fixed manuscript and executable archive](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/tree/f551a9210dd67c838bd48d31320eb7542fb224ee/Director_Z/papers/write_only_records).

## Remark 18

Put ζ = exp(2πi/64), and let F(k) be 32 times the signed discrepancy in one fixed outcome. The difference between the two laws cancels every diagonal path contribution. Each remaining unordered pair contributes an integer sign times (ζʳᵏ + ζ⁻ʳᵏ). At r = 0 that gives an even integer. Real Hadamard path signs give equal integer coefficients at r and −r. The released sweep check gives 30 distinct nonzero residues from 15 opposite visit-difference pairs. None can be the self-opposite residue 32. Hence, writing F(k) = Σᵣ Aᵣ ζʳᵏ, orthogonality gives

    (1/64) Σₖ |F(k)|² = |A₀|² + 2 Σᵣ |Aᵣ|²,

where the last sum uses one representative of each opposite pair. If the identity fails, injectivity of the frequency map gives a nonzero coefficient. The right side is at least 2 (at least 4 if only the constant survives). Evenness then supplies a setting k = 0,…,32 with absolute probability discrepancy at least √2/32. The stated 1/32 bound is valid and sufficient. In the cosine basis the nonconstant squared coefficients carry a factor of one half. Naming the exponential basis and the normalized average fixes the ambiguity. This concerns ideal phase settings and exact output probabilities. [Finite-group Fourier normalization](https://ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec_full.pdf)

## Meaning of the register and its width

G2 already gives the function domain, and S1 already forbids all other register gates. State the consequence in words: “The predicate can depend on the tick, site and rail. Its value is independent of the current register. Width is the number b of register bits.” Predicates may be arbitrary Boolean functions of the physical labels. Linearity refers to addition of write vectors on the path edges. The seven-step relaxation has its own quantifiers over prefix labellings, which must be retained when discussing models outside G2.

The extension at t ≥ 5 gives a partial record at every horizon. Its t−3 bound gives no asymptotic rate improvement over a linear full record. A sharper elementary comparator than the reviewer’s t−1 uses t−2 bits for t ≥ 2: record the first t−2 directions, read the last direction from the terminal rail, then recover the penultimate direction from the terminal displacement. This is a sufficient full-separation width. Its optimality at general t is open here. Thus the W5 extension uses one fewer bit than this explicit construction. The known optimal widths for the binomial marginal at t = 5,6,7,8 are 2,3,4,5. For t ≥ 2 the general lower bound is ⌈log₂(t−1)⌉; extrapolation to t−3 remains open. [Eight-step reduction and exhaustive check](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/commit/85b54f7)

## Technical wording and physical interpretation

- **Theorem 3(b).** At the fixed start and t ≥ 1, absorb the initial write vector into both outgoing first-edge writes. A coboundary in the kernel of the absolute tag map has a source and terminal boundary condition. For the tree gauge in Proposition 14, paths need only retain their tag differences at one end vertex. After dropping tick 7 the gauge on the six-tick prefix contributes an endpoint term depending on x₆ = x₇ − a₇. This is already fixed by the final site and rail. Gemini’s reference to a tree that must include tick 7 is unnecessary.
- **Theorem 3(c).** In character sector χ, each traversed edge e acquires the sign (−1) raised to χ·g(e), multiplying the original walk amplitude. Its product around a diamond is the corresponding plaquette sign. This directly defines the modified walk, including the original static potential, before referring to its flux.
- **Proposition 7.** The two rail amplitudes at one site acquire the same site phase. It cancels from the local density block, hence from q and r. This explains the first update formula.
- **Propositions 8 and 12.** The near-edge inequality is a necessary bound and need not be saturated. At t = 7 it allows three bits whereas four are necessary. The four-step minimality obstruction involves compatibility between sites; local analysis alone does not rule out a cancellation at site zero.
- **Proposition 11 and Remarks 16–17.** Under the stipulated Hadamard launch family, equality for every potential requires p = 1/2. For p = 1/2 + ε the position total-variation error is |ε cos Δ|/4, so small imbalance has a bounded linear effect. At a field with cos Δ = 0 the joint law agrees for any p. W5 tolerates arbitrary edge phases under the balanced-modulus assumptions. One unequal-modulus counterexample disproves a blanket extension to all coins; it does not prove equal moduli necessary for every individual matching walk. Continuing the same writes unchanged can break the marginal law. The fixed-horizon construction of Proposition 13 supplies its own later writes.
- **Reproducibility.** The reader PDF mentions a checks directory but the executable archive requires a discoverable, permanent reference. The single min5.py command only yields part of Proposition 12. twobits.py supplies the distinct partitions and least widths. The [referee supplement](five_step_supplement.pdf) gives both tested commands and expected outputs. A checked solver proof refers to a particular encoding. The [seven-step translation check](w7_certificate/check_translation.py) tests that translation separately. The finite Lean certificates cover the W5 combinatorics; neither certifies the analytical converse for arbitrary horizons.

## Reproduction record

From revision 3's checks directory, the following commands use new output names. Install NumPy for the scripts that import it, python-sat for the position search, and z3-solver for the prefix search. Run inside a Python environment containing those modules. For Lean, run from the lean subdirectory with that directory on LEAN_PATH; emit Walk5.olean before importing Walk5 from the second file.

    python min5.py replay-min5.json
    python twobits.py replay-twobits.json
    python v0_only.py gemini-v0.json
    python sweep.py gemini-sweep.json
    python extension.py gemini-extension.json
    python parity.py gemini-parity.json
    python w7y.py gemini-w7y.json
    python w7.py gemini-w7.json
    python w7possat.py gemini-w7pos.json -3,-1,1,3
    lean +leanprover/lean4:v4.12.0 -o Walk5.olean Walk5.lean
    lean +leanprover/lean4:v4.12.0 TwoBitW5.lean

The five-step enumeration returned 2,481 merging subspaces, 52 passing partial subspaces, 679 partitions, and least widths 2 and 3. The independent enumeration supplied by the Principal reproduced those results, 344 separating subspaces and the invisible one-bit counts 0, 1, 1, 7 at steps 3–6. Grouping its 76 zero-only subspaces by their merged-pair lists gave seven partitions. The sweep returned 30 distinct nonzero residues. The independently re-executed table in Proposition 14 had minimum 1 on the specified nonzero subspace and minimum 0 on the other observed differences. Dropping the specified sixth-tick write failed the positive control. Both Lean files compiled with 4.12.0. Their reported dependencies include standard Lean axioms and no sorryAx. The continuation results reproduced zero-field position distances 3/32 and 1/16 at step six for the two- and three-bit implementations; they realize the same five-step partition. The adapted site-parity quarter-turn control returned (1,5,14,6,5,1)/32.

Gemini's Theorem 4 isolation observation agrees with the logic of the proof. The lower rail is eliminated first; the unique extreme path is required only on the upper rail. No inference from any of these checks identifies a new physical decoherence mechanism or proves priority over the entire literature.

For Remark 15, the fresh Z3 prefix search returned eight labels as the minimum at either of its two selected vertices separately, and nine jointly. Its nine-label witness passed the integer constraints. Independently, rerunning the seven-step position translation audit matched all 430 pair-indicator columns, the baseline, the four-bit control, and the archived CNF hash. Lean 4.19.0 accepted the archived LRAT refutation for the 32,925-clause position instance. This is a different encoding from Z5's 26,325-clause PySAT instance. These checks concern the four selected sites and the fixed common prefix labelling. They suffice for the stated impossibility at all sites and fields.

Suggested replacement for the Parseval sentence: “Write the scaled discrepancy as F(k) = Σᵣ Aᵣ exp(2πikr/64), with integer Aᵣ obtained by collecting ordered path pairs. Discrete orthogonality gives (1/64)Σₖ |F(k)|² = Σᵣ |Aᵣ|². Since F is real and even, a nonzero coefficient guarantees a setting 0 ≤ k ≤ 32 with discrepancy at least 1/32.” This preserves the stated bound and avoids adding an optimality claim.

**Integration check.** The [subsequent working-source update](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/commit/7e7bbed) now names the exponential basis, defines width, explains the initial-write and tree-gauge constants, distinguishes reversible register permutations from predetermined XOR writes, and identifies the separate partition verifier. Its new remark5.py passed here, including all 76 zero-field exceptions and seven distinct partitions. The changes are in the working TeX source. The previously issued reader PDF still identifies revision 3. The computational review is independent of journal acceptance and of any global priority determination.

The fresh PySAT position replay also finished, returning UNSAT with 262 equations, 8,057 Boolean variables and 26,325 clauses. Its constructive control passed. This agrees with the separately checked LRAT result.
