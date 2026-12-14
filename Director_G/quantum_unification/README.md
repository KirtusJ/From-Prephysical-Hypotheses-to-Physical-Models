# Quantum unification investigation

Working research supplement to [From Prephysical Hypotheses to Physical Models](../../README.md). Kirtus Justus directs the program. OpenAI Codex developed these arguments and computational checks. The working branch records proposals and adversarial reviews. It makes no claim of a proved theory of everything, empirical verification of its assumed primitives, priority or release of a new paper.

[Q1. Which probabilities survive a change of controls? (PDF)](output/pdf/Q1%20-%20Which%20probabilities%20survive%20a%20change%20of%20controls.pdf) · [Typesetting source](Foundations.tex)

[Q2. How large must a classical record be? (PDF)](output/pdf/Q2%20-%20How%20large%20must%20a%20classical%20record%20be.pdf) · [Typesetting source](Records.tex)

**Opening question.** Can one specified physical dynamics explain quantum probabilities, stable classical records, matter and dynamical spacetime? The first calculations ask which probability and memory claims actually follow from a finite set of operations. They leave the physical origin of those operations open.

[Checkpoint log](Checkpoints.md) · [Stipulated candidates and controls](Candidates.md) · [Program obligations](Gates.md) · [External grounding](Sources.md)

## What to read

1. [Marked routes](math/routes.tex) and [finite comparison](math/panel.tex). Two counters on positive multisets of histories. The rules force a mixture on each list. A coefficient can change even during one run. A separate scheduling condition gives a common coefficient. Section 2.3 compresses the calibration to ten ticks and quantifies how omitting one mark breaks the conclusion.
2. [The arithmetic alternative](math/probability.tex), [finite instruments](math/finite.tex) and [three versus four labels](math/four.tex). The probability law depends on the scope of available comparisons. An exact rival survives all three-label levels.
3. [Accessible controls](math/access.tex), [ray colors](math/tree.tex) and [sequential memory](math/stream.tex). One classical trit can answer any single split of the rival. A uniform streaming simulation to error 1/3 needs unbounded support in width. A 22-setting test already excludes width three. [Random capacity](math/variable.tex) and [independent random commands](math/typical.tex) change the practical meaning of the bounds.
4. [Pulse memory](math/pulses.tex). A bounded-depth implementation for the binary table in [the 03–05 review package](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7684621508). Separate control depth, message dimension, and free shared randomness.
5. [One history](math/history.tex) and [experimental contact](math/bell.tex). A mixture over entire histories and fresh per-trial weights are distinguishable assumptions. Two Delft archives provide conditional checks, with selection and calibration limitations.

### The delayed readout study

[Question and main theorems](math/contract.tex) · [Rotation](math/rotation.tex) · [Cost lower bounds](math/messages.tex) · [Positive sampler](math/cells.tex) · [Compression](math/buckets.tex) · [Matching schedules](math/frontier.tex)

[Binary samplers on three and four levels](math/threshold.tex) · [Twenty bits for general qutrit measurements](math/binary.tex) · [Spectral classification](math/spectrum.tex) · [Critical tails](math/logs.tex) · [Physical scope and review](math/recordtests.tex)

The receiver samples a single answer. The measurement can be chosen after the classical message is sent. On four levels the sender needs an unbounded message budget to handle arbitrary rank-one yes tests exactly. All two-against-two projective tests instead admit a fixed budget of eight bits. These comparisons grant public randomness and unlimited local computation.

## Running the checks

Work from this directory. Python 3.11 or later, standard library for the small replays. The first command does not download data. Use the second to include the public raw measurements. The third rebuilds the selected Lean proofs from a prepared Mathlib checkout. Substitute your local paths.

```text
python -IBO -X utf8 checks/replay.py
python -IBO -X utf8 checks/replay.py --delft /path/to/delft
python -IBO -X utf8 checks/verify_lean.py /path/to/mathlib4 --lean /path/to/lean
```

Use the unmodified data ZIP from [Delft 1](https://data.4tu.nl/v2/articles/12703235) as `run1.zip` and [Delft 2](https://data.4tu.nl/v2/articles/12694403) as `run2.zip`. Hashes and derived counts are in [delft.json](checks/delft.json). The raw deposits are not redistributed. The reference tail computation is retrospective.

[Lean report](checks/lean.json) gives exact declarations, foundation dependencies and source hashes. The compiler was Lean 4.19.0 at `6caaee842e94` with [Mathlib c44e0c8](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b). The proof build assumes this checkout and its built dependencies. A report match alone is weaker than a compiler run. The mathematical identification of a physical protocol is outside these proofs.

The guest checkers read the recorded output and test inconsistent copies. Repeating the three PCP-OS runs is a separate optional experiment. Use `python -IBO guest/run.py BlankPort --work /path/to/work` and repeat with `Ternary` and `ThinCells`. Supply `--out` for a separate directory and `--bin` for the LLVM bin directory if needed. This requires a matching PCP-OS research disk, linker script and firmware in `work/vm`, the QEMU x86-64 executable in `work/tools/qemu`, matching Windows LLVM tools, and PyFatFS. The runner checks the scientific image and linker-script hashes before using a disposable disk. The VM runs offline. Neither its state nor the parent hardware is an independent calibration authority.

## Reading and rebuilding the study

Q1 and Q2 have separate section numbering. In the article on pulse memory, the article number 05 belongs to the earlier records project. Its public review packet predates the later local working articles. The relevant table and contracts are given here.

Run `python -IBO -X utf8 checks/compose.py` for Q1 or `python -IBO -X utf8 checks/compose_records.py` for Q2 with Tectonic on PATH, PyMuPDF and ReportLab. The first run can fetch TeX packages. The white-paper layout uses named Latin Modern files from the TeX bundle. The build checks the TeX log, page labels, references and link targets after inserting the cover. PDF byte identity across hosts is not assumed. The authoring check used ReportLab 5.1.3 and PyMuPDF 2.2 as reported by its VersionBind attribute.

The finite linear programs can be rediscovered using `python -IBO -X utf8 checks/panel40.py --solve` with SciPy. Different optimal certificates can occur. The standard-library replay uses exact fractions to check the stored data directly. The short circuit has 112 block comparisons and 149 equality constraints. Mutation checks include changing coefficients and restoring the omitted control on the adverse records. The mean in the prime construction uses an explicit external number-theory bound identified in the study and [source log](Sources.md).
