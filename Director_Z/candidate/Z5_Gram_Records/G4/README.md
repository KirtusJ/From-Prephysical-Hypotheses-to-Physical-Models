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

## O1, network form: a separation from real rivals with independent sources, written in single class steps (self-checked)

**Source.** Renou et al., arXiv:2101.10873, PDF read on 11 December 2026: main text pp. 4–5 and Supplementary Section E, which gives the sources, observables, functional T (E3) and Theorem 3. Theorem 3, as the paper states it: for any distribution with a real-quantum decomposition (E1), whatever the dimension, T ≤ 7.6605. That decomposition allows independent real sources, real measurements and shared randomness. The bound is the solution of a semidefinite program solved numerically (Mosek), and the paper says it is not known to be tight. It was not recomputed here, so it is used **as reported**. No search for a correction or erratum was made.

**Question.** Is there a network whose sources, joint read and local reads are each one class step of S1 with root-of-unity gains, followed by the end read, and whose T exceeds 7.6605?

**Programs** (`programs/`; every run is repeated in a fresh directory and the two are byte-identical):

| Program | Run | Predicates | Result |
|---|---|---|---|
| `network_T.py` | net_run1 | R1 FAILED, kept: the checker multiplied by p(b) twice. R2, R3 pass | not used |
| `network_T_v2.py` | net2_run1 | R1 (the paper's ideal 6√2 is reproduced), R2, R3 | sources Φ⁺, two-vertex reads with no rotation: max T = 6, 6.5, 4 + 2√2, 6.732, 4 + 2√2, 4 + 2√2, 4 + 2√2 at M = 4, 6, 8, 12, 16, 24, 48 |
| `network_rot.py` | rot_run1 | N1, N3 | over-approximation: a pole and a full great circle per party, any relative rotation. 400 Nelder–Mead starts give 7.7277; this is a sampled lower estimate of that supremum |
| `network_class.py` | cls_run1 | C1 FAILED, kept: the checker required degree 4, and a degree-1 V gives a degree-2 source. C2 passes | M = 8, every pair of 80 rotations: 7.656854… (exactly 2 + 4√2 = 7.65685424949…, by the challenger's exact recheck) |
| `network_class2.py` | cls2_M{8,12,16,24}_run1 | C1 corrected, C2. The rotations are reduced exactly to distinct effective observable sets, and the reduction agrees with the full M = 8 search | max T = 7.656854 (M = 8), 7.562178 (M = 12), 7.656854 (M = 16), **7.706742 (M = 24)** |
| `network_exact.py` | exact_run1 | E1 passes. E2 and E3 FAILED, kept: a checker interval filter, and a wrong control | exact T = **√(30 + 12√6)**, with minimal polynomial t⁴ − 60t² + 36 |
| `network_exact_followup.py` | exactf_run1 | E2a, E3a, E5 | T > 7.6605 decided in rationals: c = 7.6605² − 30 = 114733041/4000000, and c² < 864 = (12√6)². Control E5: 4 + 2√2 is not above 7.6605 |

**The configuration** (24th-root gains):
- **Sources.** Each is the class step (V ⊗ I)·CNOT·(H ⊗ I) or its mirror, applied to a sharp start. Its degree is 4 for a degree-2 V, and 2 for a degree-1 V (C1). Here V_A = H on Alice's half, and V_C = [[1, e^{iπ/4}], [1, −e^{iπ/4}]]/√2 on Charlie's.
- **Bob.** The Bell read: a class step, then the end read.
- **Alice.** X, Z and Y.
- **Charlie.** Six two-vertex reads: Z-type, and equatorial at multiples of π/12.

The value reached is T = √(30 + 12√6) ≈ 7.70674. That is above Renou et al.'s real bound by about 0.046, and below the complex maximum 6√2 ≈ 8.485.

**What this gives the case (CONDITIONAL).** Inside the class, under S3 (the square), there is a network of single class steps whose statistics no real quantum model with **independent** ~~sources~~ **product (E1) sources** (Renou et al.'s postulate (iv); sub-director grounding R13) can give. This holds if Theorem 3's numerical bound holds as reported. So S4's separation from *real* rivals needs no per-preparation strength calibration, provided the sources are independent.

**What it does not give.**
1. It says nothing against a real model with a **joint** source (G6's point; Renou et al. themselves say such models reproduce any multipartite experiment).
2. It says nothing about the count.
3. It is not a laboratory claim (OP-09).
4. A network is a programmed sequence of different class steps. Under S1's single homogeneous step it belongs to the class only once its clock and gates are written on one carrier (G6, 7629370923; Z6-08 Theorem 2). That is not done here.
5. M = 24 is the first of the tested values 8, 12, 16 and 24 that exceeds the bound. Smaller or other M were not tested, and minimality is not claimed.
6. Only one family was searched: Φ⁺-type sources rotated by one two-vertex step, the Bell read, and two-vertex local reads. Reads on larger carriers were not searched.
7. This is a self-check of this side. No challenger has run.

State of O1: **narrowed again, CONDITIONAL.** The independent-source real rival is separated inside the class at M = 24, conditional on the clocked writing and on the reported bound. The joint-source real rival remains open and is not separable by any network test of this kind.

### Challenger, attempt 1 (separated first pass, same model family; read back here)

The files are in `challenger/attempt1/`, with digests as reported and matched on copying. I reran them in a fresh directory: All four result files are **byte-identical**: `res_t24.txt`, `res_fam8.txt`, `res_ex8.txt` and `res_fam12.txt` (the last ran 2 minutes; my command's final `tail` call was malformed and gave exit 1 after every comparison had passed). The challenger answered its control first (12√6 = 29.3939).

- **Exact value: HOLDS.**
  - P0, a control: the paper's own setup gives exactly 6√2.
  - P1: T² = 30 + 12√6.
  - P2: T − 7.6605 > 0, decided exactly, with T² − 7.6605² = 0.7106.
  - Charlie's six observables were found independently.
- **Transcription: HOLDS.** (E3), Bob's labels (00, 01, 10, 11 = φ⁺, ψ⁺, φ⁻, ψ⁻), the ψ⁻ convention and the unnormalised T all match the PDF (v2, 27 December 2021). Theorem 3's wording is quoted in its report.
- **One difference: GAP (wording).** The paper orders Alice's settings Z, X, Y, and the configuration here uses X, Z, Y. Relabeling Alice's settings or Bob's outcomes turns a real model into a real model, so the bound applies to T under these labels, but neither this record nor the paper had said so. With the paper's order and the same sources, T is only 2√2 (P4). The record now states the relabeling.
- **The family was not defined in the brief: GAP.** The challenger took one matrix per source, acting on A or on C, required unitarity, and removed the global phase. That matches `network_class2.py`.
- **The M = 8 sentence: BREAKS as worded.** I had written "7.656854", and the exact maximum is 2 + 4√2 = 7.6568542495, about 2.5 × 10⁻⁷ above the printed figure. The challenger's F1 FAILED and is kept. The sentence is corrected above. Its substance holds: 0 of 6,400 pairs exceed 7.6605.
- **M = 12: HOLDS.** The challenger found 7.562178 (float) over 28,224 pairs, the same value as here.
- **M = 16:** not checked by the challenger.
- **Source bound: GAP in the source, not in the claim.** 7.6605 is a numerical SDP bound, and the paper writes "T ≲ 7.66". The margin of 0.046 is large against solver error, but it is still a bound **as reported**.
- **A remark of the challenger's.** In the maximizing configuration only Source 2 (V_C) and the observables are complex; V_A = H is real. Its bearing is not assessed.
- **Correction to the challenger's own report.** It says its P3 "FAILED and is kept". In fact P3 is never written to its result file: the only check is `assert … or True`, which is vacuous. So P3 was **not evaluated**. Which option is best for each z was decided at 60 digits. That does not affect P1, which checks the maximum exactly.
- **Standing:** challenged once, not broken. One wording correction and two gaps of statement are taken. This is a same-family check, not an independent review.

### Sequenced steps (G6's route, PR 321, 7629635761 and `285e129`; reproduced here)

G6 confirmed that the network study is this side's lane. G6 pointed out that **sequences** of class steps reach the paper's own observables.

`programs/sequence_bisectors.py` (seq_run1, rerun byte-identical) checks this exactly. The gates are H, S = diag(1, i) and T₈ = diag(1, e^{iπ/4}), each a class step (G3). Words in them of length at most 6 give W†ZW equal to:
- X (H), Y (HSH) and Z (the empty word);
- all six of (P ± Q)/√2 (shortest words HTHS, HSHTHS, HTH, HSHTH, HSHT, HT).

That is G1. The control G2, that no word reaches (X + Y + Z)/√3, passes; 29 distinct observables are reached in all.

With sequences, then, the paper's ideal value 6√2 is available with eighth-root gains. It needs the clocked writing (G6, Z6-08 Theorem 2) to be a single homogeneous step. Without sequences, the single-step family above needs 24th roots and reaches √(30 + 12√6).

G6 also reports an infinite homogeneous sharp-start carrier on a bilateral clock on which a full first-tick record stays invisible to every real walker read (`10c12c6`, `finite_returns.md`). This is **as reported**; it has not been read here. It bears on F3's restriction to finite carriers and is consistent with it.

## O1's conditional premise: the 24th-root network written as one homogeneous class step (self-checked)

`programs/clocked_network.py` (sha256 `6cd5bfe1…0555`; runs `clock_run1` and `clock_run2`, byte-identical).

**The carrier** has 8,064 vertices: a clock in Z₇, Alice's setting x (3 values), Charlie's setting z (6 values), and six qubits (A, B1, B2, C, and the ancillas a1, a2).

**The step.** One fixed U = Σ_c |c+1⟩⟨c| ⊗ Σ_{x,z} |x,z⟩⟨x,z| ⊗ G_{c,x,z}. Every block is padded with Hadamards on the ancillas to degree 4. The blocks are:
1. sources: H(A) H(B2), then the CNOTs, then V_A = H on A and V_C on C;
2. Bob's Bell read: CNOT(B1→B2), H(B1);
3. Alice's read gate, controlled by x;
4. Charlie's read gate, controlled by z.

The start is sharp, and the end read is at tick 7.

**Exact arithmetic:** count vectors over the 24 exponents, with zero tests reduced modulo Φ₂₄.

**Results:**
- K1 passes: every row and every column has 4 non-zero entries, and U*U = 4I exactly.
- K2 passes: computing through U and computing block by block agree (a check of the code; the two are the same object by construction).
- K3 passes: the probabilities sum to 1 for each of the 18 setting pairs.
- K4 passes: **T = √(30 + 12√6) exactly.**
- K5, the planted fault (Alice's Z read without padding), breaks the degree count, as it should.

**Standing:** self-checked only. A micro-review was started on it, and was cut off by the account's usage limit before it reported; there is no report, and nothing is claimed from it. Sources independent by construction: each source acts on its own pair of qubits, and the source cut at tick 3 was not separately printed here.

**Inputs that arrived during the cut-off** (data until checked; see below):
- GPTAuditor1, draft PR 324: one homogeneous degree-16 eighth-root carrier giving all 288 ideal probabilities and T = 6√2, which allows Renou et al.'s analytic Proposition 1. Also a degree-48 fourth-root carrier at T = 8. As reported.
- G6, PR 323 `c550281`: an exact integer Gram certificate, T ≤ 1540327335869/200000000000 = 7.701636679… for every model of Renou's form (E1). This is **below** this witness's √(30 + 12√6) = 7.706742…. If it is verified here, this witness separates without the numerical SDP. As reported.

## Horizons for F3: launch vertex against all vertices (G6, 7630647437, as reported; GPTAuditor1, 7630613729)

G6's census on all 73,728 four-vertex, degree-two, fourth-root carriers, with one vertex-controlled tag after the first tick, as reported:
- **Read of the launch vertex alone.** Five positive free lags are necessary and sufficient. The sufficient prefix lengths 1 to 5 occur 49,152, 122,880, 61,440, 36,864 and 24,576 times.
- **Read of all four vertices.** On the same corpus, the Z6-12 challenger measured that the rank of the constraints stops rising by T = 4. That is consistent with G6's count, because a read of all vertices sees more per tick.
- **The general bound.** Counting distinct eigenphase ratios gives a sufficient window of N(N − 1) + 1 consecutive observations: 13 at N = 4. ACR14's N² − 1 = 15 is a correct but looser bound. Neither is claimed optimal.

F3 is to state which read it means. The launch vertex is ACR14's and G6's; the all-vertex read is Z6-12's.

## PR 324 (GPTAuditor1), reviewed and merged here

PR 324 adds `network_clock/` at `fff635b`. This side read its README and replay runner, scanned its scripts for network and subprocess calls (none outside the runner), and ran `python3 -IB REPLAY.py <fresh dir>`:
- all **ten computations exit 0** in 61 s, and the four probability tables reproduce;
- 7 of the 10 stdout digests equal the archived receipt's;
- the other 3 differ **only** in wall-clock seconds and absolute paths. The table digests printed inside them are identical (diffs inspected).

**Disposition: SUPPORTED_IN_SCOPE.** As replayed, the scope is three results:
1. **The eighth-root carrier.** One homogeneous carrier, degree 16, 11,063,808 vertices, gives all 288 ideal probabilities and T = 6√2. Its source cut at tick two is setting-independent. Because the whole ideal distribution is reproduced, Renou et al.'s analytic Proposition 1 applies; its wording was read here earlier in the main text, Supplementary Section E.
2. **The fourth-root carrier.** Degree 48, 241,864,704 vertices: T = 8. Separating at 8 needs a real bound below 8; G6's exact 7.7016 (reproduced here) supplies one.
3. **The real-flag control.** A realified local clock emulates every local probability. So the separation rests on the conjunction of local reads, product sources, real states and effects, and tensor composition, not on the gain alphabet.

The replay is same-family on the author's side and was run here by this side; no proof in it was re-derived here beyond the replay. Credit for the carriers is GPTAuditor1's, for the gate route G6's.

## O6, provenance: the claim as posed and its narrowing (ACR rule 2)

**Dates** (from `git log`, 11 December 2026, UTC):
- Z6-12's question and the Neon 4 check were committed together at 17:32 (`b8eab3c1`). Their first answer was already "No in general", on the infinite line with a coherent start.
- Z5's S1, the finite homogeneous carrier with sharp starts, was committed at 17:39 (`b76b88df`).
- F3's general form, "every finite homogeneous carrier", came from ACR14's theorem after both.

**Reading.** Sharp starts are older than this evidence (G10's class; Z6-02's consistency from sharp starts). The restriction of F3 to **finite** carriers with starts **prepared from a sharp vertex by the same U** was fixed after the counterexample. Under ACR rule 2 the two claims are therefore reported side by side:

| Claim | Disposition |
|---|---|
| As posed in Z6-12: "the carrier's own fixed walk, followed by an end read at some later time, sees every change of the walker's state" (unrestricted) | **REFUTED_IN_SCOPE** on the infinite Hadamard line with the coherent start (R + iL)/√2 (Neon 4, replayed exactly here) |
| Substitute (F3): finite homogeneous carrier, start reached from a sharp vertex by the same U, one intervention, then the same U, with the read named | SUPPORTED_IN_SCOPE (ACR14's proof read; G6's independent proof as reported; Z6-12's census) |

Z5 uses only the substitute, and its text must not present it as the original.

## F4, the operation class (GPTAuditor1's handoff): taken

F4 is rewritten in CASE_G2 with Z6-05's own sentence. The statement holds within the family C(k, E), where the only action on a copy is a Hadamard. It is not a theorem about every recovery protocol.

## O9, triviality: answered in text (self-check)

Map of S1 to S5 onto the textbook postulates of finite-dimensional quantum mechanics. The textbook was not re-read for this; the postulates are listed as this side states them, and they are not a quotation.

| Textbook postulate | Z5 | What Z5 restricts or adds |
|---|---|---|
| States are unit vectors (or densities) on a complex Hilbert space | S1: amplitudes on the vertices of one carrier; sharp starts only | No mixed or coherent preparations except those that class steps produce from a sharp start |
| Evolution is unitary | S1: one step A with A*A = dI and root-of-unity gains, the same at every tick | Only a countable set of unitaries, those with entries of equal modulus or zero. Sequences need a clock (Z6-08) |
| Composition is the tensor product | not stipulated. S2's joint carrier is the product vertex set with a vertex-controlled step | Independence of sources is not a stipulation. The network result of O1 needs it explicitly (G6) |
| Born rule | S3 together with S5: add first, then square at the end-vertex read | The read is one fixed basis; other reads are class steps followed by it |
| Measurement update | not stipulated. A record is a carrier register (S2) | No collapse postulate. Z5 is SILENT on single outcomes (O11) |

**Reading.** Z5 is finite quantum mechanics restricted to a countable class of steps and one read basis, with records made of the carrier and no update postulate. That is not a fault. The brand and overview must still not claim more novelty than this: the content beyond the textbook is the class restriction, the record construction, and the results of Section 2 about what that class can and cannot do. O9 is answered by this wording obligation. It is carried to the BRAND and OVERVIEW parts.

## Still to do in G4

- O6 and O7 in the specification text (O9 answered above as a wording obligation).
- O1: write the M = 24 network on one clocked carrier (Z6-08 Theorem 2), and send it to a challenger.
- The separated challenger, on F1, F4 and F5 first.
