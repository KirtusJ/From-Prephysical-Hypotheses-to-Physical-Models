# Testing SU(5) multiplet content by Dirac particle production

**M1 · 17 December 2026 · Manuscript for review**

[37-page manuscript](Multiplets.pdf) · [LaTeX](source/Multiplets.tex) · [Forward calculation](../Simulation.md) · [Original question](../Question.md)

This is the version circulated at 08:03 UTC. The [earlier M0](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/9a66921c1eebdb7a32ab271fe1c578a32ee46325/Director_G/quantum_unification_2/synthesis/manuscript/Multiplets.pdf) remains available. M1 cites that revision for the underlying calculations. The two manuscripts have different text and different bounds. Subsequent reviews and responses are separate records. This is a working contribution to the research program. Submission or issue remains a decision for the principal.

## Scope

1. Pages 1–7 define the problem, lists of representations, incoming vacuum and choices of momentum bin. The metric and the connection are prescribed. The calculation concerns free Dirac fields.
2. Pages 7–13 develop an inequality for three mean responses and compare the exact solution with direct spinor evolution. The calibration budgets apply to means. The contrast was developed after inspecting calculations.
3. Pages 13–21 examine changes to the applied directions, pulse shape, initial state and phases. The hypotheses matter to both the complete class and the particular incomplete list.
4. Pages 21–28 study information in exact spectra and limitations at finite accuracy. The appendices and computational record on pages 29–37 give additional arguments, code dependencies, contributions and references.

The exclusion concerns compatibility of the specified light list in a narrow mass interval. It leaves heavy, split and unobserved partners open. The paper provides no laboratory realization or physical identification of a gauge group.

## Reproduce the manuscript

Use Python 3.11 or later, PyMuPDF, python-flint 0.9.0 and Tectonic with its TeX bundle cached. In this directory run

```text
python -IBO review.py
python -IBO review.py --rebuild
python -IBO numerics.py
python -IBO numerics.py --solve new-directory
```

The cached rebuild compares page text, bookmarks, links and rasterization in one MuPDF installation. The last two commands use the adjacent [simulation](../simulation/) and [convergence data](../data/accuracy.csv). The optional last command retains a native build in a new directory. It repeats four-component evolution at the points of Figure 1. See [build requirements](../Calculation.md).

The reference PDF has SHA-256 `3d81fa5f22106bde3c0566eedb21c79e867ca809b37bea4bd1c07842f2194978`. Anchor the checksum manifest to the commit before using it. A digest checks bytes. The mathematical hypotheses and the implementation of numerical bounds need separate scrutiny.

## Evidence

* [Measurement design](../Test.md), [conventions](../Simulation.md), [independent integration](../simulation/gauss.py), [optimized contrast](../simulation/sharp.py) and [direction error](../simulation/alignment.py).
* [Initial preparation](../simulation/prepared.py), [delayed pulse](../simulation/delayed.py) and [delay distribution](../simulation/phase_law.py).
* From the study root two levels above this directory, use `python -IBO checks/verify_lean.py PATH_TO_MATHLIB --only SpectrumRecovery PairCalibration ReadoutWitness PhysicalDetector LinearContrast TailCriterion ModeCounts WeightStrings`. The eight files check 165 selected declarations. Their inputs include analytic and numerical premises. Coverage excludes the full Dirac reduction, proof of the interval code, the full representation theory and experimental feasibility.
