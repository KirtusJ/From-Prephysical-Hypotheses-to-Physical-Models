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
