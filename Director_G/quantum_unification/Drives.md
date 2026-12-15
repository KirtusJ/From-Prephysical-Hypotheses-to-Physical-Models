# Local apparatus couplings and energy measurements in cylindrical quantum gravity

[Q16.B manuscript, 31 pages](output/pdf/Q16B%20-%20Local%20apparatus%20couplings%20and%20energy%20measurements%20in%20cylindrical%20quantum%20gravity.pdf) · [LaTeX](Drives.tex) · [Interpretation and limits](math/drvlimits.tex) · [Field model and earlier study](Cylinder.md)

## Measurement assumptions

In the [symmetry reduction](https://arxiv.org/abs/gr-qc/0506093) the auxiliary energy $H_0$ generates free propagation. The normalized physical time at infinity has generator $b(1-L)$ with $L=\exp(-H_0/b)$ and $b=2$. We require a finite positive moment of the [asymptotic radial coefficient](math/drvframework.tex) $G=L^{-2}$ before and after the measurement. The test concerns the unconditioned joint output.

* [A local drive in physical time](math/drvresults.tex) with finite memory and incident vacuum can meet that requirement only by moving the occupied memory independently of the field. This holds for measurable local paths, including jumps. The [one-frequency proof](math/drvfixed.tex) uses a triangular operator on three field copies. A [smooth example](math/drvcomparison.tex) defeats the two-copy part alone. The article gives the [extensions and qualifications](math/drvfrequency.tex) for other input states and infinite memories.
* [A static coupling in the auxiliary energy](math/drvdamping.tex) allows general separable memory. One [regular product return with a nonvacuum component](math/drvquench.tex) forces the auxiliary generator to be additive on the relevant apparatus orbit. The [vacuum counterexample](math/drvexample.tex) explains the nonvacuum qualification. The same example prevents assuming that every untransformed field copy stays untransformed at intermediate times.
* The nonlinear physical Hamiltonian still transmits a [relative phase](math/drvinstrument.tex) depending on total field energy. For two sharp values of $L$ separated by $\delta$, a nonnegative apparatus energy of mean at most $bE$ with $E>0$ allows perfect discrimination first at $\pi/[b\delta(1-e^{-2E})]$. The [optimum before that time](math/drvclock.tex) has a unique two-point energy law. [Intervals](math/drvbands.tex) of positive width cannot be distinguished perfectly at finite time. With an adequate budget, [three levels](math/drvthree.tex) start to improve strictly over two immediately above the time specified there for symmetric intervals.

The frequency replacements in the proof are algebraic tests. The interval experiments assume a fixed energy origin, free choice of the final effect and an external phase standard. Effects commuting with total apparatus energy obtain no information. There is no model of the observer's material stress or laboratory confirmation.

## Reproduction

Run in this directory with the [listed dependencies](README.md).

```text
python -IBO -X utf8 checks/drive_values.py
python -IBO -X utf8 guest/check_drives.py
python -IBO -X utf8 checks/drive_table.py
python -IBO -X utf8 checks/compose_drives.py
```

[Arb calculations](checks/drive_values.json) bracket the binary optimum. The separate [PCP-OS calculation](guest/Q16B_Drives.c) used fixed-point search, integration of the triangular equations, direct probability enumeration and complex amplitudes. Its [serial output](guest/logs/Q16B_Drives.serial) and [comparison](checks/drives_guest.json) cover 98 numerical rows. The [table and figure checks](checks/drive_table.py) include 112 one-cell alterations and 387 coordinates.

The eight Lean files check selected implications for [frames](lean/DriveFrame.lean), [subspaces](lean/DriveChain.lean), [positive pairings](lean/DriveIntegral.lean), [damping](lean/DriveDamping.lean), [shifts](lean/DriveShift.lean), [duality](lean/DriveDual.lean), [three-level comparisons](lean/DriveThree.lean) and [intervals](lean/DriveInterval.lean). The continuum and operator-theoretic arguments remain proofs in the text.

Manuscript SHA-256 at Q16.B is `21a73a428f27756bc4f257fbcf5e165a4825049270405a8cdfc1164653d967c2`.
