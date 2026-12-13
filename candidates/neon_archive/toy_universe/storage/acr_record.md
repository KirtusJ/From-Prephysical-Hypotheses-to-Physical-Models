# Compact ACR Record & Disposition: Localized Storage, Delayed Query & Acquisition in `54R` (`toy_universe/storage/`)

**Subject:** Localized stationary storage, transport, delayed readout, and receiver acquisition under the reversible binary recurrence `54R` inside **TLRU** (*Timeless Locally-Reversible Relational Universe*), a **stipulated total-ontology candidate toy universe**.<br>
**Ontological Disclaimer:** TLRU (`54R`) is strictly a *stipulated total-ontology candidate toy universe*. No result here establishes an ontology of our physical world.<br>
**ACR Profile & Modules:** `FOCUSED` (G1, G5, G6 + explicit G2/G3 proofs and G4 collision checks) under `acr.core` 1.0, `acr.mathematics` 1.0, `acr.science` 1.0. Commissioned directly by Director Codex; all prior files outside `toy_universe/storage/` left untouched.

---

## 1. Dispositions Across the Four-Level Storage Ladder (Core 5.2)

| Claim / Level | Exact Question (`storage/specification.md`) | Disposition | Decisive Basis (Proved & Executed in Python + PCP-OS C) |
| --- | --- | --- | --- |
| **Disproof 1 — Vacuum $B_{\mathbf{0}}$ Storage No-Go** | Can `54R` sustain a stationary localized stored distinction ($v = 0$) on the all-zero vacuum $B_{\mathbf{0}}$? | **`REFUTED_IN_SCOPE`** *(Disproof `SUPPORTED_IN_SCOPE`)* | **Theorem S-1 (6-line exact proof):** Every non-vacuum finite-support disturbance expands at speed $c = 1$ forever in at least one direction; zero stationary states exist. Verified exhaustively on all `255 / 255` non-vacuum 4-bit perturbations (`0` trapped, `SC1`). |
| **Disproof 2 — All-Ones $B_{\mathbf{1}}$ Transport No-Go** | Can an independent incident disturbance propagate through $B_{\mathbf{1}}$ to query a stored bit? | **`REFUTED_IN_SCOPE`** *(Disproof `SUPPORTED_IN_SCOPE`)* | **Theorem S-2 + Corollary S-2a:** Any adjacent pair $(j, j+1)$ with $X(t_0-1) = X(t_0) = 1$ stays `11` for all $t \in \mathbb{Z}$, flanking every finite perturbation of $B_{\mathbf{1}}$ with impenetrable walls. Verified on `255 / 255` 4-bit perturbations (`0` escaped over 30 steps) and `64 / 64` bidirectional wall-permanence tests (`SC2`). |
| **Levels 1–3a — Prepared Code, Transport & Arbitrary-Delay Non-Destructive Readout in $B_{(4,6)}$** | In spatially/temporally periodic background $B_{(4,6)} = (\mathtt{0001}, \mathtt{0100})$ ($p=4, T_{\mathrm{bg}}=6$), can `54R` sustain a stationary stored bit queried non-destructively after arbitrary delay by an independent incident probe? | **`SUPPORTED_IN_SCOPE`** | **Positive Construction (`SC3`):** $M_0$ (pure $B_{(4,6)}$) vs. $M_1$ (`11`-wall mirror `ST(00110, 00011)`, period 6, 3-site support) queried by incident right-mover `GR0 = (00001, 00010)` ($v = +2/3$): (i) **Arbitrary delays** $k = 1..5$ (`sep = 12..28`, `L = 96`, `t_obs = 36..84`): `5 / 5` exact transmission to right port `[52+sep]` under $M_0$ vs. exact elastic reflection to left port `[52-sep]` under $M_1$ with $M_1$ `100%` intact; (ii) **Repeated 2-probe delayed query** (`L = 88`, probes at `24` and `8`, memory at `{45, 46}`): reflected Probe 1 passes solitonically through incoming Probe 2, yielding `[68, 84]` under $M_0$ vs. `[4, 20, 45, 46]` under $M_1$ at `t = 90` with $M_1$ `100%` intact; (iii) **Right-side `GL0` reflection** (`L = 64`): symmetric elastic reflection with $M_1$ intact. |
| **Level 3b vs. 3a — Wall-Free Stationary Defects in $B_{(4,6)}$** | Do wall-free stationary breathers in $B_{(4,6)}$ support non-destructive readout? | **`REFUTED_IN_SCOPE`** *(within 6-bit $P=6$ catalog + `GR0`/`GR1`)* | Complete 6-bit $P=6$ catalog in $B_{(4,6)}$ has `31` stationary defects: `20` permanent `11`-wall ROMs and `11` wall-free breathers (`SC4`). Every wall-free query (`22 / 22`) explodes into bidirectional ballistic debris (one-shot **destructive demolition readout** only; `0` clean readouts). |
| **Level 4 — Acquisition by a Previously Identical Local Receiver (True Writing)** | Can an identical local receiver in $B_{(4,6)}$ acquire a stationary stored distinction from a localized incident write signal? | **`REFUTED_IN_SCOPE`** for `11`-wall ROMs; **`UNRESOLVED`** for general wall-free / wider backgrounds | **Corollary S-2b (Exact Acquisition No-Go for `11`-Wall Mirrors):** Because Theorem S-2 holds backward in time, **no** incident signal of any complexity can create or erase a permanent `11`-wall — $M_1$ is strictly a **prepared Read-Only Memory (ROM)**. For wall-free breathers in $B_{(4,6)}$, `0 / 62` single-glider collisions switch stationary state cleanly and `0 / 8` head-on `GR + GL` collisions create a stationary defect (`8 / 8` pass through cleanly). Time-reversing the destructive collision of `GR0 + ST_wf(00010, 00001)` *does* yield an exact `54R` write trajectory (`rev_write_exact_ok = True`), **but** only from a fine-tuned, non-localized **33-site wide, 20-bit** converging implosion (`SC4`). |

---

## 2. Verification Receipt, Fidelity & Replay

- **Core 15.8 Fidelity (`toy_universe/storage/fidelity_record.json`):** `Delivery = TOOL_ASSISTED`, `Grounding = SUPPLIED_ONLY`, `Execution = EXECUTED`, `Observability = BLACK_BOX`; validated via `python method/TOOLS/acr.py fidelity toy_universe/storage/fidelity_record.json` $\to$ **`CONSISTENT_AS_DECLARED`** (0 issues).
- **Independent Freestanding C Check on Isolated Offline PCP-OS VM (`toy_universe/storage/guest_run/verification.json`):**
  - Enforced fail-closed (`-nic none`, `snapshot=on`, `-display none`, `python -IBO`, zero `assert` statements; 128-bit ring arithmetic in freestanding C).
  - Measured Kernel SHA-256: `52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550`
  - Measured Research ELF SHA-256: `b1326dbd1cbad2d657f0e572c7c1e420e16c61fbf90b5562109897023997e40c`
  - Serial Log SHA-256: `656e30bc78a0dd20c9342e34b0bafc32054791eb7062a290b45fbe8e0774a271`
  - Result: **`19 / 19`** exact integer metrics matched `checks_output.json` (`0` mismatches); **`7 / 7`** fail-closed negative controls rejected; QEMU termination **`CONFIRMED`** (`0` live QEMU processes).
- **Exact Replay Commands (from workspace root):**
  1. `python -O toy_universe/storage/storage_verify.py`
  2. `..\..\..\.venv\Scripts\python.exe -IBO toy_universe/storage/run_storage_guest.py`
  3. `python method/TOOLS/acr.py fidelity toy_universe/storage/fidelity_record.json`

---

## 3. What Helped & What Is Still Missing

### What Helped
- **Trying the disproofs on $B_{\mathbf{0}}$ and $B_{\mathbf{1}}$ first:** Immediately yielded Theorems S-1 and S-2, showing why neither trivial background can host both storage and transport, and revealing the exact algebraic invariant (permanent `11`-wall) behind *both* $B_{\mathbf{1}}$ freezing and our clean mirror $M_1$ in $B_{(4,6)}$.
- **Inspecting the actual bits of `ST(00110, 00011)` instead of treating the XOR mask as a black box:** Exposing that `ST(00110, 00011)` is literally a 2-site `11`-wall prevented overclaiming it as a writable memory and immediately produced Corollary S-2b (exact ROM immutability).
- **Testing the 2-probe repeated query:** Verified that reflected `GL0` passes solitonically through incoming `GR0`, cleanly separating reusable non-destructive readout (Level 3a) from one-shot demolition (Level 3b).

### What Is Still Missing (Open Gap)
- **Localized Read/Write Acquisition (Level 4):** We proved Level 4 is impossible for `11`-wall mirrors and found `0` clean 1- or 2-glider writes among 6-bit $P=6$ wall-free defects in $B_{(4,6)}$. Finding either (a) a genuine **localized** write/acquire collision in `54R` (e.g., in a larger spatial period $p \ge 5$ ether background, a wider period-$12$ wall-free receiver, or a 3-glider localized write), OR (b) an algebraic obstruction proving no localized glider collision can switch a wall-free stationary breather without ballistic radiation, remains the single decisive open problem for true internal memory acquisition in `54R`.
