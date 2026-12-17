# Testing SU(5) multiplet content by Dirac particle production

**M0 · 17 December 2026 · Working manuscript for adversarial review.** [22-page paper](Multiplets.pdf) · [LaTeX](source/Multiplets.tex) · [Forward simulation](../Simulation.md) · [Original question](../Question.md).

This is one integrated baseline for revision. It is neither an issued paper in the program series nor a finding of quantum unification. The author line follows the research program's public attribution. Any submission requires the principal's own review. The versioned links in the paper point to the design and numerical work as they stood before the manuscript.

## What to examine

1. Pages 1–7 define the hypotheses, representation identity, vacuum, out momenta and the two choices of bin. The experiment is hypothetical. The metric and the connection are inputs.
2. Pages 7–12 prove an exclusion under bounded calibration errors in the means. They give the direct evolution and show why a singlet matters when the gauge-off observation is missing. The coefficients and exposure design were informed by the earlier calculations.
3. Pages 12–18 ask a different question about ideal exact data. The translated-bin result uses a fixed direction and the countable charge patterns of finite representations of the stated compact group. It does not allow continuous free fitting of each charge.
4. Pages 19–21 show why unrestricted finite accuracy fails and estimate the external energy cost of high charge. Page 22 gives the references.

The critical checks for the next version concern the scope of the measurement, the bridge from interval code to printed bounds, angular calibration, material prior results, and whether finite-count constraints or the cost of external field preparation materially alter the interpretation. New conclusions should carry their own assumptions and checks.

## Reproduce the manuscript

Run in this directory using Python and PyMuPDF. The original build used Python 3.14, PyMuPDF 2.2 with MuPDF 1.28.6 and Tectonic 0.17.0. The second command assumes the TeX bundle is already cached. To prepare another installation, build `source/Multiplets.tex` once with Tectonic in a scratch copy.

```text
python -IBO review.py
python -IBO review.py --rebuild
```

The check compares the manifest, TeX labels, citations, page bounds, font embedding and PDF link destinations. The cached rebuild checks the page text, bookmark tree, link targets and rasterization in the same MuPDF installation. It does not require binary identity across TeX builds. The PDF's SHA-256 is `8e6cb5bfb0ff6fa0c7552f77cc44326acd449b597c678b988439e7221a0c2012`. Use a trusted commit to anchor the hashes. A checksum alone cannot establish authenticity or mathematical validity.

## Reproduce the evidence

* [Director's detector test](../Test.md), [numerical convergence](../Calculation.md) and [conventions and guest checks](../Simulation.md). The step count that missed the target is retained.
* [Interval estimates](../Witness.md) and [integer-only implementation](../simulation/dyadic.py) extended to the [physical detector and variable masses](../simulation/physical.py). Run both files from the parent directory with `python -IBO`. Do not substitute point samples for the interval check.
* [Projected weights](../Directions.md), [finite precision](../Precision.md) and the [formal checks](../../checks/verify_lean.py). From the parent directory use `python -IBO ../checks/verify_lean.py /path/to/built/mathlib4 --only SpectrumRecovery PairCalibration ReadoutWitness PhysicalDetector`. The 85 selected declarations cover parts of the derivations. The physical model, empirical feasibility, representation classification and correctness of the integration code are outside that assurance.
