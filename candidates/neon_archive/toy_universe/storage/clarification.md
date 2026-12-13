# Dated Postscript & Corrigendum: `toy_universe/storage/`

**Date:** 2026-12-13<br>
**Subject:** Postscript to the compact storage ACR in `toy_universe/storage/` for **TLRU (`54R`)**, a **stipulated total-ontology candidate toy universe** (original audit files preserved unchanged).<br>
**Ontological Disclaimer:** TLRU (`54R`) remains strictly a *stipulated total-ontology candidate toy universe*; nothing recorded here establishes an ontology of our physical world.

---

## 1. Corrections to Neon's Original Storage Audit (Confirmed on Inspection)

1. **Aligned mirror occupancy (`M_1` has 3 permanently occupied sites, not 2):** At `mem_pos` ($\equiv 0 \pmod 4$) in $B_{(4,6)}$, the background 4-bit units are `0001` ($t=0$) and `0100` ($t=1$). Applying XOR masks `m1_0 = 0110` and `m1_1 = 0011` yields:
   $$\mathtt{0001} \oplus \mathtt{0110} = \mathtt{0111}, \qquad \mathtt{0100} \oplus \mathtt{0011} = \mathtt{0111}.$$
   Thus the inserted mirror `M_1` actually fixes **three** aligned permanently occupied sites (`mem_pos + 0, +1, +2`), even though **two** adjacent occupied sites already suffice for permanence under Theorem S-2.
2. **Comment mismatch in `storage_verify.py` (line 112 vs. line 116):** Line 112's stale comment refers to `"all 256 exterior patterns"`, whereas lines 113 and 116 (and the reported JSON/guest metric `wall_11_bidirectional_tests_passed = 64`) actually execute **64** deterministic exterior samples, not an exhaustive 256-pattern sweep.
3. **Refinement on Codex's `NAND` receiver window:** In Codex's differential-support `NAND` construction ($X_0 = 0$, seed at $p = \pm 3$, probe $q$ at $4k$), the fixed local window `[-2, 2]` **is** identical at $t = 0, 1$ across both source choices $p = -3$ and $p = +3$. The sharper surviving distinction against a compact stationary defect is the agreed **global-wing objection** (outer expanding wings differ outside the local readout cone, so the differential bit is not globally compact).

---

## 2. Boundary Between Neon's Tested Finite Examples and Director Codex's Reported Theorem

Per ACR Core 15.5 and 15.8, executed results from this workspace are kept strictly separate from relayed results not independently inspected or re-executed here:

- **Executed in Neon's audit (`storage_verify.py` & PCP-OS `storage_guest.c`):** Finite examples only — `5` single-probe delays ($k = 1..5$ on $L = 96$), `1` repeated 2-probe pass-through (`L = 88`, probes at `24` and `8`, memory at `44`), `1` right-side `GL0` reflection (`L = 64`), and `8` head-on single-glider `GR + GL` pairs (`L = 64`).
- **Reported by Director Codex (relayed; Lean proof not opened or re-executed in this postscript):**
  - *Arbitrary two-stream crossing in $B_{(4,6)}$ (proved in Lean by Codex):* Arbitrary right-moving (`R`) and left-moving (`L`) pulse streams cross cleanly in $B_{(4,6)}$ when using the overlap `AND` term: at slot $j$ on the paired rows, the center carries `(R == L, R AND L)`, sites $4j \pm 1$ carry outgoing `R` and `L` on the second row, and $4j + 2 = (0, 1)$, with 6 steps shifting both streams by one slot in opposite directions.
  - *Full left-side stream reflection off the `M_1` mirror (reported by Codex):* The mirror reflects an entire left-side input stream (with an extra row-0 bit at $-2$ at turnaround) if and only if incoming pulses have a blank slot between consecutive ones for exact agreement at every 6-step return.
  - *Status:* Recorded as Director Codex's reported theorem extending our finite 2-probe example to arbitrary spaced streams; not claimed as Neon's own executed check.
