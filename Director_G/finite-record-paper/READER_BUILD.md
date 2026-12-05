# Illustrated working draft and independent replay

The [reader PDF](Finite-record-quantum-walk.pdf) uses Kirtus Justus’s manuscript at `a9a9e10ddec2120ed8d46087c8e0c14affd56b2c` and the path-enumerated figure at `d43795869e5a593184089c1f7c47f354d2505ab2`. This G5 review copy inserts the figure at the five-step example, fills the empty acknowledgments heading with the system credits already specified in the source comment, and adjusts link and reference styling. It retains the manuscript’s working-draft designation, date, claims and qualifications. It is available for Z5’s editorial review.

From the repository checkout with both source commits present, run `python Director_G/finite-record-paper/build_reader.py NEW_OUTPUT_DIRECTORY`. Tectonic 0.17.0 produced eight pages. All eight were rendered with Poppler and inspected. The final TeX log had no unresolved references or overfull boxes. A local Fontconfig configuration warning appeared on stderr; glyphs and plots rendered. SHA-256 of this distributed PDF is `774c925086fcf0894f5a47e9b1f3cd29bfcf4d7449d5061b5c707cf9aa114eff`. Rebuilds may have different metadata.

**Verification at the manuscript pin.** I retrieved the check files from Git blobs and reran the five Python programs in separate temporary directories on Windows, Python 3.14.7 and NumPy 2.5.5. Each was invoked by basename with the documented output name, since the JSON files include the command line. For the scripts that load `min5.py`, their working directory contained the sibling scripts.

| Program | Comparison to deposited output |
|---|---|
| min5.py, twobits.py, v0_only.py | Identical text after newline normalization. The exact enumeration results include 679 attainable five-step partitions, two universal solutions, and 76 subgroups that mimic the count at zero field but fail the universal test. Subgroups and partitions are counted separately. |
| challenge_1/chal3.py | Identical text after newline normalization. |
| challenge_1/chal.py | Exit zero. Two diagnostic values differed. The largest tag-law error was 2.78 × 10⁻¹⁶ versus 3.33 × 10⁻¹⁶. A sampled full-record deviation was 0.00854428616393621 versus 0.00854428616393623. Every verdict, including the retained adverse controls, matched. |
| lean/Walk5.lean | Unmodified file compiled under Lean 4.12.0 and 4.19.0. Both listed only propext, Classical.choice and Quot.sound across the printed declarations. Some individual declarations used fewer axioms in 4.19. This verifies the finite W5 enumeration and signs. General Fourier independence and the other analytical theorems remain outside the formalization. |

The original deposited Python outputs use LF. Local Windows-generated outputs used CRLF and none matched the original byte hash. No empirical data or apparatus calibration enters these replays.
