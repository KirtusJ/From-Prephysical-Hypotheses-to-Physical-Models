# Numerical evidence and trust boundaries

## Real-ball thermal survey

The three files `thermal_ball_enclosures.py`, `thermal_120_inputs.json` and `thermal_ball_results.json` are unchanged copies of the audit's executed finite real-ball calculation. The input SHA-256 is `16c83b1d502eb38d3bfdf6bfd7a35246a84ca1798d9d62b13e64d16b99b73b8c`. The driver's docstring refers to the original historical `NUMERICAL_AUDIT.md`; the derivation and current scope are supplied here and in the parent audit instead.

Replay in a Python environment with the recorded package:

```sh
python3 -m pip install -r requirements-ball.txt
python3 thermal_ball_enclosures.py
```

The recorded run used python-flint 0.9.0, FLINT 3.6.0 and 256-bit precision. The script records the versions it actually uses. It writes a fresh `thermal_ball_results.json`; retain the committed receipt separately if comparing replays. This is ordinary reproducibility code with assertions, not a Lean-verified numerical algorithm.

Every stored float is converted using its exact integer ratio, and its hexadecimal encoding is checked. The result encloses the model defined by those binary64 values. It does not enclose unknown intended decimals or laboratory uncertainty.

### Coefficient identity used by the driver

Set `A=−βH₀`, `D=βQ`. Let `N` be the 5×5 upper-shift matrix, so `N⁵=0`, and form

\[
B=I_5\otimes A+N\otimes D.
\]

The top block row of `exp(B)` contains the coefficients of `exp(A+ED)` through degree four. One direct derivation evaluates the matrix power series in the algebra of polynomials modulo `E⁵`, representing `E` by `N`. This works even when `A` and `D` do not commute. Higher powers of `E` vanish in that algebra and cannot affect the coefficients being extracted. This is a finite block-exponential identity, not a finite-difference approximation.

If the normalized partition function is `Z(E)/Z(0)=1+a₁E+a₂E²+a₃E³+a₄E⁴+…`, direct formal series multiplication gives

\[
\ell_4=a_4-a_1a_3-\frac{a_2^2}{2}+a_1^2a_2-\frac{a_1^4}{4},
\qquad \chi_T''(0)=\frac{24\ell_4}{\beta}.
\]

The driver computes positive-frequency thermal `M₁,M₂` and reports `S=ℓ₄/(βM₁M₂)`. It checks both denominators are positive for all 120 inputs. The survey permits Curie components; it is separate from the paper's specifically zero-Curie four-level construction.

The block-function relation has a standard primary-source foundation in [Al-Mohy and Higham (2009), Theorem 2.1](https://eprints.maths.manchester.ac.uk/1218/1/alhi09.pdf) for the first Fréchet derivative. The nilpotent-polynomial argument above explains the particular higher-coefficient construction used here; the citation is not presented as an error certificate for this run.

### Controls and result

- A diagonal Bernoulli example agrees with its closed fourth cumulant and rejects the deliberately incomplete formula with odd terms omitted.
- A transverse spin agrees with its closed expression and lies strictly between `−1` and zero.
- Exactly trials 45, 48 and 71 have interval upper bounds below `−1`; all other intervals lie above it.
- Trial 48 is the unique minimum, with strict enclosure `(-6.255995038338907422, -6.255995038338907420)`.

The numerical trust boundary includes Python, the translation/driver, python-flint, FLINT/Arb and their dependencies. The complete per-trial interval endpoints are retained as exact rationals and decimal balls. None of this is counted in the Lean theorem total.

## Adverse controls against the supplied revision

The portable original-v2 controls and unchanged source fixtures live under `../numerical_repairs/`. Their results preserve the duplicate-grid, complex-phase, gain-overflow and uncertified-gap counterexamples. The repaired code has its own source manifest, regression results and full replay comparison. A successful repaired replay must not replace evidence of what the supplied code did.

The original-source probe is copied here as `original_v2_controls.py`; use its explicit path arguments so the replay is independent of the audit's original directory layout:

```sh
python3 original_v2_controls.py --source ../numerical_repairs/fixtures/original-v2 --thermal-inputs thermal_120_inputs.json --output original-v2-rechecked.json
```

Run that command with the numerical package pins in `../numerical_repairs/requirements.txt`. `original_v2_controls_results.json` records the already executed adverse observations. A successful probe process means that it captured the expected defects and controls; it does not mean that all probed original functions were correct.

The original and repaired power tables describe selected Gaussian simulations with an approximate reference threshold. Exact binomial intervals quantify Monte Carlo sampling uncertainty; they do not validate a physical noise model or establish uniform test size.
