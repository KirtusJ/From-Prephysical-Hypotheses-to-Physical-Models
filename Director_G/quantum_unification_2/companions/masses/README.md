# Two intermediate Pati–Salam scenarios

[Working manuscript F0](archive/F0/Masses.pdf) · [TeX](archive/F0/Masses.tex) · [Qualifications and extensions](Review.md) · [Replay instructions](../README.md)

This preserves the exact file submitted for review, SHA-256 `341f7d6e38b01c02681b2796755e52616fcef9b1ade945eb8ede1aa77d5711c1`. The PDF covers two conditional breaking scenarios, the singular values of a block mass matrix, a bottom-to-tau test and a comparison of lifetime factors. The two scenario labels F1 and F2 in the paper refer to the symmetry assumptions. They are unrelated to the manuscript version F0.

Claude Fable 5.2 proposed the physical setup, explored the equations and bounds, supplied the register programs and drafted the text. OpenAI Codex supplied the general sharp mass theorem, formal mathematical argument in prose, independent arithmetic and guest applications, edited the text and checked the typesetting. The original manuscript's contribution statement gives further detail.

## What the files test

| Inputs and implementation | Question |
|---|---|
| [Register expressions and values](Registers.json), [fresh rational evaluator](replay.py) | Do all 97 evaluations and intermediate bank operations agree, including the later light-mass calculation? |
| [Gauge coefficients and uncertainty](Gauge.py) | Do the solved scales and the sensitivity to the alternative low-energy box follow from the imposed running and matching? |
| [Pair identities](Floor.py) | Are the quadratic factors correct for the reversing block and its odd midpoint? Can the larger half interfere with the ordered example? |
| [Exponential bounds](EXPB/check.py), [ratio](Ratio.py) | Do the fixed-point enclosures and an independent ball calculation agree on the scale and lifetime comparison? |
| [Power bounds](POWB/check.py), [input generation](POWB/suite.py), [critical factors](Sensitivity.py) | Do integer enclosures and exact rational powers yield the quoted limits? |

Each EVAL instruction assigns a fresh register using reverse Polish notation. Operators consume their left operand first in the written expression. BANK gives the sorted snapshot, CLEAR starts a new bank. The range-limited guest rejected an earlier oversized formulation before execution. The replacement calculation uses smaller fractions. The table stores the inputs and successful scientific outputs, without process or provider identifiers. The host checker works from those expressions and compares the returned fractions. Its success does not verify a physical field assignment. The separate native programs EXPB and POWB also carry their application source and measured returns.
