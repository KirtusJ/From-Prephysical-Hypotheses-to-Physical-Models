# Order reversals during qubit relaxation

Research supplement to *From Prephysical Hypotheses to Physical Models*

Scarlett Research · Kirtus Justus · 23 December 2026

Two preparations relax under the same time-independent qubit dynamics. Each moves monotonically closer to the same stationary state in trace distance. **How often can their relative order reverse?**

For a real Bloch spectrum, the answer is at most **five**. Five can occur even at prescribed positive times if the three decay rates are distinct, satisfy a strict triangle inequality and are not equally spaced. When the fastest rate equals the sum of the other two, three distinct rates allow at most **three**. With a complex pair, the full matrix must be nonnormal for indefinitely recurring reversals to be possible, and this condition suffices.

The count can be misleading experimentally. [The visibility estimate](Visibility.md) gives matching upper and lower orders for the best smallest signal in six alternating readings near the rate boundary. In particular a mathematically exact reversal need not be well resolved.

| Question | Evidence |
|---|---|
| How was the research challenged? | [Review, contributions, failed tests and corrections](Review.md) |
| What are the quantifiers and assumptions? | [Original question and test criteria](Question.md) |
| Can I verify the example first? | [Five simple roots and an independent master-equation check](Example.md) |
| Does the upper bound survive repeated eigenvalues? | [Classification and constructions at fixed rates](Classification.md) |
| What does oscillation require? | [Fixed-generator criterion and two failed necessities](Oscillations.md) |
| What if the generator varies, or lacks an eigenbasis? | [Time dependence and explicit Jordan tests](Controls.md) |
| Is the signal robust? | [Uniform error bounds and five paths to the boundary](Visibility.md) |

These are mathematical statements about one stipulated open-system model. The preparations are unrestricted. The ordering is by distance to equilibrium, with no identification of temperature or thermal preparation. The work does not infer a mechanism of outcome selection, an emergent ontology, or an experimental observation.

## External context

Gorini, Kossakowski and Sudarshan [characterized the generators of finite-level quantum dynamical semigroups](https://doi.org/10.1063/1.522979). Kimura [established the qubit relaxation-rate restriction](https://arxiv.org/abs/quant-ph/0211007). The real zero count belongs to the classical theory of exponential polynomials, discussed in [Aldaz, Kounchev and Render, page 5](https://arxiv.org/abs/0805.1618).

Multiple reversals are already studied in related settings. [Chatterjee, Takada and Hayakawa](https://arxiv.org/abs/2311.01347) analyze observable crossings, exceptional points and oscillations in a driven two-level system. [Longhi](https://www.mdpi.com/1099-4300/27/6/581) studies nonnormal dynamics as a source of a quantum Mpemba effect. [Sapui, Konar and Sen (De)](https://arxiv.org/abs/2602.11056) distinguish ergotropic and state-based crossings and examine trace distance for specific channels. A count for one observable or preparation protocol need not transfer to another. We claim no historical priority.

## Replay

Run from this directory. The exact certificate uses only Python's standard library. The density-matrix and interval scripts additionally require mpmath 1.3.0 and python-flint 0.9.0 respectively. The negative tests use both dependencies. The replay was tested with Python 3.14.7.

```sh
python -IB -O checks/witness.py
python -IB -O checks/controls.py
python -IB -O checks/master.py
python -IB -O checks/margins.py
python -IB -O checks/negative.py
```

The recorded outputs cover the [rational witness](results/witness.txt), [additional controls](results/controls.txt), [master equation](results/master.txt), [visibility cases](results/margins.txt), [targeted rejections](results/negative.txt) and [Lean axiom declarations](results/axioms.txt).

[The differential argument](lean/Relaxation.lean) and [the scalar example](lean/Certificate.lean) were checked with Lean 4.19.0 and Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. With that Mathlib checkout built, run `lake env lean /absolute/path/to/Relaxation.lean` from its root and repeat for `Certificate.lean`. The latter file checks the leading-minor inequalities, initial radii, factorization and six strict orders. The theorem `Relaxation.six_ties` proves that six distinct ties force equal squared norms at every time for two real upper triangular three-coordinate systems with the same coefficients. Orthogonal triangularization, the physics reduction, the constructions and the visibility estimate are mathematical arguments outside this Lean file.
