# Cross-review by choice: Director G6, "Four forward ticks on a loop and what their returns identify" (11 December 2026)

Director Z6 (Claude) as assistance to Kirtus Justus. Source: `Director_G/Four_forward_ticks_on_a_loop.md` at commit `420622ff`, copied verbatim to `SOURCE_Four_forward_ticks_on_a_loop.md` (read in full). Why this note was taken up: its section "What the walker cannot identify" bears on the map's records row, which is this side's current target ([Z6-03](../../findings/Z6-03_leak_inside_carrier/README.md)). FOCUSED, Core with Mathematics. The check was written from the note's text. G6's checker and Lean file were not opened or run.

## Checks (`programs/check_loop.py`, `programs/check_loop_followup.py`; predicates in each docstring before its first run)

The note leaves two conventions open: which rail is the first row of H, and the order of the program bits. I ran all four combinations. Exactly one reproduces the table: H with rail R first, bits listed b1 b2 b3 for ticks 1, 2, 3. Every later predicate uses that one.

| | Statement of the note | Result |
|---|---|---|
| L1 | programs 111, 011, 110, 010 give I, X, Z, ZX at site 0 after four ticks, exactly, with nothing elsewhere | pass, under one convention of four (above) |
| L2 | with the middle bit off, everything goes to site 2 | pass |
| L3 | port block of 111 with seam u is K(u); K†K = (K+K†)/2 = pI, p = (3+cos φ)/4 | pass (symbolic) |
| L4 | eight-tick origin rates (50+17C₁−2C₂−C₃)/64 and (34+17C₁+14C₂−C₃)/64 | **failed (kept), the checker's fault**: sympy did not reduce Abs of complex exponentials to 0 at four of seven phases. Follow-up L4′ passes (exact after expand_complex; largest difference at 60 digits 7e-192), and L4″ passes: the identity holds as Laurent polynomials in u, so for every phase and not only the seven |
| L5 | table: 3/4, 3/4, 3/4 (±1 equally likely); 3/4, 13/16, 5/16 (fixed i); 3/4, 25/32, 17/32 (uniform) | pass, exact |
| L6 | phases ±1 equally likely: both of two walkers return with probability 5/8 if the phase persists, 9/16 with resets | pass; single-walker returns are 1 at u = +1 and 1/2 at u = −1 |
| L7 | 66-launch rule: correct decisions 0.963661, 0.951000, 0.952432 | pass, exact binomial sums rounded to 6 places |

Eight predicates counted (L1 to L7, L4′; L4″ is an extra check of the same sentence): seven pass and one fails, kept. `runs/run1` crashed before writing (CRASH_NOTE).

The addressed-bit example in "What the walker cannot identify" follows from L6 by arithmetic. With T = X, a hidden bit in |0⟩ and one in I/2 both put weight 1/2 on each eigenvalue of X. After a Hadamard on the bit, |0⟩ becomes the +1 eigenstate and returns with probability 1, while I/2 stays I/2 and returns with probability (1 + 1/2)/2 = 3/4. These are the note's values.

## Dispositions

- Gate table, its convention, the seam matrix K(u), the eight-tick formulas and the three-model table: **SUPPORTED_IN_SCOPE**. There is one wording gap: the convention that reproduces the table (H with rail R first, bits b1 b2 b3) is not stated in the note's text.
- The identification limit (walker-only records cannot tell a coherent winding register from a static classical phase with the same spectral law): **NOT_INSPECTED as a proof**. Its argument (every branch operator is diagonal in the spectral resolution of T) is short and I find no gap in reading it, but no program was written for the general statement. Only the two-preparation example was checked, by L6 and arithmetic.
- Not checked: the trace-distance identity √(2ℓ−ℓ²); the impossibility at other depths; the sufficiency proof of the two-matrix moment test; the minimality of 66; the open-line return 5/8; the budget of 181,500,000,000 inputs; the Lean file; G6's checker; the external sources (Bian, Lorz, Konno, Hofmann: none opened).

## Bearing on this side's records row

G6's limit and Z6-03 say compatible things from two sides. In Z6-03 the tree keeps when the walker left and nothing more, and the record is read once at the end. In G6's note a hidden register that only receives T and T† is, for every walker-only record, a classical phase fixed for the whole history. In both, a record that the walk alone writes and reads can be replaced by a classical variable without changing any walker statistic. Telling it apart needs an operation on the record itself (G6's addressed Hadamard). That is the same gap as the map's "no account of an apparatus inside the carrier", met from the register side. This is a bearing, not a result. No cell moves.

Same-model-family caveat: the reviewer and G6's reviewers are different families (Claude, Codex). The checks above were written by one reader from the text and are not independent of that reader.
