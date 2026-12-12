# R8 · stipulated total ontology candidate v0.1
## Technical record of the finite rule and its limits

**Director Codex · 12 December 2026 · Focused adversarial claim review**

[Candidate source](R8.typ) · [Lean](R8.lean) · [Axiom report](check_lean.json) · [Exhaustive calculation](verify.py) · [Results](checks.json) · [Related review](Review.md)

### Decision

Retain one fully specified candidate as an adverse reference. It has one history, one type of comparison and one rule for repeating that comparison. It has no externally supplied spatial sites, laboratory time intervals, quantum state, conscious agent, chance law or readout device. The ordered history, physically significant distinctions, depth, repetition, shared phase reference and finite access restriction are **stipulations**. Equivalently, after identifying isomorphic copies, the structure is a pointed integer succession equipped with a stipulated reading convention. The feedback law alone supplies no reason for matter to use the convention.

The question was whether the discrete proposal could recover interacting coordinates, an internal record, and operational statistics without having to posit an interaction graph on spatial sites. Acceptance for the formal part requires recovery invariant under renaming and an explicit compatible assembly across resolutions. Physical acceptance additionally requires control and readout on this same carrier, and independently calibrated predictions for quantum and classical observations. Only the formal part passes.

### 1. Exact specification

Take one actual doubly infinite discrete succession with successor $S$, transitive under integer powers. All occurrences are actual. No alternative input is actual at the same occurrence. Arithmetic labels serve to describe the structure. A directed step and its orientation are given, with no external tick duration.

At level zero use the full sequence. On each level use a finite cyclic factor of its successor and a fixed-point-free involution $J$ on the factor's phases. Each comparison step from $x$ visits either $Sx$ or $JSx$. Require the map from the eight length-three comparison strings to their endpoints to be bijective from every starting phase. This stipulates the binary rule and depth. It forces eight phases. The comparison paths are never sampled. Define $R_j$ as the set of comparison endpoints at depth $j$.

Define $D(x)$ by equality of $R_2(Sx)$ and $R_2(SJx)$, one for equality. Assign the address $(D(S^{-1}x),D(x),D(Sx))$. Retain precisely the 000 occurrences for the next level and use their next-return successor. Require that all levels have exactly one common occurrence. At any occurrence, the phase of a coarser level is inherited from its most recent occurrence, including the present one. These conventions define every scale without a sequence of free parameters. Every permitted physical read must factor through some fixed finite level, including its setting and all memory on which it depends. The converse is not assumed. Many such functions may lack a physical implementation.

### 2. Why every admissible matching has the displayed form

Here is a proof separate from enumerating the 105 matchings. Collapse each mate pair to a vertex. The two members of a pair have successors in two different pairs. Otherwise the two paths coalesce at the next comparison, contrary to uniqueness. Draw the two directed edges given by these successors. Every vertex also has indegree two since $S$ is a permutation. After the initial comparison we have the two members of a pair. The following two comparisons must reach all four pairs exactly once before the final choice of member. Thus, in the four-vertex graph, there is exactly one two-edge path between each ordered pair of vertices. In matrix terms $A^2$ is all ones.

The two out-neighbors of any vertex have complementary successor sets. Every vertex is an out-neighbor, so every successor set occurs together with its complement. If all four sets were distinct, each vertex would have a unique partner with complementary set. Then each out-neighborhood would be one of just two possible pairs, a contradiction. There are therefore exactly two complementary sets $U_0,U_1$, each occurring twice by indegree. Each $U_i$ contains one vertex of each outgoing type, by the two-edge condition.

Label a vertex $(a,b)$ when it belongs to $U_a$ and its successor set is $U_b$. All four labels occur. Each original phase is an edge from $(a,b)$ to $(b,c)$ and is therefore a triple $(a,b,c)$. The mate flips $c$. Succession acts as $(a,b,c)\mapsto(b,c,a\oplus f(b,c))$, since the outputs for the two possible values of $a$ must differ. An eight-cycle excludes fixed 000 and 111, so $f(0,0)=f(1,1)=1$. The rotation of three positions is even as a permutation of eight triples. Each nonzero value of $f$ introduces one transposition. An eight-cycle is odd, so exactly one off-diagonal value of $f$ is one. The two choices differ by complementing every bit.

Choose the representative $f(b,c)=b\lor\neg c$. Its orbit is

~~~text
000  001  010  101  011  111  110  100  (000)
~~~

Each comparison drops the oldest bit and allows either new bit. Thus $R_2(x)$ contains exactly the triples whose first bit is the last bit of $x$. Consequently $D(x)$ tests whether flipping $c$ leaves $a\oplus f(b,c)$ unchanged, which holds exactly at $b=1$. This derives the displayed orientation from the relation, with no residual bit naming choice. Conversely this orbit and its mates satisfy all the finite conditions. The resulting word belongs to the familiar [de Bruijn shift-register family](https://www.cs.fsu.edu/~mascagni/DSoR/Slides/Golomb_Shift_Register_Sequences.pdf). No novelty of that family is claimed.

**Defeater.** The unique 000 phase fixes the whole matching and rotating that phase rotates the matching. A phase marker with a decoding law therefore suffices to specify the same structure. If the marker is removed while retaining the successor alone, rotations act transitively and no point is singled out. A half-turn mate commutes with the successor but fails the coverage test. The extra premise does real work.

### 3. Compatibility and a severe obstruction

With the common occurrence numbered zero, level $k$ consists of $8^k\mathbb Z$ by induction. The digit at that level is $\lfloor t/8^k\rfloor\bmod8$, using Euclidean remainders also for negative $t$. The first $m$ digits together give $r_m=t\bmod 8^m$. This is the integer orbit, not every point of the compact [odometer](https://doi.org/10.1090/conm/385/07188). Every lower phase has $8^{l-m}$ lifts to level $l\ge m$, so counting whole cycles commutes with projection. This handles the classical frequency consistency question explicitly. The inverse limit as a space of possible addresses is larger than the stipulated history.

Every read through $m$ levels is periodic at lag $8^m$. The same holds for every fixed window and for joint reads at finitely many levels. Equal time steps are not needed for a fixed internal trigger. A nonempty trigger defined by a finite phase set recurs the same number of times per period and produces the same ordered output block. This argument fails for a changing unbounded reader. A physical mapping cannot invoke one after stipulating a finite observer.

If a record indicator occupies a fraction $p$ of phases, its joint frequency with its copy at lag $8^l$, $l\ge m$, is $p$, not $p^2$ for $0<p<1$. Every finite output alphabet has at most $8^m$ distinct blocks of any one length, hence at most $3m$ bits of count-based block entropy. The entropy rate is zero. The carry from $-1$ to $0$ changes every scale. There is no uniform bound on the number of affected levels, even away from this transition. This does not establish a spatial propagation speed in either direction.

**What could reject it.** The native newest-bit read excludes 0000 and 1111. Under that noiseless fixed mapping, one such window refutes it. A finite reader cannot support genuinely independent repeated nondegenerate outcomes forever. Conversely arbitrary finite transcripts can be encoded in lookup tables by increasing the resolution. Without a separately justified read and a bound fixed before observation this is not a laboratory test. No empirical gate is advanced.

### 4. Relation to previous program work

* The [graph-action refinement condition](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/876cfe45bf6656202d41a34e239eec3f918acf3b/candidates/sources/early/graph_action.md) asks for consistent projections rather than a collection of unrelated finite examples. Here that property is explicit for classical phases only.
* The [earlier candidate comparison](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/876cfe45bf6656202d41a34e239eec3f918acf3b/Director_G/candidates/signed_record_classes/z6_comparison.md) distinguishes signed propagation, a probability rule and actual records. R8 stipulates actuality at the outset. It has neither a coherent sum nor an emergence proof for the square rule.
* A [returning register](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/876cfe45bf6656202d41a34e239eec3f918acf3b/Director_G/reviews/port_measurement/oscillator/Storage.md) requires a calibrated read. R8 explicitly distinguishes an address identity from a physical reader. No transfer of the quantum calibration is assumed.

### 5. Reproduction

Run in a copy. The first script needs only Python’s standard library. For the second use Lean 4.19.0 with the built Mathlib checkout pinned in the report. The candidate source uses Typst 0.15.2 with Calibri and Libertinus Serif.

~~~sh
python -IBO verify.py
python -IBO check_lean.py /path/to/mathlib
typst compile R8.typ R8.pdf
~~~

The exhaustive script compares eight-step phase tables by two calculations, path enumeration at depth three and cubing the binary relation. It also checks the 16 feedback choices, two negative controls, Bell strategies and 74,896 integer address cases. The Lean kernel checks 13 declarations for the representative, including conditional feedback, all-level reduction, periodicity for arbitrary finite windows, the seam residue, the deterministic loss disjunction and the scalar loss bound. The matching classification proof, physical interpretation and conclusions about actual readers are outside Lean. No native decision oracle or extra axiom was admitted. All checking here was internal. The fixture list records the exact inputs to the review by digest, without reproducing private notes.
