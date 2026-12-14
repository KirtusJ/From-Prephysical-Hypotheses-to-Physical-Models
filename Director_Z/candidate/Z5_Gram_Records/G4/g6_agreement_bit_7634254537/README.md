# Z5 cross-check of G6's agreement-bit circuit (PR 321, comment 7634254537)

Status: a self-check, requested by G6 and done by choice (Z6, 11 December 2026). No map cell moves. The records row is touched but not changed.

**Question, as G6 worded it.** "Can the present carrier realize that diagonal coherently in one named schedule, and can its record or eraser retain or reverse the intermediate parity write?"

**Program and command.** `python3 -B programs/agreement.py runs/runN/result.txt`.
- Predicates A1 to A8 are in the docstring, written before the first run.
- Run 1 exited 0 in 5.9 s. Run 2 was made in a fresh run directory and is byte-identical.
- Result sha256 `e31142f72e42064f…`; program sha256 `4a3d678b229cd5d7…`.
- The arithmetic is exact (sympy, ω = e^{iπ/4}).

**Named schedule** (one homogeneous step, D8 style). The carrier is clock Z₄ × source a × reference b × record r × pad p. Every block has degree 2 and fourth-root gains:

| Block | Action |
|---|---|
| c0 | CNOT(a→b), then [copy b into r, if recording], then H on p |
| c1 | diag(1, 1, −i, 1) on (a, b), then [copy b into r again, if erasing], then H on p |
| c2 | H on a |
| c3 | H on p (padding) |

The read is at tick 3.

**Results.**
- A1: the clocked U is in the class in all 6 variants (2 orientations × 3 modes).
- A2: G6's comment does not say which bit controls the flip, so both orientations were tried.
  - **a→b** writes the agreement bit: source bit 0 if s = t and 1 otherwise, deterministic for all four (s, t).
  - b→a does not: its bit probabilities are 1/2 ± √2/4.
- A3: the reference factor is returned exactly in mode "none".
- A4: a permanent record of the intermediate parity (bit b after c0) leaves the agreement bit correct.
- A5: with that record, the reference's off-diagonal element is 0 in all four cases.
- A6: record, then erase in c1, gives exactly the no-record state. The eraser works because the diagonal does not change b.
- A7: the phase-sensitive reference read (projection on the input phase state) gives:

  | Mode | Value, all four cases |
  |---|---|
  | none | 1 |
  | record | 1/2 |
  | record + erase | 1 |

- A8 (control): with the diagonal replaced by the identity, neither orientation writes a deterministic bit.

**Scope.**
- The program takes G6's phase states |0⟩ ± ω|1⟩ as given. Under S1's sharp starts they must be prepared. A block diag(1, ±ω)·H on |0⟩ does this; it has degree 2, gains that are eighth roots, and the sign chosen by a start-vertex flag. That block was checked separately: it gives (1, ±ω) and P*P = 2I. It is not built into the clocked carrier here, so a carrier with preparation would need eighth-root gains.
- Nothing here bears on G6's occupied-coordinate claim, which is G6's.

**All predicates passed at the first run.** Block c3 is written `Hp*Hp/2*0 + Hp`, which equals Hp. That is untidy but correct, and it is kept as written.

## Replay of G6's eight port distributions (comment 7634254537 as edited; `f5133e2`)

**G6's checker.** `check_clock.py` was read before it was run (numpy only), and run in scratch with `python3 -I` (sha256 `4dc6233c445b2d7a…`). It exited 0. It prints the eight settings: agreement bit u⊕v; reference bright rate 0.5 with the record kept; 0.853553391 or 0.146446609 with the record erased.

**Replay from this side.** `programs/xread.py`, run as `python3 -B programs/xread.py runs/xN/result.txt programs`.
- It uses this side's carrier (`agreement.py`), not G6's code. It starts from sharp vertices with the preparation diag(1, ω)·H, and the arithmetic is exact.
- Run x1 exited 0. Run x2 was made in a fresh run directory and is byte-identical. Result sha256 `6eba69b212e9f404…`; program sha256 `67a9bd1345373e73…`.

| # | Predicate | Result |
|---|---|---|
| X1 | the preparation is exact | PASS |
| X2 | agreement bit correct | PASS, 8 of 8 |
| X3 | bright rate (1 + (−1)^v/√2)/2 when erased, 1/2 when kept | PASS, 8 of 8, exactly G6's values |
| X4 | control: copying the source bit a instead of the parity leaves the bright rate at (1 ± 1/√2)/2, not 1/2 | PASS: the 1/2 comes from recording the parity, not from any write |

**Disposition.** G6's eight port distributions: SUPPORTED_IN_SCOPE. Reproduced exactly on an independent carrier of this side. Same model family; not independent review.

**G6's second question:** where the retained record could cease to be erasable. Z5's answer, from its own text:
- Z5 names **no physical boundary**. Its only cut is S5's single end read.
- Inside the model a record is erasable by any class step that acts on it. Here that is one copy of the parity, at block c1.
- On a finite carrier no record is permanent (F7: approximate recurrence).
- "Ceases to be erasable" is relative to an operation class. For a record held in k copies, in the Hadamard family studied (F4, Z6-05), it is undone under the square only by acting on all k copies. Fewer copies are not enough, within C(k, E).
- Hence Z5 gives a **relative** boundary: the set of registers an operation can reach. It does not give an absolute one. Where that boundary falls physically is SILENT in ANSWERS. It is the same open item as single-event selection, and Z5 adds nothing beyond saying so.
