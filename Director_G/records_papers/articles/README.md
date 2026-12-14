# Records and memory

Three self-contained articles by Kirtus Justus, dated 13 December 2026. Read them in any order. The series numbers are internal. This packet contains no claim of publication, priority, experimental confirmation or independent peer review.

| Article | What is being inferred? | Where to look |
|---|---|---|
| [03](Returning.pdf) | Correctness of a label at an earlier storage step | Pages 3–4 for the sharp path and simultaneous endpoints, page 5 for inference from two limits, page 6 for discrimination, pages 7–8 for noise |
| [04](Downstream.pdf) | Whether a report would change after one bit flip | Pages 2–4 for the four cases and two-bit recovery, pages 5–6 for the later report, page 7 for the moving observation site |
| [05](Memory.pdf) | Least memory across a prescribed communication boundary | Pages 2–5 for the two exact costs, pages 7–11 for calibration, pages 12–13 for the one-bit alternative, pages 14–17 for error and trial design, pages 18–19 for twelve area factors |

[Grounding](Grounding.md) connects the articles to the earlier work and relevant literature. [Review](Review.md) records objections, repairs and limits. The sibling .tex files and layout.tex are editable sources.

## First replay

Extract into an empty folder. Keep generated files outside the extracted tree. The verifier checks the exact inventory and refuses extra files. Use a virtual environment outside this folder. The reference host used Python 3.14.7, numpy 2.5.5, python-flint 0.9.0, matplotlib 3.11.2 and PyMuPDF 2.2. Video generation and inspection also use Pillow 13.0.0 and imageio-ffmpeg 0.8.2.

~~~sh
python -IBO -X utf8 verify.py
python -IBO -X utf8 negative_tests.py
~~~

The verifier checks hashes, pinned sources, guest identity and successful exit, selected Lean inventories, printed masks, all 216 pulse centers and selected statements in both PDF and TeX. It runs the independent checks and regenerates the five figures in a temporary copy. The negative tests create 31 altered copies in temporary folders. A matching manifest establishes identity against a trusted copy. Anyone replacing the code and all its pins can replace the checks as well. The archive hash should be stored independently.

## What to inspect first

* **03.** Run `python -IBO evidence/rare.py` to compare angles with exact rational sines and cosines. The finite check includes the cap on the second branch. The proof is on page 5.
* **04.** The all-time result is in the six Lean modules listed below. The observation region and intervention are part of the claim. The two-bit decoder is restricted to four preparations. See Moving.lean for the all-time decoder and strict right-side agreement. The independent limits.py test checks 512 consecutive delays and the 03 discrimination correction.
* **05.** Run `python -IBO evidence/compare.py` for an independent floating-point reconstruction of the late-sign replies. The script enumerates vertices of an affine slice of the eight-dimensional cube. It checks seven sets of product means, the full two-sign law in three symmetric pooled examples and controls where the equality fails. This is a diagnostic. The argument in the paper and the support checks in `late_sign.py` establish the guarantee.
* **05.** The slower `grid.py` and `area.py` calculate bounds by different paths with a shared arithmetic library. The verifier compares their 260 printed score minima. `trials.py` checks fixed-count error bounds and lower bounds on the cost of the original binary decision problem. No human or laboratory data were collected.

## Full twelve-area check

The default replay verifies the score bounds and checks the pinned decoder transcript. Pass `--box` to compute every vertex support inequality again. This longer run uses about 1.5 billion signed checks in the positive sector. Conjugation in Section 13 supplies the negative sector. It also checks the specific P6 exception separately. The --rebuild and --box switches can be combined.

~~~sh
python -IBO -X utf8 verify.py --rebuild --box
~~~

## Paper rebuild

For a strict comparison run the following with pdfLaTeX on PATH. The host used pdfTeX 1.40.29, TeX Live 2026 (TinyTeX) with Latin Modern, amsmath, amssymb, amsthm, booktabs, graphicx, xcolor, geometry, fancyhdr, titlesec, microtype, url and hyperref. Exact page raster comparisons are sensitive to library and font differences.

~~~sh
python -IBO -X utf8 verify.py --rebuild
~~~

To edit the papers in a separate working copy, regenerate plots using python -IBO figures.py and typeset using python -IB build.py Returning Downstream Memory. This writes diagnostic files that will change the inventory.

## Fresh Lean build

With Lean 4.19.0 and an existing built Mathlib checkout at c44e0c8ee63ca166450922a373c7409c5d26b00b, run the command below from the extracted root. The script imports modules in dependency order into a fresh temporary directory and checks the selected axiom reports. The full build is separate from the default verifier.

~~~sh
python -IBO -X utf8 evidence/rebuild_lean.py /absolute/path/to/mathlib
~~~

| Paper | Modules in build order | Selected declarations |
|---|---|---:|
| 03 | BlankReturn, ReturnRing, InverseBlank | 26 |
| 04 | Counterfactual, LineRule, Witness, Identification, Boundary, Moving | 33 |
| 05 | Crossed, EdgeProof, DecoderCheck, PulseCertificate, Allocation, LateSign | 47 |

The 106 reports cover specific results, including auxiliary ones. Read the hypotheses of each theorem. There is no end-to-end formal verification of all three manuscripts.

## Lattice computation and animated plot

The evidence directory contains the three C programs, recorded guest excerpts and host checks. Each C source supports a hosted build with -DHOST. The guest headers and terminal status are outside the host program's output. The packet does not bundle the virtual machine. The downstream and cross excerpts predate this article pass. The recorded plot-data run on PCP-OS produced 1,928 rows. The host replays the local rule independently and checks each exported bit. The transit CSV concerns the second family, while the animated plot concerns the first.

From a separate writable output folder, use the commands below to regenerate MP4s at 1080p and 720p. The second command also works on the supplied pair of videos. Both are silent, 24 frames per second, 1,006 frames. The checker decodes every frame and compares seven against new calculations of the displayed panels. There are deliberate holds at the readings. Video time is not simulation time.

~~~sh
python -IBO /path/to/evidence/film_render.py --movie
python -IBO /path/to/evidence/video_check.py .
~~~

The host plotting program uses the recorded rows, Pillow, Matplotlib fonts and FFmpeg. The resulting animated plot illustrates a deterministic computation. Only the separate mathematical argument covers all future rows. These panels have no Relief dependency. Changing the display resolution adds no simulation data.
