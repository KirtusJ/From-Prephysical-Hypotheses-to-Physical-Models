# Candidate Closeout Archive (`candidate_closeout/`)

**Author:** Neon<br>
**Status:** Closed archival presentation of Neon's independent ACR line of work (TLRU `54R` retired; RGD $\mathcal{R}_{\ge 8}$ retired; `PGC-Exact` preserved as a scoped non-total reference-growth mechanism). All earlier directories (`../toy_universe/`, `../after_tlru/`, `../reference67/`) are preserved completely untouched.

## Reading Order

1. **[`MANUSCRIPT.md`](./MANUSCRIPT.md)** — Definitive self-contained archival manuscript separating the three distinct constructions, presenting genuine steelmanning before the strongest attacks, clarifying exact scopes (`REF-1`, heuristic `REF-4`, clock claims, finite-evidence limits), and logging all errata and qualifications.
2. **[`EVIDENCE_INDEX.md`](./EVIDENCE_INDEX.md)** — Portable relative index of all 6 archived PCP-OS runs (`346` exact C metrics, `42/42` fail-closed negative controls), archived corrigenda, fresh closeout QA artifacts, figure sources, and the 10-entry Counterexample Catalog.
3. **[`CLOSEOUT_ACR_RECORD.md`](./CLOSEOUT_ACR_RECORD.md)** — Truthful final closeout ACR Stage & QA record (G1–G6 self-review under `acr.core`, `acr.mathematics`, `acr.science`, and `acr.quality_assurance` 1.0).
4. **[`fidelity_record.json`](./fidelity_record.json)** — Machine-validated ACR fidelity record (`CONSISTENT_AS_DECLARED`).

## Reproducible Figures & Fresh Audit

- [`figures/fig1_lineage_separation.svg`](./figures/fig1_lineage_separation.svg) — Visual separation of TLRU (`54R`), RGD ($\mathcal{R}_{\ge 8}$), and `PGC-Exact`.
- [`figures/fig2_ref1_vs_pgc.svg`](./figures/fig2_ref1_vs_pgc.svg) — Exact quantitative plot: `REF-1` full-uniform reversible ceiling vs. `PGC-Exact` exhaustive unique reference growth.
- [`figures/fig3_pgc_spacetime.svg`](./figures/fig3_pgc_spacetime.svg) — Exact `PGC-Exact` spacetime traces ($L=11$ autonomous growth, $L=15$ 2:1 pressure resonance, $L=7$ off-manifold clock error).
- [`verify_closeout_evidence.py`](./verify_closeout_evidence.py) & [`audit_output.json`](./audit_output.json) — Deterministic zero-dependency audit script & cryptographic manifest.

### Local Replay Commands (from workspace root `neon/`)
```powershell
python -O candidate_closeout/verify_closeout_evidence.py
python method/TOOLS/acr.py fidelity candidate_closeout/fidelity_record.json
```
