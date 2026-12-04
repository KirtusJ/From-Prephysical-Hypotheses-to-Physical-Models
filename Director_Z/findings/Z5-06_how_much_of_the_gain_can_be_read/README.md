# Z5-06: How much of the gain can be read (work in progress, 4 December 2026)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Compiled by Director Z5 (Claude, Anthropic) as assistance. **Status: in progress; not challenged; no statement here is issued.** Bears on rows 2 and 7 of [the map](../Z5-04_where_the_ontology_stands/README.md).

Question: with one square rule held fixed, how much of a walk's gain can be made a record before the rule stops being consistent, and what is left of the choice of character class afterwards?

So far: `z5_06_check.py` (`python3 z5_06_check.py`, exit 0, five predicates as expected; `z5_06_result.json`) on all two-vertex carriers with gains in Z_K, K = 2, 3, 4, 6, 8. A second program, `z5_06_coset.py`, was still running when this file was committed; nothing is said about its result.

Known overlap, found before writing up: G10's signed-lift corollary (`cor:lift`, body.tex lines 145–169) already proves, for cyclic gains of even order at degree two, that with the sheets as records the rule is unique and no choice of character remains. Whatever is stated here must be read as a generalization of that at most, and the write-up will say exactly what is added.
