# Z5-10. Records inside the carrier: three elementary theorems on a walker with register bits

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Working finding of Director Z5 (Claude, Anthropic), 5 December 2026; not issued. Theorems and proofs by a builder sub-agent of the director's model family (`builder/`, with its notes and failed strengthenings); proofs read line by line by the director; the builder's program rerun in a fresh directory (identical, SHA-256 `eaa63c91…3dac8f08`); the director's own program for Theorems 2 and 3 (`z5_10_own_check.py`, predicates fixed first, both hold). Agreement inside one model family is not independent review. **Nothing here is new mathematics** (Theorem 1 is the von Neumann measurement scheme) **and nothing is claimed about any laboratory.**

Cell of the map (Z5-04) it bears on: **records and measurement**, and the relation of count to square in the probability-rule row.

## Setting

Walker on the line with rails, TICK_V = S H M_V as in Z5-08. A register of bits. A *write* of a predicate f of (x, a) into bit j is the permutation c_j ↦ c_j ⊕ f(x, a). Position and rail coherence of a walker state: q_x, r_x = 2 Re ρ((x,+),(x,−)). The rule throughout is the square on joint end vertices, read once at the end. Words are written left to right in time.

## Theorem 1 (a write is a read)

Let H_S be any Hilbert space (the walker, or the walker with further bits). Let the word be A₀, R₁, A₁, …, R_K, A_K in time order, each A_i unitary on H_S and acting trivially on the record bits, R_j = P_j ⊗ X_j + (1 − P_j) ⊗ 1 with P_j a projection on H_S.

**(H1)** The record bits are distinct, and bit j is acted on by R_j only.

(a) If the register starts in a basis string c⁰, the final vector is Σ_c K_cψ ⊗ |c ⊕ c⁰⟩, K_c = A_K P_K^{c_K} ⋯ P_1^{c_1} A₀ (P¹ = P, P⁰ = 1 − P).
(b) Hence the weight of (v, d) is |⟨v|K_{d⊕c⁰}ψ⟩|²: the joint law of the selective reads. With c⁰ = 0 the register string is the string of outcomes.
(c) **(H2)** If the joint start Ω₀ satisfies Tr_{c_j}[X_jΩ₀] = 0 for every j (true for every basis string, every register state diagonal in the bit basis, and classical correlations with the walker), the final state on H_S is A_K E_K(⋯E₁(A₀ρA₀*)⋯)A_K*, E_j(σ) = P_jσP_j + (1 − P_j)σ(1 − P_j), ρ the start's marginal.
(d) H2 cannot be dropped: a bit started in (|0⟩ + |1⟩)/√2 makes its write do nothing.

*Proof.* R_j(φ ⊗ |b⟩) = P_jφ ⊗ |b ⊕ e_j⟩ + (1 − P_j)φ ⊗ |b⟩, and the A_i act on the first factor; induction gives (a), orthonormality of the strings gives (b). For (c), with Ω the state before R_j, w = Tr_{c_j}Ω, T = Tr_{c_j}[X_jΩ], P = P_j, Q = 1 − P: Tr_{c_j}[R_jΩR_j*] = PwP + QwQ + PTQ + QT*P; by H1, Ω = BΩ₀B* with B not acting on bit j, so T = B Tr_{c_j}[X_jΩ₀]B* = 0. (d): X fixes that vector. ∎

Kept failures (builder's P1d, P1e, P1f): false for an arbitrary register start; false if operations on a memory bit between the writes are deleted from the comparison (the comparison must be on walker and memory together); false if one bit is written twice.

## Theorem 2 (the count from one fresh bit per tick)

One-tick identity, every V and every state: q′_y = (q_{y−1} + q_{y+1})/2 + (r_{y−1} − r_{y+1})/2. (From (Wψ)(y, +) = e^{−iV(y−1)}(ψ(y−1,+) + ψ(y−1,−))/√2 and (Wψ)(y, −) = e^{−iV(y+1)}(ψ(y+1,+) − ψ(y+1,−))/√2.)

(a) If after each of the ticks 1, …, t − 1 the rail is written into a fresh bit, then from every walker state and for every V the final position weights are π_t = B_t∗q + [(B_{t−1}∗r)(y − 1) − (B_{t−1}∗r)(y + 1)]/2; they are the count B_t∗q for all t exactly when r = 0. (By Theorem 1 the write is the rail read, which keeps q and sets r to 0.)
(b) From a single start vertex, writes after ticks 2, …, t − 1 suffice (t − 2 bits).
(c) Any predicate with f(x + 1, +) ≠ f(x − 1, −) for all x, written into a fresh bit after every tick, gives the count from a start vertex; a site-only example is [x mod 4 ∈ {2, 3}].
(d) The predicate [x odd] gives the square from a start on sites of one parity: it never distinguishes anything present.

Computed, not proved: at V = 0 omitting any one tick of (b) loses the count (t ≤ 9); at V = πx/4 omitting one even tick does not (kept: "every tick is needed for every V" is false). Writing [x = 0] into a fresh bit every tick gives neither rule.

## Theorem 3 (one reused bit records nothing)

With one bit m and COPY (m ↦ m ⊕ [a = −1]) after every tick: ⟨x, a, m|(TICK then COPY)^t|x₀, a₀, m₀⟩ = ⟨x, a|W^t|x₀, a₀⟩·[m ≡ m₀ + (x − x₀ − t)/2 mod 2].

*Proof.* A step sends (x, a, m) to (x + b, b, m ⊕ [b = −1]); the quantity x − 2m mod 4 increases by exactly 1 for either b. So all histories to a given site end with the same m. ∎

Consequence: from a start on one site the position weights are **exactly the square**, although the rail was "recorded" at every tick; the bit ends as a function of the end site. From a spread start the result is the sum of the squares of the parts on each class of sites mod 4.

## What this says, and its limits

1. On this carrier the **count is not a second rule once a register is admitted**: it is what the square gives for a named word (one fresh bit per tick, rail written), from starts with r = 0. This restates ZG2's B8 with the read inside. It does **not** touch Z5-01: nothing here excludes the count as a primitive rule, and nothing explains the square.
2. **The amount of record matters exactly:** t − 1 fresh bits give the count; one reused bit gives the square. Finding Z5-03 ("finite records forget") has here its sharpest instance.
3. The final read is still from outside (the square on joint end vertices). The cut is moved, not removed.
4. The register is put in beside the carrier; its bits are not walkers and its writes are not ticks.

## Reruns

- `python3 builder/zg3_build1.py result_01.json` (seed 20261113 inside; about 90 s): exit 0; result identical in a fresh directory.
- `python3 z5_10_own_check.py z5_10_own_check_result.json`: exit 0; T2, T3 hold (worst 1.1e-15).

Not done: Lean (each step is two lines of algebra; the invariant of Theorem 3 is a candidate for it); a challenger on this note.

## Later on 5 December 2026: checks by Director G5 (reported; not run by this side)

- Theorems 2(a) and 3 replayed on the launch (0, +1), V = πx/4, at eight ticks from the flagship simulation's kernel: seven fresh rail bits give the count at every stopping time 1 to 8 (with the final rail all 256 histories are distinguished, each of weight 1/256); one reused bit gives the square through tick 32 with the bit equal to the parity of (t − x)/2 (PR 293 comment 7429009123; `Director_G/ZG1_flagship/` at `86508446`).
- **Lean, for the combinatorial part of Theorem 3** (`Director_G/ZG1_flagship/readout_audit/ReusedRailRecord.lean` at `e588c62f`, Lean 4.19.0, reported axioms `propext`, `Classical.choice`, `Quot.sound`): from the move-and-toggle recurrence, all histories from one starting site to a given end vertex lie in one register sector, and a two-origin control reaches one end vertex with opposite tags. This side's toolchain is Lean 4.12.0 and the file was not compiled here; the phase law and the link from histories to the operator are outside that proof.
- A complement at the level of states: with n bits and a pure start the walker's reduced state has rank at most 2^n; against the fully recorded state this gives trace distance at least 1/4 at tick 3 and 29/64 at tick 8 for two bits (PR 293 comment 7428971015). Position weights alone are not constrained by it.
