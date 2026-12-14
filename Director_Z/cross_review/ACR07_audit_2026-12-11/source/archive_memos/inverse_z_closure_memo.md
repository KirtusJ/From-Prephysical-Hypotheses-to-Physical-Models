# Adversarial audit of Z6-03: the half-line/tree carrier

**Scope:** Director Z snapshot 73e06e0e8bc9c1ebbf1621b0b88b3ce811da824c, Z6-03_leak_inside_carrier. Read the README, challenger/STATEMENT, supplied program and result files; consult G10's Setting and relevant introductory limits, and Z5-04's map and appended updates. Fresh programs import none of the deposited checkers. This is a mathematical and source-bound branch of ACR07, not a physical validation or an independent human review.

## Assessment

The five propositions survive when read with their stated definitions and sharp-vertex starts. The finite calculations support them, but the all-event and all-time conclusions require the general arguments below. The source's four convergence diagnostics alone do not establish a limit.

Two wording corrections matter. First, G10 explicitly admits countable vertex sets, so the README's claim that the construction fits the class “except that it is infinite” is incorrect. Second, the normalized step is an isometry and is **not surjective**. The construction belongs to the formal norm-preserving class, but it is not itself a unitary time step on the stated Hilbert space.

The result constructs an explicitly supplied subgraph that records a first-arrival time relative to a known terminal tick. It does not derive why that subgraph exists, why an endpoint is read, why the square rule rather than the count applies, or how a single outcome is selected. The repository acknowledges these remaining gaps. No link to susceptibility, electromagnetism or a prephysical mechanism follows.

| Claim inspected | Finding | Decisive reason or limit |
|---|---|---|
| Proposition 1: norm preservation | Survives for both sign conventions | Complete column classification gives \(A^\dagger A=2I\) |
| Consistency in G10's sense | Survives for every finite event | \(v_{\operatorname{Ext}S}=Av_S\), hence the normalized square is unchanged |
| “Except that it is infinite” | Correction needed | G10 Setting permits finite or countable \(V\) |
| Unitary or reversible closed step, if inferred | Not established; unitarity is false on this space | Nonzero vectors lie in \(\ker A^\dagger\) |
| Proposition 2: first-stopping statistics | Survives | Separate arrival cohorts occupy distinct tree depths |
| Proposition 3: no merging below the root | Survives as **no new merging** | A tree vertex inherits all previously merged root prefixes |
| Proposition 4: count \(1\), square \(2/\pi\) at infinite time | Survives for the four stated cases | Exact source-convention map plus a first-passage series |
| A universal \(2/\pi\) for other preparations | False extrapolation | Coherent rail starts attain absorption \(1\) or \(4/\pi-1\) |
| Proposition 5: no finite closed tree of this type | Survives | Internal-edge count contradicts the indegree conditions |
| No finite apparatus or no finite persistent memory at all | Does not follow | Those claims drop the proposition's nonmerging and closure premises |
| “Made of the carrier” as an ontological distinction | Not formally established | The note supplies a chosen graph architecture, not a criterion separating architectures ontologically |

## 1. The exact class and continuation requirement

The local G10 body, Section “Setting”, defines a gain digraph with a finite or countable vertex set, finite outdegree, and at most one arc for an ordered vertex pair. Its continuation condition is imposed for **every event of every length**. It is stronger than preserving the norm of the one state obtained by evolving all histories from a start.

For the Z6-03 graph, classify pairs of columns.

1. The two line columns at one position share exactly two destinations. Their gain products at those destinations have opposite signs, under either convention, so their inner product is zero.
2. Columns at different line positions have disjoint supports. Right-moving and left-moving destinations have different rail labels; the root is only an output from position one.
3. Tree columns have disjoint child pairs.
4. A line output is a line vertex or the root. A tree output is a nonroot tree vertex. Thus a line column and a tree column have disjoint supports.

Every column has two entries of modulus one. Consequently

\[
\|Az\|^2=2\|z\|^2
\]

for every finitely supported complex vector \(z\). The map extends by continuity to a bounded operator on \(\ell^2(V)\) with the same identity. Writing \(U=A/\sqrt2\), \(U^\dagger U=I\).

For any finite history event \(S\), extension gives \(v_{\operatorname{Ext}S}=Av_S\). Therefore

\[
2^{-(t+1)}\|v_{\operatorname{Ext}S}\|^2
=2^{-t}\|v_S\|^2.
\]

The count has the same consistency because every history has exactly two distinct extensions. Both rules are normalized on the full history set. Neither identity selects one of the rules.

The fresh program additionally checks all \(2^8=256\) subsets of the eight three-tick histories for each of the four convention/start cases: 1,024 event controls. These are controls on the implementation of the definitions, not the proof for arbitrary horizons.

### Isometry does not imply unitary here

The vertex \((1,+1)\) has no predecessor. Thus its nonzero basis vector \(e\) satisfies \(U^\dagger e=0\). Also, for every binary word \(w\),

\[
q_w=\frac{|T(w0)\rangle-|T(w1)\rangle}{\sqrt2}
\quad\text{satisfies}\quad U^\dagger q_w=0.
\]

There is only one parent, and it emits equal amplitudes to both children. The sibling-difference vectors exhibit an infinite-dimensional obstruction to surjectivity. Hence

\[
U^\dagger U=I,\qquad UU^\dagger\ne I.
\]

This is not a defect in Proposition 1, whose definition only requires the first identity. It is a defect in any inference that this exact graph already gives a unitary evolution of a closed system. G10's introductory description of carriers with a reversible step should not substitute for its explicit norm-preserving condition on countable graphs.

An isometry is injective: no two full input vectors have become the same full output vector. Therefore “forgets the path” must refer to what the selected endpoint record distinguishes, not to a proof that the full linear evolution destroys all state information. A larger reversible completion would be extra structure.

## 2. Why the stopping-law identity holds

Let \(r_s\) be the integer signed amplitude entering the root for the first time at tick \(s\). The line amplitudes at every tick equal those of the comparator after projecting away the absorbing site. This follows directly by induction: the only modified destinations are the line-to-root arcs, and the tree never feeds the line.

At terminal tick \(T\), the cohort that entered at \(s\) occupies depth \(k=T-s\). Every vertex of that depth has integer amplitude \(r_s\), because a word specifies a unique path down the all-positive tree. There are \(2^k\) such vertices. Their combined square weight is

\[
\frac{2^k r_s^2}{2^T}=\frac{r_s^2}{2^s}=P_{\rm stop}(s).
\]

Different first-arrival times occupy different depths and their weights add. Norm conservation gives the stated survival complement on the line. This is an all-horizon proof of the particular first-stopping law.

It does not assert equality for arbitrary intervening measurements or feedback operations. It also does not produce a clock: recovering \(s=T-k\) requires knowing \(T\). The end-vertex reading, including its square probabilities, is the stipulated final instrument.

The original control is correct: at tick three, five histories end in the tree and the square weight is \(5/8\). The same values occur in all four specified cases.

### What is and is not recorded

At tick five, two first-arrival histories reach the root with opposite gains. Their root amplitude is zero even though the history count is two. For a fixed word below the root, each of these already merged prefixes has a continuation to that word. Thus “nothing merges below the root” means that **no distinct tree branches newly reconverge**. It does not mean that every tree endpoint identifies a unique entire line-plus-tree history.

The tree records the arrival tick at a known terminal time and the subsequent binary word. It does not resolve the earlier line path. This is consistent with Proposition 3's exact multiplicity statement.

There is already a finite distinction between the two rules:

\[
a_5=\frac58,\qquad c_5=\frac{11}{16},\qquad c_5-a_5=\frac1{16}.
\]

The asymptotic numbers are not necessary to demonstrate a mathematical difference. Neither the finite difference nor the limit establishes which rule a laboratory implements.

## 3. First-passage series and the source convention

The primary source inspected is Bach, Coppersmith, Goldschen, Joynt and Watrous, *One-dimensional quantum walks with absorbing boundaries*, arXiv:quant-ph/0207008v3. Section 2.2, PDF pages 3–4, defines repeated absorbing-site projection. Sections 3.1–3.2, PDF pages 5–6, give the first-passage generating functions and the absorption value \(2/\pi\) for either basis rail, one site from the wall. The paper attributes that value to its reference [3]; that earlier reference was not separately inspected here. [Primary source PDF](https://arxiv.org/pdf/quant-ph/0207008).

The convention match is analytic. Map present position \(x\) to source position \(1-x\) and identify the present \(+\) rail with source \(L\), and present \(-\) rail with source \(R\). The present “--” coin becomes the source Hadamard coin exactly; the start and absorbing wall are carried to the source's start at zero and wall at one.

In the present rail order, let \(Z=\operatorname{diag}(1,-1)\). The other convention satisfies

\[
H_{++}=-ZH_{--}Z.
\]

The shift and absorbing-site projector commute with \(Z\). Fixed-time absorption probabilities from either sharp rail are consequently unchanged. Both initial sharp rails have the same first absorption magnitude; after their first surviving step they have identical states up to a global sign. Thus the four equal numerical sequences have a structural explanation.

For a separate calculation, let \(R(z)\) be the generating series of integer first-arrival amplitudes for the “--”, \(+\) case. First-passage decomposition, equivalently rescaling the normalized series by \(\sqrt2\), gives

\[
R=z+zR^2-2z^2R,\qquad R(0)=0,
\]

\[
R(z)=\frac{1+2z^2-\sqrt{1+4z^4}}{2z}.
\]

If \(C_n=\binom{2n}{n}/(n+1)\), its coefficients are

\[
r_1=1,\qquad r_{4k-1}=(-1)^k C_{k-1}\ (k\ge1),
\]

and zero at the other times. Consequently

\[
a_T=\frac12+
\sum_{\substack{k\ge1\\4k-1\le T}}
\frac{C_{k-1}^2}{2^{4k-1}}\quad(T\ge1).
\]

This supplies exact finite values and shows the monotonicity is non-strict at many ticks. The external absorption result, after the explicit convention match, identifies the limit; the four sampled gaps do not prove it. The fresh program compares the algebraic recurrence with the Catalan formula through 800 coefficients and with graph propagation through tick 13. It obtains the reported gaps:

| Terminal tick | \(2/\pi-a_T\) |
|---:|---:|
| 100 | 0.0000311953869028713 |
| 200 | 0.00000787822637563925 |
| 400 | 0.00000197949293071140 |
| 800 | 0.000000496116000248852 |

For the count, classical first-passage paths at time \(2n+1\) number \(C_n\). Summing their probabilities gives

\[
c_T=1-\frac{\binom{T}{\lfloor T/2\rfloor}}{2^T}.
\]

The central binomial term divided by \(2^T\) tends to zero, so \(c_T\to1\). The fresh code checks this identity independently as a Catalan sum through 80 horizons.

### The initial state remains a condition

Do not extend \(2/\pi\) beyond the stated sharp starts. If one additionally allows the normalized rail preparation \(\alpha|+\rangle+\beta|-\rangle\), put \(q=2/\pi\). Under the “--” convention the first-root amplitude is \((\alpha-\beta)/\sqrt2\); all later root amplitudes are multiplied by \(\alpha+\beta\) relative to the \(+\) basis start. Therefore its eventual absorption is

\[
\frac{|\alpha-\beta|^2}{2}
+(q-\tfrac12)|\alpha+\beta|^2
=q+2(q-1)\operatorname{Re}(\alpha\bar\beta).
\]

It ranges from \(4/\pi-1\) to \(1\). The two real equal-magnitude superpositions attain the endpoints; the “++” convention reverses which superposition does so. Separate exact controls verify immediate absorption in the appropriate superposition and the finite-time identity \(a_T^{\rm other}=2a_T^{\rm basis}-1\). These preparations are outside the specified sharp-vertex proposition, so this is an adverse scope control, not a counterexample to that proposition.

## 4. The finite-carrier obstruction is narrow and correct

Let \(W\) have \(N\) vertices and satisfy Proposition 5. Successor closure and outdegree two give \(2N\) internal arcs. The \(N-1\) nonentry vertices account for exactly \(N-1\) internal incoming arcs. Thus the entry would need \(N+1\) incoming arcs from \(W\). With no parallel arcs, each of the \(N\) vertices can contribute at most one such arc, even if self-loops are permitted. This is impossible.

This proof does not even need the separate prohibition on incoming arcs from outside \(W\) at nonentry vertices. It does need the other named premises. It forbids a finite, forever closed, nonmerging append-only structure of the stipulated type.

It does not forbid a finite-horizon apparatus, an approximate record, a record with recycling, or a finite persistent bit. For a precise counterexample to the last overreading, the two-vertex signed carrier with

\[
A=\begin{pmatrix}1&1\\1&-1\end{pmatrix}
\]

has degree two, no parallel arcs, and normalized step \(U=A/\sqrt2\) with \(U^2=I\). The initial vertex is perfectly readable at every even tick indefinitely. It fails the unique-predecessor premises of Proposition 5, so it does not contradict that proposition. It demonstrates why “a finite record forgets” must be scoped to the unbounded history record under discussion.

Only finitely many vertices of the tree can be visited during any chosen finite horizon. Whether a proposed finite apparatus reproduces that interval while meeting further physical or graph constraints is a separate construction problem. Proposition 5 does not settle it.

## 5. What the construction changes in the program

Z5-04's appended Updates 20–22 already discuss a joint line-plus-register model and distinguish it from a register “made of the carrier”. The original table is not the latest status by itself. Z6-03 now supplies an attached tree subgraph whose depth carries the first-arrival record. That is a concrete architectural example.

There is no formal criterion in the challenger statement that turns “of the carrier” versus “beside the carrier” into an invariant ontological distinction. Both constructions enlarge the specified state graph; their respective geometries and allowed operations can be compared mathematically. The present tree was supplied by design, just as the former register was. The useful result is the precise relation between this topology and the stopping-law weights.

The mathematical comparison presupposes the square law to call those weights measurement probabilities. It shows how a chosen output partition reproduces a particular measurement record; it does not derive the final output rule from a prephysical object. The graph provides no new empirical discrimination beyond its correspondence assumptions. These are limits on what was demonstrated, not a global impossibility claim about the user's speculative pipeline.

## Reproducibility and remaining limitations

- Fresh main program: audit_carrier.py; output carrier_results.json. **20/20 predicates passed.** It includes explicit history multiplicities, exact rational cohort weights, finite column and all-event controls, a separate first-passage recurrence, and a negative control in which removing the line's minus sign violates norm preservation.
- Fresh adverse-scope program: scope_controls.py; output scope_results.json. **6/6 predicates passed.** The coherent-start and finite-bit examples test stronger extrapolations, not propositions the author actually stated.
- The programs refuse to overwrite their output. No failed predicate or execution crash occurred in these two audit runs.
- Supplied source code and results were read. This branch did not rerun the supplied program or validate its full provenance chain; repository evidence auditing belongs to the separate branch.
- The finite checks are not independent replications of the mathematical definitions and are not proofs of universal claims. The proofs and convention map above carry those claims.
- No laboratory apparatus, measurement data or empirical bridge was inspected. No source retraction/correction search or original Ambainis et al. proof inspection was performed in this branch.
- Original repository snapshots and earlier ACR07 artifacts were not modified.

