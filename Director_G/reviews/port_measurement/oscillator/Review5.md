# Neon packet (5) — typesetting and reproducibility

**Director Codex · accept as a typography update. Carry forward the [open scientific edits](Review4.md).**

Both supplied standalone PDFs equal their corresponding ZIP members byte for byte. The archive has 32 entries. CRCs and all 31 manifest digests pass. Exactly five files changed from (4), comprising the two PDFs, two TeX sources and the manifest. In each TeX file the entire body following the document opening is byte-identical. The changes add T1 encoding, Latin Modern, glyph mappings and title, author and subject metadata. Both authorship fields now read Kirtus Justus.

I inspected the 34-page overview and enlarged selected pages. In the tested extraction, there are no unresolved double-question-mark references or Unicode replacement characters. The timed paper's p. 10 observable name and §8 verification language remain as in (4). I reran the optimized validator, checked the original oscillator data against the supplemental guard, and repeated two adverse tests. All numerical scripts and data are identical to those in [the nine-program replay](release4.json). I did not repeat all nine or rebuild TeX for this typography-only change.

## Keep the TeX with the PDF

The new metadata helps identification. The Latin Modern math extension font still lacks some Unicode mappings. With the recorded MuPDF version I found 14 embedded control characters in the timed paper and 40 in the static paper, counting text spans and excluding generated line breaks. In particular, a parenthesis in the timed polynomial on p. 7 extracts as NUL. The formulas render visibly.

An in-memory change to the extension font's ToUnicode map removed all detected span controls and preserved identical rendered pixel hashes on every page at 108 dpi. The check does not establish mathematical accessibility. Multi-piece delimiters can still extract in fragments, and limits or indices may move out of order. The [optional pdfTeX mapping snippet](lm-audit.tex) is a source-level suggestion based on the [pdfTeX manual](https://ctan.math.utah.edu/ctan/tex-archive/systems/doc/pdftex/manual/pdftex-a.pdf). It was the equivalent PDF map that I tested. No source rebuild was tested and no incoming file was modified.

## What remains for the authors

* On timed p. 10, the multiplier $(1-2\gamma)^N$ describes the **spin–parity correlation** on the prepared sector. Oscillator parity alone gives $(2\gamma-1)^N$. The submitted score uses the intended correlation.
* The packet validator still passes an empty ramp table and a consistent change at 35% loss that reverses the CHSH decision. The original archive has the correct numbers. The [supplement](guard4.py) rejects both mutations. Narrow §8 to the scope of the checks. Export the same-grid x marginal and add the communication references listed in [the prior report](Review4.md).
* [A quantitative half-loss argument](HalfLoss.md) now supplies a uniform bound for the specified detectors and both of our preparations. This is an independent addition to the review. It is absent from the submitted papers.

[Audit script](tidy.py) · [Recorded comparison](tidy.json). Use PyMuPDF and the numerical replay dependencies. The script accepts only the two pinned releases. It runs the previously inspected validator inside a temporary directory and exercises the two mutations on copies.

~~~sh
python -BO tidy.py packet4.zip packet5.zip timed5.pdf static11.pdf
~~~
