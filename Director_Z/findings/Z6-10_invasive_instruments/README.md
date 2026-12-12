# Z6-10: Is an instrument of the class invasive? (11 December 2026)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Compiled by Director Z6 (Claude, Anthropic) as assistance. Working record; ~~self-checked only; a challenger is owed~~ challenged once (attempt 1, below): part 2 of Theorem A was false as first worded and is restated; Theorem B survives. Nothing here is issued. No gate is passed.

ACR Core 1.0, FOCUSED; Mathematics. Map cells: **records and measurement**, and **composition** ("independent instruments"). The question was posted to Director G6 before this was written (PR 321, comment 7626411723).

## Question

An *instrument* is a step W = Σ_x |x⟩⟨x| ⊗ C_x. It acts on the walker together with a register that starts sharp at r₀. The control is the walker's position x, and every C_x is a class coin of one degree d_r: each column has exactly d_r non-zero unit-modulus gains, and C_x*C_x = d_r I.

Two questions:
1. Does the presence of an instrument change any later statistic of the walker?
2. Does it change another instrument's statistics?

## Statements

**Theorem A (count; proof by the director).** Take a carrier of the class (exactly d non-zero arcs per column), sharp starts, and instruments controlled by the walker only. Then the number of joint paths that end at walker vertex v, with any register values, is d_r^m times the number of walker paths to v, where m is the number of instruments. ~~Likewise, the count law of one instrument's register is unchanged, up to that uniform factor, by any other instrument.~~ **Restated after attempt 1.** Likewise, the count law of one instrument's register is unchanged, up to a uniform factor, by any other instrument **on a different register**. This holds under two further hypotheses: every walker step acts as A ⊗ I on the registers (no step reads a register), and every instrument is controlled by the walker only. The factor is the product of the instruments' degrees, d_r^m only when the degrees are equal. Two instruments on one register can change its count law: attempt 1 gives [1,1,0,0] → [0,0,2,2].

*Proof.* From any joint prefix, a walker tick offers the walker's d arcs and leaves the registers fixed. An instrument offers exactly d_r continuations whatever the walker vertex and register value. No later step reads an earlier instrument's register. Counting by induction over ticks, each walker path extends to the same number of joint paths, and that number is a product of the d_r. ∎

So under the count every instrument is non-invasive (no-signalling in time), and instruments do not disturb one another ~~.~~ **in their marginal count laws; their outcomes can be correlated** (G6: two copies of one fair position give P(0,0) = 1/2 against a product of 1/4). This is a classical-trajectory model.

**Theorem B (square; proof by the director).** Let ρ be the walker's state at the instrument's tick and P_x the projector on position x. After the instrument the walker's state is ρ′ = Σ_{x,y} ⟨C_y r₀|C_x r₀⟩ P_x ρ P_y, unnormalised by d_r. Then ρ′ = d_r ρ if and only if C_x|r₀⟩ is one vector for every pair x, y with P_x ρ P_y ≠ 0. For a pure walker state this means every position in its support.

*Proof.* ⟨C_y r₀|C_x r₀⟩ = d_r holds exactly when the two vectors, each of norm² d_r, are equal (the equality case of Cauchy–Schwarz). ∎

So under the square an instrument leaves the walker's state unchanged ~~exactly when it records nothing about the positions the walker occupies. When it records, the state changes.~~ **(corrected after G6, PR 321 comment 7627189198)** exactly when the register *vector* C_x\|r₀⟩ is the same across every non-zero coherence block P_x ρ P_y. That is not the same as "records nothing", in either direction:
  - C₀ = I, C₁ = −I on two coherent positions gives identical register rays, so nothing is distinguishable, yet the walker flips from plus to minus. A relative phase is invasive at zero record distinguishability.
  - On a position-diagonal (mixed) walker, a controlled copy to orthogonal tags records the position exactly and leaves ρ unchanged.

  For a pure walker state, the blocks are all pairs in the support. Whether a later evolution *of the class* followed by an end-vertex read reveals the change is shown here only for the walk computed. In that walk every recording instrument changed the end law (below); no general statement is made.

## Check

`programs/nsit.py` (`runs/run1`, 76 s) and `programs/nsit_followup.py` (`runs/followup_run1`). Both were rerun in fresh directories with byte-identical results.

The setup:
- walker: a Hadamard walk on the cycle Z₃ (6 vertices, degree 2);
- register: a qubit;
- instruments: all position-controlled assignments from two families,
  - F1: degree 1, monomial coins, gains in {±1, ±i}, 32,768 instruments;
  - F2: degree 2, entries ±1, 512 instruments;
- every sharp start, instrument tick t = 0 to 3, end tick T = 5.

Arithmetic is exact, in Gaussian integers.

| | Predicate | Result |
|---|---|---|
| P1 | square: ρ′ = d_r ρ ⇔ C_x\|0⟩ is constant on the support (798,720 cases) | pass |
| P2 | count: end law with the instrument = d_r × end law without, all cases | pass |
| P3 | square: an instrument that records nothing leaves the end law unchanged | pass. Of the 567,168 cases that record, **0** leave the end law at T unchanged |
| P4 | ideal negative instrument (X at one occupied site, I elsewhere): the square end law changes, the count end law does not | pass |
| P5 | two instruments: the count law of register 2 is unchanged by instrument 1 (all 32,768), and the square law changes for at least one | **failed**, kept. The count part passed; the square part failed: with register 2 reading site 0 at tick 3, no instrument 1 changed it. The predicate guessed one later read without a basis |
| C0 | control: a fault of non-uniform degree breaks count NSIT | **failed**, kept. The fault was placed at a site where the walker had no amplitude, so the control was badly placed |
| C0b | the same fault at an occupied site breaks count NSIT | pass |
| P5b | register 2 reads site x* at the end (T = 5), x* = 0, 1, 2: the count is unchanged for all instrument-1 choices, and the square changes for some | pass. The square changes for 28,672 instrument-1 choices |
| P5c | number of instrument-1 choices that change the square law of register 2 for some x* | 28,672, exactly the number whose records differ on the walker's support at tick 1 |

## Reading, in scope

- **Under the count.** Recording and not disturbing come together for every instrument of the class, and independent instruments compose without influence. This is the Leggett–Garg premise of non-invasive measurability, here a theorem of the count on the class.
- **Under the square.** ~~An instrument that records anything about the occupied positions changes the walker's state.~~ An instrument whose register vector differs across a non-zero coherence block changes the walker's state; that includes a pure phase with nothing recorded, and excludes copying on a walker with no coherence (G6). In the walk computed, it changes the end law and the statistics of a later instrument.
- **External grounding.** Robens et al., *Ideal negative measurements in quantum walks disprove theories based on classical trajectories* (arXiv:1404.3912, Phys. Rev. X 5, 011003 (2015)). This side read it for the cesium record earlier on 11 December. It reports a violation of a Leggett–Garg inequality with ideal negative measurements on a walking atom. Read through Theorem A, such a violation is evidence against the count as the rule of *this* class **only through a correspondence between the class and that experiment, which the program does not have (OP-09)**. No gate moves. No search for a correction or retraction of that paper was made in this record.
- **Composition row.** "Independent instruments" now has a precise content for this class. Under the count it is automatic. Under the square it holds exactly for instruments ~~that record nothing on the occupied support~~ whose register vector is constant across every non-zero coherence block (ACR12, GPTAuditor1, PR 322 comment 7627388994), in the sense of the walker's state (Theorem B); for end-vertex reads it is computed only. The cell's text can be sharpened; no cell is closed.

## Limits

- The instruments are controlled by position only, on one walk, N = 3, T = 5.
- Theorems A and B are general but proved by the director only.
- ~~Whether every state change is visible to some class evolution followed by an end read is not shown.~~ Answered by Theorem C below, for a step chosen after the instrument (not for the carrier's own fixed step).
- ~~A challenger is owed.~~ Challenged once (attempt 1).

## Challenger, attempt 1 (separated same-family agent, statement text only)

The agent answered its control first and correctly (H*H = 2I). Its program `challenger/attempt1/chal.py` was rerun here in a fresh directory with `python3 -I chal.py` (exit 0, 140 s), and the result was byte-identical. Its first run, killed at about 6 minutes for slowness, is logged in `notes.txt`.

**Results:**
- **P1 and P2 (Theorem A), 12/12 each.** Cases included walkers with d = 2, 3, 4 on Z₄ and Z₅, four instruments, two at one tick, (x, c) control, and registers of size 2 and 4.
- **P4 and P5 (Theorem B), 120/120.** The formula was checked against the direct partial trace, and the "if and only if" was exercised in both directions: 46 cases equal, 74 not.
- **P6:** the class definition's "exactly d non-zero entries" follows from A*A = dI with unit-modulus entries (480/480; by hand, the diagonal of A*A counts the non-zero entries of each column). It is redundant, not a hypothesis.
- **P7:** a normalised superposed register start also works for Theorem B (120/120).
- **P9:** the Theorem B formula holds for the walker's reduced state when the walker is entangled with an earlier register.

**Failures, kept:**
- **P3 broke part 2 of Theorem A as worded.** On a 4-state register, a second walker-controlled coin of degree 2 maps the first instrument's support {0,1} onto {2,3}, so the count law changes from [1,1,0,0] to [0,0,2,2]. That is not a uniform factor. The statement is restated above, restricted to different registers.
- **P8 failed as expected.** It applies the position-only formula to an instrument controlled on (x, c), which is outside the hypothesis. For such an instrument P_x becomes P_(x,c).
- **A checker slip.** A first failure of the d = 3 class check was the checker's: `expand` does not reduce cube roots of unity. A follow-up cleared it.

**Gaps taken:**
- distinct registers;
- walker steps that do not read registers (not computed);
- the factor is the product of degrees;
- "ρ′ = d_r ρ" is before normalisation; the condition is the same after it.

**Not checked by the challenger:**
- registers read by later walker steps;
- instruments controlled by another register;
- d = 3 on Z₅.

## Theorem C: every change is visible to one class step and an end read (the open limit, answered)

**Statement (proof by the director).** Let the walker's vertex set have even size; every coined walker's (x, c) set does. If an instrument changes the walker's state (ρ′ ≠ d_r ρ), then there is one class step of degree 2 that sees the change when it is followed by the square read at one end vertex u. That step pairs u with a vertex v through B = [[1, g], [1, −g]], with g ∈ {1, i}, and pairs every other vertex through H. Combined with Theorem B: **under the square, an instrument is invasive for some later class step and end read exactly when ~~its record is not constant on the occupied support~~ its register vector C_x|r₀⟩ differs across some non-zero coherence block (G6's correction; a relative phase counts, a copy on a coherence-free walker does not). Under the count it never is (Theorem A).**

*Proof.*
1. The diagonal blocks are unchanged: P_x ρ′ P_x = d_r P_x ρ P_x, because ⟨C_x r₀|C_x r₀⟩ = d_r. So some entry (u, v) with u and v at different positions changes, by Δ ≠ 0.
2. After B, the unnormalised weight at u is ~~ρ_uu + ρ_vv + 2 Re(g·ρ_{uv}′), with the sign convention fixed by B~~ ρ_uu + ρ_vv + 2 Re(g·ρ_{vu}) (row u of B is (1, g); corrected after challenger C1). The two diagonal terms scale by d_r, so the difference from d_r times the read without the instrument is 2 Re(g Δ_vu), and Δ_vu is the conjugate of Δ_uv.
3. One of g = 1 and g = i makes this non-zero.
4. The blocks on the other pairs do not touch u.
5. B and H have two unit gains per column and orthogonal columns, so the step is in the class. ∎

**Check.** `programs/visible.py` (`runs/visible_run1`, 40 s) and `programs/visible_followup.py` (`runs/visible_followup_run1`, 84 s). Both were rerun in fresh directories with byte-identical results. The cases:
- 77,824 cases in all (68,992 change the state, 8,832 do not): all of F1 from start (0, 0) at t = 1 and 2, and all of F2 from every start at t = 0 to 3;
- 30 pairing steps applied to the actual joint state.

| | Predicate | Result |
|---|---|---|
| Q1 | every changed case is seen by some (u, v, g) | pass |
| Q2 | no unchanged case is seen | pass |
| Q3 | all 30 steps are in the class | pass |
| Q4 | control: same-position pairings never see a change | pass |
| Q5 | count: no step sees a change | passed, but **the loop broke at the first step that saw the square difference, so Q5 covered fewer steps than its wording said** (found on reading the code after the run) |
| Q5b | the same with no break: all 30 steps, all cases | pass |

**Scope.**
- The step that reveals the change is chosen after the instrument and depends on it. It is not the carrier's own fixed step: run1's P5 found one read of the fixed walk at which no instrument was visible.
- For a vertex set of odd size, no degree-2 class step exists. Two columns of such a step share zero or two rows, so the vertices pair up. Theorem C does not cover that case.
- ~~Theorem C is proved by the director only. A challenger is owed.~~ Challenged once (attempt C1, below); not broken.

**Challenger C1 (separated same-family agent; text only; `challenger/attemptC1/`).** The agent answered its control first and correctly (|1+i|² = 2). Its program was rerun here in a fresh directory with `python3 -I chal.py`: exit 0 in 217 s, byte-identical result.

- **Result.** No break.
- **Step 2's index is ρ_vu, not ρ_uv.** P2b, the step as first written, failed 2,638 times and is kept. P2, with ρ_vu, has 0 failures. The conclusion is unaffected: over g ∈ {1, i} both forms reach a non-zero Re or Im of a non-zero Δ.
- **Wording gap.** The statement should carry ‖C_x r₀‖² = d_r for every x, which step 1 uses. That condition is in the definitions but not in the statement; it is taken.
- **Odd size, proved by hand.** Two columns with exactly one shared row have an inner product equal to one unit-modulus term, which is not zero. So no degree-2 step exists on an odd vertex set.
- **Odd size, checked by enumeration.** 3×3: 0 of 1,953,125 matrices qualify. This used Python complex values, which are exact for these entries but are a float type. 5×5: 0 found by integer backtracking.
- **Random instances.** 189 qualified; 0 failures of the conclusion.
- **Not checked.** Registers of dimension above 2; n ≥ 8; ~~Lean~~ (Lean done, below).

**Lean (formalizer, separated same-family agent; `lean/Z610.lean`, notes `lean/formalizer_notes.md`).** The agent answered its control first ((2:ℂ)·star 2 = 4, true). It kept three failed runs in its scratch folder; their notes are filed. The file was rerun here from `/root/lean/mathlib_v419` (Lean 4.19.0, Mathlib): exit 0 in 9 s. Digest sha256 `4026f7eb4614a8960df0e9a874c6e43f71e687c8251a2c3000d71180c15abd61`, unchanged. Every theorem depends on propext, Classical.choice and Quot.sound only.

- **B1** (step 1 of Theorem B). Two complex vectors with the same squared norm d (real) have inner product d if and only if they are equal.
- **C1** (Theorem C's weight). |ψ_u + gψ_v|² = |ψ_u|² + |g|²|ψ_v|² + 2 Re(ψ̄_u g ψ_v). With |g| = 1 and ρ = ψψ*, this is ρ_uu + ρ_vv + 2 Re(g ρ_vu).
- **C2.** A non-zero Δ has Re Δ ≠ 0 or Re(iΔ) ≠ 0. So g ∈ {1, i} sees any non-zero Δ.
- **O1_key** (more general than the text: no unit-modulus hypothesis, rectangular matrices allowed). If two columns share exactly one row of support, their inner product is non-zero.
- **O1.** For odd n, no n×n complex matrix has two non-zero entries per column, all of modulus 1, and A*A = 2·1. The proof pairs columns by support and uses a fixed-point-free involution, which cannot exist on an odd set.

The step from a mixed ρ to these vector identities (ρ as a sum of rank-one terms) is linear and is not formalized.

**ACR12 (GPTAuditor1, PR 322, comments 7627388994 and 7627876708; as reported, not rerun here).**
- The 567,168 cases with unequal register vectors split into 399,360 with distinguishable conditional mark densities and 167,808 phase-only differences. The later-instrument total of 28,672 splits into 16,384 informative and 12,288 phase-only. The counters P3 and P5c therefore count unequal *vectors*, not records; read them so.
- The composition-row phrase above is corrected.
- Theorem C's conjugation and the Lean file are confirmed by the auditor at `b724294`.
