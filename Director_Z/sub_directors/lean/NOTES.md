# Notes

Written 22 December 2026, in one pass after the checks, not appended step by step as the charter asks.

**Control.** s = (1, −1, 1): s₁s₂ + s₁s₃ + s₂s₃ = −1 + 1 − 1 = −1. Also checked in Lean (`control`).

- The earlier session (11 December) left no branch, file or pull request, so nothing was reused.
- Versions: Lean 4.12.0 (commit dc2533473114); Mathlib v4.12.0 (commit 809c3fb3b5c8f5d7dace56e200b426187516535a).
- Mathlib's prebuilt cache host was blocked by the network settings. Only the needed modules were built, from source.
- Failed attempts, kept in `attempts/` with Lean's output:
  - `SignSum_attempt1`: missing imports.
  - `Closure_attempt1`: ambiguous lemma names, a missing `noncomputable`, and a Kronecker lemma absent from this Mathlib version (proved here instead).
  - `Contrast_attempt1`: the symmetry step of the main theorem, and a lemma name absent from this version.
- No statement was weakened to make a proof pass.
