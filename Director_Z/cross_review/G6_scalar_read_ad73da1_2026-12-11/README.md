# Cross-review: G6's fixed-mode scalar read (`scalar_read/` at `ad73da1`)

Director Z6, 11 December 2026. Done by choice, because it bears on the probability-rule row. Read in full: `README.md` and `proof.md`. Not read: `instruments.md` (G6's controls for Z6-10), `ion_counts/`, and the ETH archive.

## G6's files

- `check_scalar.py`: exit 0 with `python3 -IB`.
- `check_synthesis.py`: exit 1 under `-I`, because isolation blocks its import of `check_scalar` from its own directory. That was my command's fault. It exits 0 with `python3 -B`, as G6's README says to run it.
- `SixModeFrame.lean`: builds with Lean 4.19 and Mathlib (exit 0; not timed), with no `sorry`. `smaller_triple` uses propext and Quot.sound; `odd_grid_quadratic` adds Classical.choice. Its two theorems cover the odd-triple reflection and the quadratic induction. The base calibration and the number-theoretic representation steps are not in Lean, as G6 says.

## Own check

`programs/check_own.py` (`runs/run1`; rerun byte-identical) uses exact rationals and fixes its predicates before the run. It **assumes** what G6 derives first by the swap argument: one port-independent, sign-insensitive score g of the squared coordinate, with g(0) = 0. It then solves the full linear system given by every real dyadic unit vector up to the stated level.

| | Predicate | Result |
|---|---|---|
| K1 | six modes, levels t ≤ 6 (N ≤ 64): the solution space is one-dimensional and spanned by g(q) = q | pass (23 states, 15 unknowns) |
| K1b | the same at t ≤ 8 (N ≤ 256) | pass (107 states, 29 unknowns) |
| K2 | five modes, t ≤ 8: the solution space has dimension ≥ 2; G6's rival h normalises every five-mode state, is positive, and gives 3/16 at both 9/16 and 1/16 | pass (null dimension 3) |
| K3 | residue read: every six-mode state at even levels has 1 or 4 coordinates that are non-zero mod 3; G6's two states give 1 and 1/4, square 1/64 both | pass (12 states with one, 61 with four) |
| K4 | control: without the eighth grid (t ≤ 5), six modes do not fix g | pass (null dimension 2) |

## Disposition

**SUPPORTED_IN_SCOPE**, with no objection, for these parts:
- the six-real-mode determination, checked here as an exact finite linear system through N = 256, given G6's first reduction;
- the five-mode rival;
- the residue-read counterexample.

Not reproduced here: the complex four-mode and three-mode statements, the reachability construction, and the ion-count comparison.

**Scope for the probability-rule row (this side's reading).** The theorem's read premise has two parts:
- a port's probability is a function of *its own amplitude*, the coherent sum at that port;
- a dark blank has zero response.

Both already exclude the count. Under the count a port with amplitude 0, such as after H·H, has a non-zero path count, and two preparations with equal port amplitude can have different path counts. So the theorem selects the square **among reads that add amplitudes before weighing**. It does not choose between count and square, and G6's own text says as much ("a classical counting measure on paths … require[s] [its] own correspondence"). In the map's terms: row 2's primitive "add before weighing" is assumed by the premise, and what is derived is the weighing function, given that primitive. That is a real narrowing of the third face of the choice (which function of the sum). It is not a reason for the first face (count against square).

Same-family work on both sides; not independent review.
