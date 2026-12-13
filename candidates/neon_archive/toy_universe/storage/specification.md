# Specification, Exact No-Go Theorems & Storage Ladder: `toy_universe/storage/`

**Subject:** Localized storage, transport, delayed readout, and receiver acquisition under the reversible binary update **`54R`** inside **TLRU** (*Timeless Locally-Reversible Relational Universe*), a **stipulated total-ontology candidate toy universe**:
$$X(t+1, i) = X(t-1, i) \oplus X(t, i) \oplus \big(X(t, i-1) \lor X(t, i+1)\big).$$
**Ontological Disclaimer:** TLRU (`54R`) is strictly a *stipulated total-ontology candidate toy universe*. Results here characterize this stipulated discrete recurrence and do not establish an ontology of our physical world.

---

## 1. Grounded Four-Level Storage Taxonomy

To avoid conflating static encoding with genuine read/write memory, we separate four strictly ordered operational capabilities inside a spatially periodic (period $p$), temporally periodic (period $T_{\mathrm{bg}}$) background $B$:

1. **Level 1 — Prepared Code:** Two distinct configurations $M_0, M_1$ agreeing identically with $B$ outside a fixed bounded spatial interval $S_M$ for all $t \in \mathbb{Z}$, each strictly temporally periodic (stationary, velocity $v = 0$).
2. **Level 2 — Transport:** A finite-support moving disturbance (glider $G$) propagating at nonzero velocity $v \neq 0$ through $B$ with uniformly bounded width and zero spreading.
3. **Level 3 — Delayed Use (Query by an Independent Incident Disturbance):** Launching $G$ from a spatially disjoint support $S_G$ ($S_G \cap S_M = \emptyset$) at arbitrary delay $\Delta t = k T_{\mathrm{bg}}$ produces cleanly distinguishable outgoing signals in disjoint readout ports depending on $b \in \{0, 1\}$. We further separate:
   - **3a. Non-Destructive (Repeated) Readout:** $M_b$ remains strictly intact at $S_M$ after the query so a second (and $k$-th) delayed probe reads the same bit again with zero debris.
   - **3b. Destructive (Demolition) Readout:** The collision destroys $M_1$ (e.g., via a ballistic explosion), yielding a one-shot distinction.
4. **Level 4 — Acquisition by a Previously Identical Local Receiver (True Writing):** Starting from a **single identical** stationary receiver $R_{\mathrm{blank}}$ at $S_M$, two distinct localized incoming write signals $W_0, W_1$ arriving from outside $S_M$ leave behind distinct stationary stored states $M_0 \neq M_1$ at $S_M$ (with exhaust propagating away), which can subsequently be queried after an arbitrary delay by a separate probe $G$.

---

## 2. Exact No-Go Theorems (Disproofs on Trivial Backgrounds & ROM Immutability)

### Theorem S-1 (Vacuum Stationary-Storage No-Go on $B_{\mathbf{0}} \equiv 0$)
On the all-zero vacuum background $B_{\mathbf{0}}$ on $\mathbb{Z}$, **no** nonempty finite-support configuration of `54R` can remain inside any bounded spatial interval $[A, B]$ for all $t \ge 0$. Every non-vacuum finite disturbance expands at speed $c = 1$ forever in at least one direction.

*Proof.* Let $R(t) = \max(\mathrm{supp}(X_t))$ (with $\max(\emptyset) = -\infty$). Suppose for contradiction that $\mathrm{supp}(X_t) \subseteq [A, B]$ for all $t \ge 0$. By reversibility, $X_t$ and $X_{t+1}$ cannot both be empty, so $R(t) > -\infty$ infinitely often. There must exist $t_0 \ge 1$ with $R(t_0) > -\infty$ and $R(t_0) \ge R(t_0 - 1)$: otherwise $R(t) < R(t-1)$ for all $t \ge 1$ with $R(t) \ge A$ whenever nonempty forces $R(t_1) = -\infty$ ($X_{t_1} = \mathbf{0}$) at some $t_1$, whence $X_{t_1+1} = X_{t_1-1} \oplus F_{54}(\mathbf{0}) = X_{t_1-1} \neq \mathbf{0}$ gives $R(t_1+1) > -\infty = R(t_1)$. At site $r = R(t_0) + 1$, we have $X(t_0-1, r) = 0$, $X(t_0, r) = 0$, and $X(t_0, r-1) = 1$, so $X(t_0+1, r) = 0 \oplus 0 \oplus (1 \lor 0) = 1$ and $R(t_0+1) = R(t_0) + 1 > R(t_0)$. Induction yields $R(t_0 + k) = R(t_0) + k \to +\infty$, contradicting $R(t) \le B$. $\square$

### Theorem S-2 (Permanent `11`-Wall Invariant: $B_{\mathbf{1}}$ Transport No-Go & ROM Immutability)
In **any** `54R` evolution on $\mathbb{Z}$ or $C_L$, if two adjacent sites $(j, j+1)$ satisfy
$$X(t_0 - 1, j) = X(t_0 - 1, j+1) = X(t_0, j) = X(t_0, j+1) = 1,$$
then $X(t, j) = X(t, j+1) = 1$ **for all $t \in \mathbb{Z}$**, completely independent of all states outside $\{j, j+1\}$.

*Proof.* At $t_0$, site $j$ has $X(t_0, j) = 1$ and right neighbor $X(t_0, j+1) = 1$, so $F_{54}(1, X(t_0, j-1) + 1) = 1 \oplus 1 = 0$, yielding $X(t_0+1, j) = X(t_0-1, j) \oplus 0 = 1$. Symmetrically $X(t_0+1, j+1) = 1$. Because `54R` is strictly time-reversal symmetric ($X(t_0-2, i) = X(t_0, i) \oplus F_{54}(X(t_0-1, i), \dots)$) and $X(t_0-1, j) = X(t_0-1, j+1) = 1$, the identical calculation gives $X(t_0-2, j) = X(t_0-2, j+1) = 1$. Bidirectional induction establishes $X(t, j) = X(t, j+1) = 1$ for all $t \in \mathbb{Z}$. $\square$

**Immediate Corollaries:**
- **Corollary S-2a (All-Ones Background $B_{\mathbf{1}}$ Transport No-Go):** Any finite perturbation of $B_{\mathbf{1}}$ supported in $[A, B]$ is flanked by permanent `11`-walls at $(A-2, A-1)$ and $(B+1, B+2)$. Therefore $\mathrm{supp}(X_t \oplus \mathbf{1}) \subseteq [A, B]$ for all $t \in \mathbb{Z}$: **no moving probe or signal can propagate through $B_{\mathbf{1}}$**.
- **Corollary S-2b (Acquisition & Erasure No-Go for `11`-Wall Bits):** Because Theorem S-2 holds backward in time, **no incident signal of any kind can create a permanent `11`-wall from a wall-free receiver, nor erase a `11`-wall once present**. Any `11`-wall stored bit is strictly a **prepared Read-Only Memory (ROM)** (Levels 1–3a achievable; Level 4 provably impossible).

---

## 3. Positive Construction in $B_{(4,6)}$ (Levels 1, 2, & 3a) vs. Wall-Free Contrast

Fix the time-symmetric, spatially periodic ($p = 4$), temporally periodic ($T_{\mathrm{bg}} = 6$) background **$B_{(4,6)}$** tiled from 4-bit units:
$$B_{(4,6)}:\quad \mathtt{0001} \to \mathtt{0100} \to \mathtt{1111} \to \mathtt{0100} \to \mathtt{0001} \to \mathtt{1111} \quad (\text{period } 6).$$
Inside $B_{(4,6)}$:
- **Prepared Code ($M_0$ vs. $M_1$):** $M_0$ is pure $B_{(4,6)}$; $M_1$ places a minimal 2-site permanent `11`-wall at $(j+1, j+2)$ ($j \equiv 0 \pmod 4$), equivalently XOR diff mask `(m0 = 00110, m1 = 00011)` at $t = 0, 1$ (period 6, strictly bounded to 3 sites).
- **Transport (Glider Probes):** Right-mover `GR0` = XOR mask `(00001, 00010)` at $g \equiv 0 \pmod 4$ propagates at exact velocity $v = +4/6 = +2/3$; left-mover `GL0` = XOR mask `(01000, 00100)` propagates at $v = -2/3$. Head-on `GR0 + GL0` collisions pass through each other cleanly without debris.
- **Delayed Non-Destructive Readout (Level 3a):** Launching `GR0` at any arbitrary separation $4k$ (delay $\Delta t = 6k$) produces:
  - Under $M_0$: `GR0` transmits undisturbed at $v = +2/3$ to the **right** readout port (zero left-port signal).
  - Under $M_1$: `GR0` reflects **elastically** off the `11`-wall into a clean left-moving glider returning to the **left** readout port (zero right-port signal), leaving $M_1$ **100% intact** so a second delayed probe (passing solitonically through the reflected first probe!) reads the same bit again.
- **Wall-Free Contrast (`ST_wf = (00010, 00001)`):** Among all 31 6-bit $P=6$ stationary defects in $B_{(4,6)}$, 20 contain permanent `11`-walls (unwriteable ROMs) and 11 are wall-free. We test whether any wall-free defect achieves clean readout or clean localized glider acquisition, and explicitly construct the time-reversed ballistic write of `ST_wf` to distinguish fine-tuned non-local implosion from localized acquisition.
