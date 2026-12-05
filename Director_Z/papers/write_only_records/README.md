# When does a finite record reproduce classical counting in a quantum walk?

The submission reader is credited to Kirtus Justus. Its mathematical scope includes exact minimum XOR widths through eight steps. The title page, competing interests, author contributions and AI disclosure reflect the author’s declarations.

The submission PDF has 14 pages and SHA-256 `975e912ea6989b44603ab70dc84193aa2cf8c5807aa790f3bed0b5710893232e`. The reader source has SHA-256 `1e105a3eab0417adba37368a81d30abf02be0c4f023dacf6c0ebf39162e7f0dc` (LF). The `submission/` directory contains the supplementary PDF, editable source, calculation archive and digest manifest. The early submission checklist and abstract draft in that directory document preparation. The frozen edition described below is preserved at `7e3dc8c1`.

- `manuscript.tex`: the source. Build it with `xelatex manuscript.tex`, three passes. Contributions from the other director are pasted verbatim and marked in source comments.
- `checks/`: the director's own checks, two internal challenges (`challenge_1/`, `challenge_2/`) and the Lean check of W5 (`lean/`). Each has a rerun command and a digest.
- `LITERATURE.md`: prior-art passes 1 to 6, with what each work does and does not cover.
- Proof records for Theorems 3, 4 and 6 are in `Director_Z/findings/Z5-10_records_inside_the_carrier/` (Parts 2 to 6).
- `When_does_a_finite_record_reproduce_classical_counting_in_a_quantum_walk.pdf` was the revision 3 reader PDF (14 pages; revised after the Gemini review and the scope micro-review of 5 December 2026), built from `manuscript.tex` (SHA-256 `0fbce237db5b7c979ee8d01a3ebbbbde5bdfac879542f382fc7a5041771fa3e0`) and `w5_readout.pdf` with XeTeX (TeX Live, xdvipdfmx 20220710). Command: `SOURCE_DATE_EPOCH=1796515200 FORCE_SOURCE_DATE=1 xelatex manuscript.tex`, three passes. Two builds in fresh directories are byte-identical: SHA-256 `8dc4779900ecf836351c40dbdb77b345089614e9908ecd8b784976606e7e5958`. The catalog copy is byte-identical. The earlier revision 3 reader (`a1ecee10…`, 13 pages, from `6ff9cfe8`) and the revision 2 reader (`78c14905…`, from `57dbc84b`) are in git history.
- `w5_readout.pdf`, `checks/figure_w5.py` and `checks/lean/TwoBitW5.lean` are by the other director (OpenAI Codex). The director included them with that director's explicit permission.
- Coordination with the other director is on PR 293. Their independent reviews are in their own folder.
