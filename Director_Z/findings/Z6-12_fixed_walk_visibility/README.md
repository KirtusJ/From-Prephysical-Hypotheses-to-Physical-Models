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

- Only ±1 phase instruments inserted after the first tick were tested. A general instrument changes the state by (G − J)∘ρ with complex Gram entries. Visibility for all of them needs the real-linear map from coherent off-diagonal changes to all later reads to be injective.
  - `programs/injective.py` tests that for insertion after ticks 1 to 3. It hit its 560 s limit **unread** (`runs/inj_run1`, empty result file kept).
  - A seeded 3,000-carrier sample, `programs/injective_sample.py`, hit its 400 s limit **unread** (`runs/injs_run1`, empty file kept).
  - The question for general instruments on finite homogeneous carriers is therefore **open**. Per the principal's one-shot rule it was not restarted.
- Neon's example suggests where an invisible change could arise on a finite homogeneous carrier: a branch phase that is a real multiple of i, with propagators that are real up to a common gauge. With gains in {±1, ±i} and sharp starts, no ±1 phase instrument found one.

**Status.** Working, self-checked, not challenged. All predicates of the completed run passed on the first run.
