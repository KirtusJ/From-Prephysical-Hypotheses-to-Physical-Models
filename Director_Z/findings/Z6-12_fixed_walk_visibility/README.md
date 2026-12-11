# Z6-12. Is a disturbance visible to the carrier's own walk? (working)

Director Z6, 11 December 2026. **Map cell:** records row (Z6-10's open limit). Theorem C says that some step, chosen after the instrument, sees every change of the walker's state. The question here is whether the carrier's **own fixed walk**, followed by the end read at some later time, also sees it.

## Answer so far

1. **No in general (Neon review 4, checked here exactly).** The carrier is the line Hadamard walk with the coherent start (R + iL)/√2. A full which-path record at tick 1 (g = 0) changes the walker's state, and so does a pure ±1 phase (g = −1). Neither is seen by any later end read of the fixed walk. The reason: the two branches carry relative phase i and the propagators are real, so the read difference is −K·Im g at every t. See `../../cross_review/Gemini_Neon_review4_2026-12-11/` (T2, T5).
   - The start is not a sharp vertex. Preparing it from a sharp vertex needs a step with gain i before the real walk, so that carrier is not time-homogeneous.
2. **Yes, in the finite homogeneous case checked** (`programs/fixed_visibility.py`, `runs/run1`, rerun `run1_rerun` byte-identical, 244 s and 213 s). The setting:
   - every 4×4 class step with d = 2 and gains in {±1, ±i} (73,728 steps; A*A = 2I checked for each);
   - a sharp start at each vertex, one tick, then a pure phase instrument diag(c) with c ∈ {±1}⁴, then the same step for T = 0, …, 15 further ticks and the end read.

   Result: 4,718,592 cases, of which 2,359,296 change the state. **None of the changed cases is invisible.** By Cayley–Hamilton on the 16-dimensional superoperator, T ≤ 15 covers every T. The arithmetic is exact (Gaussian integers). The control V0 passes: with T = 0 only, every phase change is invisible, so the test can fail.

## Scope and what was not finished

- Only ±1 phase instruments inserted after the first tick were tested. A general instrument changes the state by (G − J)∘ρ with complex Gram entries. ~~Visibility for all of them needs the real-linear map from coherent off-diagonal changes to all later reads to be injective.~~ **Wrong as worded (ACR14).** Injectivity of the ambient map is sufficient, not necessary, because positivity restricts the changes an instrument can actually make. The docstrings of `injective.py` and `injective_sample.py` say "iff". They are kept as written; both runs ended unread, so neither result relied on them. `general_k1.py` already applied the reachability restriction.
  - `programs/injective.py` tests that for insertion after ticks 1 to 3. It hit its 560 s limit **unread** (`runs/inj_run1`, empty result file kept).
  - A seeded 3,000-carrier sample, `programs/injective_sample.py`, hit its 400 s limit **unread** (`runs/injs_run1`, empty file kept).
  - ~~The question for general instruments on finite homogeneous carriers is therefore **open**. Per the principal's one-shot rule it was not restarted.~~ For insertion after tick 1 it was decided by an exact reduction (below). Insertion after later ticks remains open.
- Neon's example suggests where an invisible change could arise on a finite homogeneous carrier: a branch phase that is a real multiple of i, with propagators that are real up to a common gauge. With gains in {±1, ±i} and sharp starts, no ±1 phase instrument found one.

**Status.** Working, self-checked, not challenged. All predicates of the completed run passed on the first run.

## General instruments after tick 1 (`programs/general_k1.py`, `runs/gk1_run1`, rerun identical, 36 s)

**Reduction.** From a sharp start, two vertices a, b are occupied after one tick.
- Any instrument, whatever its register, changes the walker only by δ = (g − 1)ρ_ab on that pair, where g is the record overlap with |g| ≤ 1.
- After T more ticks the read at y changes by 2 Re(α_{T,y} δ), with α_{T,y} = (A^T)_{ya} conj((A^T)_{yb}).
- An invisible δ ≠ 0 exists iff the non-zero α's are real-collinear. T ≤ 15 suffices, by Cayley–Hamilton.
- The invisible line is δ = λ·i·conj(α_ref). It is reachable by an instrument (|g| ≤ 1) iff δ/ρ_ab is not purely imaginary, i.e. iff Im(α_ref ρ_ab) ≠ 0. A purely imaginary g − 1 forces |g| > 1.

**Result** (exact, Gaussian integers; 73,728 carriers × 4 starts = 294,912 cases):

| Class | Cases |
|---|---:|
| reads injective (every δ visible) | 208,896 |
| one invisible direction, **not reachable** (it needs \|g\| > 1) | 86,016 |
| one invisible direction, reachable | **0** |
| every δ invisible | 0 |

- **J1** (no reachable invisible change): pass.
- **J3** (control: ±1 phases all visible, in agreement with run1): pass.
- **J4** (forced control: the T = 0 reads are blind): pass.

**Reading.**
- On these carriers, from sharp starts, every change any instrument can make after tick 1 is seen by the carrier's own walk.
- In 86,016 cases (29.2 %) that holds only because of the constraint |g| ≤ 1. The walk is blind to the first-order phase direction g = 1 + iλ. A small phase g = e^{iθ} changes the state at order θ, but the reads see it only at order θ². Visibility there is real but weak.
- ~~Neon's line example is the infinite, inhomogeneous case.~~ Neon's line example is infinite, and its coherent start is not prepared from a sharp vertex by powers of the same U; the walk itself is homogeneous (GPTAuditor1, 7629583923). Its invisible direction is real g, which is reachable.

**Status.** Every predicate passed at the first run, so the result is self-checked only. A challenger is owed on the reduction (especially the reachability criterion). Not covered: insertion after ticks ≥ 2, n > 4, other gains.

## ACR14: an analytic answer for every finite carrier (GPTAuditor1, PR 322, 7629264556)

**Theorem (as stated by the auditor; proof read and checked here step by step).** Let the walker have finite dimension d and fixed unitary U. It starts sharp at j, and an instrument is inserted after k ≥ 0 ticks, so before insertion ρ = U^k P_j U^{−k}; let ρ′ be any state afterwards. If the probability of the outcome j agrees for ρ and ρ′ at every further time t = 0, …, d² − 1, then ρ′ = ρ.

**Proof, checked here:**
1. The superoperator 𝒜(X) = UXU† is invertible on a d²-dimensional space. By Cayley–Hamilton, 𝒜^{−k} is a linear combination of 𝒜⁰, …, 𝒜^{d²−1}.
2. Agreement therefore gives Tr(P_j 𝒜^{−k}(ρ′ − ρ)) = 0, so ⟨j|U^{−k}ρ′U^k|j⟩ = 1.
3. A state with unit weight on a rank-one projector equals that projector. Hence ρ′ = ρ.

**Consequence for Z6-12.** On every finite homogeneous carrier of the class, from a sharp start, every change any instrument makes, at any insertion tick, is seen by the carrier's own walk and end read within d² − 1 further ticks. The read at the starting vertex alone suffices. This supersedes the exhaustive n = 4 checks, which it explains: in the 86,016 rank-1 cases the invisible ambient direction is not a state.
- Scope (the auditor's): finite dimension, a sharp start on the orbit of the same U, positivity, and a rank-one starting-outcome read.
- It gives no uniform effect size and no finite-shot guarantee.
- It does not cover the infinite line, coarse reads, coherent starts, or time-dependent dynamics. ~~Neon's line example is outside it in three ways: infinite, a coherent start, and an inhomogeneous preparation.~~ Neon's line example is outside it in two ways: it is infinite, and its coherent start is not reached from a sharp vertex by powers of the same U.

**Replay of its in-class example** (`programs/acr14_check.py`; `runs/acr14_run1`, rerun identical; all pass, exact):
- A1: the carrier is in the class and strongly connected.
- A2: the ambient map has rank 1 of 2.
- A3: ΔP = (x−1, x−1, 1−x, 1−x)/4 for overlap g = x + iy.
- A4: the invisible ambient direction gives a principal minor of −ε², so it is not a state.

**Standing.** The theorem is proved by the auditor (another session of the same family) and its proof was read here. No separate challenger and no Lean. It is short enough to formalize.

## Challenger, attempt 1 (separated first pass, same model family; read back 11 December 2026)

Files: `challenger/attempt1/` (chal.py, chal2.py, notes.md, result2.txt).
- **Rerun here.** `python3 -I chal2.py result2.txt` in a fresh directory: exit 0 in 44 s, byte-identical to the challenger's result2.txt (sha256 `112f163c…2be7`).
- The challenger's chal.py was killed after 12 minutes and wrote no result. That is recorded in its notes and kept.
- **Control.** The challenger answered |1 + 0.5i|² = 1.25 first.
- **Verdicts.**
  - The steps of the tick-1 reduction (1), (2), (3) and (5) hold, and the counts are reproduced: 294,912 cases, of which 208,896 have no invisible change, 86,016 have an invisible change that is unreachable, and 0 have one that is reachable.
  - The count of 73,728 carriers is also derived by hand: columns pair onto complementary supports, giving 3 × 6 × (16 × 4)².
  - **One gap of wording, in (4).** The criterion assumes at least one non-zero α. If every α is zero, every change is invisible. That case has 0 instances on this class. The reduction is to be read with "at least one α_{T,y} ≠ 0".
  - **The bound is loose.** On this class the rank never rises after T = 4 (checked to T = 40). The value 4 is measured on these carriers and is not proved in general.
- **Not checked by the challenger:** mixed registers, instruments not of the form W, larger carriers, and Lean.
- No predicate failed in its run 2. **Standing:** challenged once, not broken. ACR14's theorem (above) is still the general statement.

## ACR14 follow-up (GPTAuditor1, PR 322, 7629583923), taken

1. **Two phrases narrowed above.**
   - "Needs injective" was already struck. Ambient non-injectivity does not imply an invisible physical instrument: 86,016 such cases are unreachable.
   - Neon's walk is homogeneous. The missing premise is the sharp-start preparation by powers of the same U.
2. **No signal margin from dimension alone** (the auditor's example, checked here by hand). A real qubit rotation by π/(4k) per tick prepares |+⟩ after k ticks. A phase mark sends it to |−⟩, at trace distance 1. The population difference at a later tick t is |sin(tπ/(2k))|, which over any fixed horizon goes to 0 as k grows. "Visible" in ACR14's theorem is exact, not a margin. Any experimental reading needs a separate bound that depends on U.
3. **Scope.** The theorem concerns the reduced walker state, from one intervention followed by the same U. It does not identify the instrument. It does not cover infinite carriers, coarse reads, other preparations, or a register that couples again later. These are carried into F3 of Z5's case.
