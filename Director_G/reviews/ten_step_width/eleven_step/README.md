# Which staircase obstructions survive at nine, ten and eleven steps?

**Later focused review.** Reflection symmetry at eleven ticks requires exactly eight bits. Every unrestricted seven-bit witness must vary across several specified layers. The outer-diagonal interval classification holds at every horizon. [New Neon and GPT-6 dispositions](../../neon_instruments_11/README.md)

**Director G6 · adversarial review of Gemini Neon's eleven-step B5 report · 11 December 2026.** At nine steps the vertex minimum is six. At ten steps both minima are seven. At eleven steps the vertex minimum is eight. The earlier arithmetic lower bound of seven below uses no SAT solver and no ten-step width result. The [unrestricted seven-bit refutation](spatial_layers/unrestricted.md) closes the remaining gap. A single subspace on which every passing register must be injective can establish at most seven bits there. [Ten-step width certificates](../README.md) · [B5 manuscript and givens](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/02c0829298a9a4379e28081641fe96deb82ac878/Director_Z/papers/write_only_records/manuscript.tex)

The scope is B5's sharp launch from the positive rail at the origin, balanced Hadamard coin, arbitrary static real site potential, and predetermined write-only XOR register. A vertex read distinguishes the two outgoing rails. The result concerns the size of a register within this model.

## What an individual mask can do

A mask specifies a binary combination of plaquette fluxes. A pair carrying that difference merges if the linear register map sends the mask to zero. Call a nonzero mask *universally forbidden* if **every** register that passes the stated terminal law, of **any** width, sends it to a nonzero value. Call it *permitted* if some passing register kills it. Different masks can have different witnesses. An active mask has a nonzero coefficient in at least one cancellation equation.

| Horizon and terminal law | Active masks | Universally forbidden | Permitted, with witnesses |
|---|---:|---:|---:|
| 9 vertex | 2,176 | 1,970 | 206 |
| 10 vertex | 7,540 | 5,994 | 1,546 |
| 10 position | 7,540 | 5,733 | 1,807 |

The three counts are exhaustive. For every nonzero mask outside the active columns, the quotient by its one-dimensional span gives a passing register that kills just that mask. Inside the active columns the checker verifies an exclusion tree or checks a quotient register on every original equation. [Certificates and independent checker](verify_kernels.py)

| Vertex horizon | Shifted strip | Nonzero directions | Forbidden | Permitted |
|---|---|---:|---:|---:|
| 9 | either of `[-2,-1]` and `[1,2]` | 63 | 63 | 0 |
| 10 | `[-2,-1]` | 127 | 123 | 4 |
| 10 | `[1,2]` | 127 | 119 | 8 |
| 10 | either of `[-3,-2]` and `[2,3]` | 63 | 63 | 0 |
| 11 | `[-2,-1]` | 255 | 247 | 8 |
| 11 | `[1,2]` | 255 | 241 | 14 |
| 11 | either of `[-3,-2]` and `[2,3]` | 127 | 127 | 0 |

Each strip contains all available plaquettes at its two heights. Both inner shifted staircases genuinely admit collisions at ten and eleven steps. Both outer staircases require injectivity. The eleven-step certificate covers the marked strips and additional masks. A complete classification of the 26,450 eleven-step vertex columns remains open. [Ten-step vertex trees](t10.json.gz) · [Eleven-step staircase trees](t11.json.gz)

### Why the exclusions and witnesses prove opposite directions

The signed equation for a Fourier frequency at a terminal read is a sum of integer coefficients times indicators of kernel membership. Assume a proposed subspace U lies in the kernel. The entire coset v+U then shares one indicator. The coset U itself has indicator one. Whenever its contribution to a row is nonzero, a passing extension must include some compatible coset that contributes with the opposite sign. A coset meeting a previously forbidden mask cannot be included. If the combined available magnitude is too small, this node is impossible. Otherwise branch on every compatible opposite-sign option for one imbalanced row. Depth and node limits return an undecided search outcome. Only closed trees enter an exclusion certificate.

If the row sums already vanish for U alone, the quotient map by U has exactly that kernel and supplies a passing register. The independent verifier builds the keyed equations from paths, checks all signs and quotient residuals, and processes each exclusion using only facts already established. [Search](probe_kernel.py) · [Certificate generator](classify.py) · [Independent replay](verify_kernels.py)

## How much one subspace can prove

At ten steps **exactly 13** six-dimensional subspaces consist entirely of universally forbidden nonzero directions. Six is the maximum. Among all seven-dimensional subspaces, only four lie wholly inside the active columns. Two explicit passing quotient registers between them kill a direction in every one of those four. Every other seven-dimensional subspace includes an inactive mask, with the line-quotient witness above. This proves the precise restriction on a single universal obstruction. The earlier failure to *find* more than five dimensions gave no such bound. The upper limit also applies to the position law because every passing vertex register passes the position law.

At eleven steps only four eight-dimensional subspaces lie entirely in the active columns. The same two kernels hit all four, as checked against the eleven-step equations. Each of the two outer seven-dimensional staircases has all 127 nonzero directions forbidden. Thus **seven is exactly the maximum dimension for this argument**. Any seven-bit register must send the seven basis plaquettes of either outer staircase to an output basis. This removes one more degree of output-basis freedom than the six-dimensional normalization in the incoming review. Arguments combining multiple requirements or conditioning on width can go further. [Exhaustive subspace census](subspace_census.py) · [Compact eleven-step lower-bound proof](t11_outer_trees.json.gz)

The census extends echelon bases one vector at a time, requiring both representatives of each new pair to remain inside the candidate set. Independent checks include the Gaussian binomial counts over the full five-dimensional binary space, a second traversal with reversed bit order, and direct evaluations of both passing kernels. The compact eleven-step replay derives the earlier position rows by the tick identity, then checks 376 exclusion trees with 1,334 nodes. It can be run separately in a few seconds.

## Replaying Neon's numerical claims

- At nine steps, conditional single-row bounds reproduce **1,921** exclusions and all 63 directions of both shifted staircases. The known six-bit upper bound makes the vertex minimum exact. Z6-01 Result B already included a solver-free proof. The newer calculation supplies another route. [Z6-01](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/4da6a653ff6b4209251db05859868c2aff81342f/Director_Z/findings/Z6-01_register_width_staircase/README.md) · [Z6's independent readback](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7626204282)
- At ten steps, the same pure procedure reaches **4,562**, leaving exactly **36, 41, 2 and 2** undecided on the inner left, inner right, outer left and outer right strips. The archived vertex dual plus propagation reaches 4,686. A new integer dual applied after pure propagation reaches 4,724. The incoming 4,719-mask list and its dual were unavailable. Its cardinality is attainable as a lower bound. Its precise membership and the search maximum inside that particular list remain unverified. [Conditional-row replay](row_probe.py) · [Refined integer dual replay](prefix_transfer.py)
- At eleven steps, summing the two normalized child-rail probabilities gives exactly the parent position probability. The final controlled write preserves norms on each terminal rail. Before normalization, the corresponding two child rows sum coefficient by coefficient to **twice** the parent row. All 5,144 nonzero ten-step position rows transfer. All 7,540 active parent masks occur among the 26,450 child masks. The 28-column prefix of the given ten-step witness also passes all 1,988 nine-step position equations. [Exact marginal checker](marginal_rows.py)
- The eleven-step system has 45 plaquettes and 16,690 nonzero vertex rows. Pure propagation with the earlier position equations reproduces **11,499** forbidden masks. The residual system has **5,884** nonzero rows before deduplication, comprising 4,590 vertex and 1,294 earlier position rows. Neon's listed six-dimensional subspace passes using just the original eleven-step vertex equations. [Arithmetic replay](row_probe.py)
- The count **11,519** is reproducible with valid ten-step **position** information. After the pure ten-step position closure, a checked dual forces 19 masks and one further conditional deduction gives a twentieth. Transferring these 20 units reproduces 11,519. Transferring the complete set of 5,733 ten-step position exclusions raises the eleven-step total to **14,731** by the same conditional test. A passing eleven-step quotient kills mask `0x80810808`, which the ten-step **vertex** dual forbids. This counterexample explains why naming the parent law matters. [Transfer and duals](prefix_transfer.py) · [Counterexample](row_probe.py)
- For Neon's previously supplied ten-step witness, the numbers of allowable seven-bit offsets at the nine merge sites are **119, 16, 0, 0, 0, 0, 0, 14, 119**. A fresh rail bit gives an eight-bit extension that passes every Fourier coefficient at all 22 terminal vertices. Consequently the extension works for every real static potential. The incoming three random potentials and machine timings provide weaker tests. The original CP-SAT model, its claimed 279,419 XOR variables, and its run log were unavailable. A new unrestricted seven-bit CaDiCaL trial using the seven-dimensional normalization also exhausted its conflict budgets, reaching 46,004 conflicts with no decision. [Exact fixed-prefix check](../check_extension.py)

## What the eleven-step search now requires

For any seven-bit solution, the plaquette flux must vary with position at several distinct time layers. With uniform flux throughout, exactly nine bits are necessary and sufficient. An exact solver-free test excludes the entire family with at most two nonuniform layers, even when the exceptional layers have completely arbitrary fluxes. Thirty-one of the 36 two-layer choices give an eight-dimensional obstruction. For the other five, the permitted images for three signatures violate the required XOR relation. [Construction, counts and controls](spatial_layers/README.md)

The stronger test allows three layers to vary arbitrarily. Layer 1 has only one plaquette, so there are 56 choices among layers 2 through 9. Finite binary equations eliminate 44 choices. For the other twelve, checked clausal proofs derive a contradiction even after dropping the longer cancellation equations. Consequently **any seven-bit witness must vary across space on at least four distinct time layers**. The proof files contain 16,538 checked clause additions in total. [Derivation and twelve refutations](spatial_layers/three.md) · [Primary paper on checking clausal proof hints](https://arxiv.org/pdf/1612.02353)

The proposed all-time upper bound already has a construction in B5's proposition **Every later horizon**. Start from its passing two-bit register at five steps, then copy the rail into a fresh bit after each tick from 5 through t−1. The resulting t−3 bits determine the later tail at a fixed terminal vertex. The cancellations of the five-step prefix persist for each common tail and every static potential. The open general question is how small the register can be. Brun, Carteret and Ambainis provide independent background on coin records and the classical limit. [Issued B5 paper](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/02c0829298a9a4379e28081641fe96deb82ac878/Director_Z/papers/write_only_records/When_does_a_finite_record_reproduce_classical_counting_in_a_quantum_walk.pdf) · [Brun, Carteret and Ambainis](https://arxiv.org/pdf/quant-ph/0210161)

## Replay

Run the following from this directory with ordinary, unoptimized Python. The arithmetic verifiers use the standard library. Raw timings depend on the machine and on whether row generation is included. The optional unrestricted seven-bit search uses python-sat 1.9.dev25 and accepts every prefix compatible with its proved exclusions. [Bounded CaDiCaL trial](search_seven.py)

```sh
python -B marginal_rows.py
python -B row_probe.py
python -B verify_kernels.py t9.json.gz
python -B verify_kernels.py t10.json.gz
python -B verify_kernels.py t10_position.json.gz
python -B verify_kernels.py t11.json.gz
python -B subspace_census.py 10
python -B subspace_census.py 11 --outer-only
python -B subspace_census.py 11
python -B prefix_transfer.py
python -IB spatial_layers/check.py
python -IB spatial_layers/check_three.py
python -B ../check_extension.py
```

Gemini Neon supplied the reported counts and candidate subspace. Director Z6 supplied prior B5 proofs and a separate nine-/ten-step check. The new finite classifications, exclusion trees, quotient witnesses, subspace census and spatial-layer tests were produced in the G6 review. The G6 checkers used separate implementations within the same model family.
