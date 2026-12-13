# Closing Corrigendum & Clarification: Rim-Blind Interior Orientation Reader (`toy_universe/interior/`)

**Subject:** Corrigendum to the bounded constructive ACR in `toy_universe/interior/` for **TLRU** (*Timeless Locally-Reversible Relational Universe*, canonical rule `54R`), a **stipulated total-ontology candidate toy universe**.<br>
**Ontological Disclaimer:** TLRU remains strictly a *stipulated total-ontology candidate toy universe*; nothing here establishes an ontology of our physical world.<br>
**Preservation & Independent Verification:** All original files in `toy_universe/` and `toy_universe/interior/` remain unchanged. Every check below was independently executed via `python -O toy_universe/interior/clarification_check.py` (zero `assert` statements) $\to$ `toy_universe/interior/clarification_checks.json`.

---

## 1. Finite-Period Correction to Theorem I-2 (`T > 2P` $\to$ `T >= 2(P + h) + 2`)

- **Defect Confirmed (`SUPPORTED_IN_SCOPE` for Codex's objection):** Theorem I-2 in `interior/specification.md` stated that $T > 2 P(a)$ forces every non-abstaining blank-rim orbit to fail `100%` accuracy in Wing 0. That bound is **too loose** whenever a firing lies outside the open pairable interval $(h, P(a) - h)$:
  - **Verified counterexample (`L = 8`, alternating seed `s = 85 = 01010101`, `P = 4`, `h = 1`):**
    - At `T = 9` ($> 2P = 8$, eligible Wing-0 layers `{2, 3}`), `T = 10`, and `T = 11` (eligible layers `{2, 3, 4}`), Codex's `(111 / 010 / 000)` fires at `t = 3` (`4 / 4`, **`100.0%` accuracy**). Its reflected mate at `t = P - 3 = 1` lies outside the rim-blind window ($t \le h = 1$), and its next mate at `t = 2P - 3 = 5` lies outside Wing 0.
    - At **`T = 12 = 2(P + h) + 2`** (eligible Wing-0 layers `{2, 3, 4, 5}` $= [h+1, P+h]$, one complete $P$-layer period), exact balance **`4 / 4` (`50.0%`)** is restored.
- **Corrected Finite-Period Sufficient Condition:** Requiring
  $$\left\lfloor \frac{T - 2}{2} \right\rfloor \ge P(a) + h \iff T \ge 2\big(P(a) + h\big) + 2$$
  guarantees that Wing 0 contains a complete contiguous $P(a)$-layer period $[h+1, P(a)+h]$, inside which every firing is paired bijectively with an opposite-orientation firing. Theorem I-1 (asymptotic `50.0%` obstruction as $T \to \infty$) stands unchanged.

---

## 2. Exact Cutoff Correction (`T <= 20` vs. `T = 21`)

- **Confirmed (`T <= 21` is the exact cutoff, not `T <= 20`):** Under the Wing-0 rim-blind eligibility rule $t_{\max}(T) = \lfloor (T - 2)/2 \rfloor$:
  - Both `T = 20` and **`T = 21`** yield the **identical** eligible layer set $t \in \{2, \dots, 9\}$ (at `T = 21`, layer `t = 10 = (21 - 1)/2` is the exact equator, equidistant from both rims and thus excluded from Wing 0).
  - The first height at which the `t = 10` glide-reflection failures enter Wing 0 is **`T = 22`** ($t_{\max} = 10$).
- Accordingly, `M_0`'s exact `100.0%` Tier-2 pre-recurrence window extends through **`T <= 21`** across all tested widths.

---

## 3. Omitted Odd Widths `L = 9` (and `L = 11`) for `M_0`

- **Width `L = 9` (`75` sparse starts in $\mathcal{G}_9 \setminus \{\mathbf{0}\}$):**
  - At `T = 12`: `54 / 54` (`100.0%`, cov `54 / 2700 = 0.020000`).
  - At `T = 16`: `54 / 54` (`100.0%`, cov `54 / 4050 = 0.013333`).
  - At `T = 20` and `T = 21`: **`54 / 54` (`100.0%`, exact coverage `54 / 5400 = 0.010000`)** — meeting the Tier-2 $\mathrm{Cov} \ge 0.01$ bar on the exact boundary.
  - Notably, `L = 9` has **no** far-rim firing through `t = 14` (`T = 30`: `54 / 54 = 100.0%`, cov `0.006154`); its first far-rim call occurs at **`t = 16`** (`seed = 1`, period `P(1) = 20`, reflecting `t = 4` to `20 - 4 = 16`).
- **Width `L = 11` (`198` sparse starts, additional check):**
  - At `T = 20` and `T = 21`: **`198 / 198` (`100.0%`, cov `198 / 17424 = 0.011364`)**; first far-rim call at **`t = 10`** (`T = 22`: `220 / 264 = 83.33%`).

---

## 4. Independent Audit of the Complete $3 \times 3$ Class Space

Independently checked across `L in {8, 10, 12, 13, 14, 15}` (`355,464` eligible sites over layers `t = 2..9`):
- **Five safe oriented octal triples on `t = 2..9`:** **`113, 215, 351, 513, 517`** (`M_0` is `517`), with exact combined coverage **`5,496 / 355,464` (`1.546%`)** versus `M_0`'s `3,730 / 355,464` (`1.049%`) — matching Codex's audit identically.
- **Survival at `t_max = 10`:** Exactly **`157` and `351`** survive, and **neither appears at `L = 8`** (`0` hits each).
- **Complete exhaustion by layer `t = 13`:** Zero exact classes survive (`0` safe classes out of `38` observed $T$-asymmetric $S$-invariant pairs $= 76$ oriented classes; `0` all-one $2 \times 2$ blocks observed anywhere in `t = 2..13`; across unrestricted `54R`, there are `92` realizable $S$-invariant $3 \times 3$ classes total, `78` of them $T$-asymmetric). Every universally exact $3 \times 3$ reader must abstain everywhere by layer `13`.

---

## 5. Effect on Technique & Closing Disposition

- **How this sharpened the technique:**
  1. *Boundary-endpoint parity checks:* Checking `T = 20` vs. `T = 21` and `T = 9` vs. `T = 12` showed that integer floor/parity seams ($\lfloor (T-2)/2 \rfloor$ and excluding the exact equator at odd $T$) can shift sharp theorem thresholds by $\pm 1$ or $+2h+2$; every finite-window theorem should be verified at its exact boundary integer ($T - 1, T, T + 1$) and on the minimal period witness ($P = 4$).
  2. *Exhaustive class-space closure:* Restricting to anonymous $S$-invariant $3 \times 3$ queries turned "can we find a better motif?" into a closed finite census — proving both the exact `5,496 / 355,464` ceiling on `t = 2..9` and total exhaustion by `t = 13`.
  3. *Checking omitted small odd widths:* Testing omitted `L = 9` revealed it sits right on the `1.000%` coverage edge at `T = 20, 21` and delays its first far-rim call to `t = 16`, confirming no hidden early failure while reminding us not to skip intermediate widths in finite sweeps.
- **Updated Dispositions:** Tier 1 remains **`REFUTED_IN_SCOPE`** (with Theorem I-2's finite-period threshold corrected to **$T \ge 2(P + h) + 2$**); Tier 2 remains **`CONDITIONAL`** (exact cutoff refined to **$T \le 21$**, confirmed on omitted widths `L = 9` and `L = 11`).
