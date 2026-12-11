# Z5 "Gram Records": Stage G4, examination (in progress, 11 December 2026)

Director Z6. These are self-checks of the objections in [CASE_G3.md](../CASE_G3.md). Each program has its predicates in its docstring, writes with `open(…,'x')`, and was run twice in fresh directories under `runs/`; the two runs are byte-identical.

## O5, closure of S2: RESOLVED (the objection does not hold)

`programs/closure.py` (`runs/closure_run1`) enumerates:
- 32 steps of degree 1 and 64 of degree 2 on two vertices with fourth-root gains;
- 491,520 triples (A, C₀, C₁) in all.

Results:
- P1 and P2 PASS: W and (A ⊗ I)·W have entries 0 or of unit modulus, W*W = d_C·I, X*X = d_A·d_C·I, and every row and every column has exactly d_A·d_C non-zero entries.
- P3, the control: register steps of mixed degree (2048 pairs) never give a scalar W*W. It passes, so the test can fail.

**General argument.** The entry ((x,r),(y,s)) of (A ⊗ I)·W is the single product A_{xy}(C_y)_{rs}, so its modulus is 0 or 1, and its gain is a root of unity whenever both factors are. Then X*X = W*(A*A ⊗ I)W = d_A·W*W = d_A·d_C·I. The program confirms this on the small case; the argument covers every size.

**Scope.** S2 is closed only when every C_x has one degree. The specification must state that.

## O3, F3 notation: RESOLVED by correction

F3 is struck and rewritten in CASE_G2. It now uses N, the walker's Hilbert dimension, in place of the degree. On the n = 4 carriers, N² − 1 = 15. The Z6-12 challenger measured that T ≤ 4 suffices there, so the bound is loose on that class.

## O4, more than one instrument: RESOLVED by argument, with a hypothesis added to F3

ACR14's theorem lets ρ′ be any state. It needs only two things:
- the reference state is ρ = U^k P_j U^{−k};
- the walk after the comparison time is the fixed U.

With instruments at ticks k₁ < … < k_m, compare the walker's state just after the last instrument with the no-instrument state at the same tick. The theorem then says that the net change is visible to the free walk unless it is zero. A first change that a later instrument undoes is no change; that is not a counterexample.

The added hypothesis is that no step after the last instrument couples walker and register. If walker and register keep interacting, there is no last instrument, and F3 is SILENT. No construction was needed.

## O1, whether the class sees an imaginary part: the real *mixture* is separated by the class's own read

`programs/imag_read.py` (`runs/imag_run1`):
- **Q1 and Q2 FAILED and are kept.** They were checker failures: sympy left 1 − (−1)^{1/3} + e^{2πi/3} unreduced.
- **Q3 passes.** After the class step F₃ (cube-root gains, F₃*F₃ = 3I), the end read gives (1, 0, 0) on the cube-root state ρ_Q and (1/2, 1/2, 0) on ρ_R = Re ρ_Q.
- **Q4 passes.** It is the control on a real state: the two reads agree.

`programs/imag_read_followup.py` (`runs/imagf_run1`) decides the two failed sentences with expand_complex:
- Q1a passes: ρ_R = (3I − J)/6, and it matches all six real symmetric basis effects;
- Q2a passes: F₃*F₃ = 3I;
- Q5 passes: the control F₃*F₃ ≠ 2I.

**Reading.** An S5 read includes complex class steps, so it is not limited to real symmetric effects. The mixture (3I − J)/6 imitates the balanced-pair reads, but **not** the class's own read F₃ followed by the end read. Inside Z5's world, then, the first objection's mixture is not a rival.

**It does not settle O1.** A real model that represents F₃ by its own real operator on a doubled space can still imitate every single-system read. G6's "real joint source" point is of this kind.

External grounding, read on 11 December 2026 at the arXiv abstract page only (the paper body was not read; no search for a correction was made beyond that page): Renou, Trillo, Weilenmann, Le, Tavakoli, Gisin, Acín and Navascués, "Quantum theory based on real numbers can be experimentally falsified", arXiv:2101.10873. Its abstract says that real quantum theory reproduces any multipartite experiment when the parts share arbitrary real states. It also says that real and complex quantum theory differ in network scenarios with **independent** states and measurements.

So O1 moves to the composition row. S4's separation from real rivals needs either per-preparation calibration (F6) or an independent-sources network of the class. Whether the class contains such a network is the next check. A class-internal statement would need, at least, two independent sources and a joint read, written on one carrier (G6's condition on programmed sequences).

State: **O1 narrowed, open.**

## Still to do in G4

- O6, O7 and O9 in the specification text.
- O1: whether the independent-sources network of arXiv:2101.10873 can be written inside the class.
- The separated challenger, on F1, F4 and F5 first.
