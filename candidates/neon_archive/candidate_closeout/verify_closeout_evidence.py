"""Closeout integrity audit and reproducible figure generator for candidate_closeout/.

Performs two read-only-on-archive tasks with zero Python `assert` statements
(safe under `python -O`, zero external dependencies, zero PRNG):
  1. Cryptographic & structural QA audit of all 6 archived ACR passes
     (toy_universe, toy_universe/interior, toy_universe/storage,
     toy_universe/selection, after_tlru, reference67) plus 2 corrigenda,
     verifying byte-level SHA-256 hashes, PCP-OS receipt attestation consistency
     against saved serial logs, and ACR fidelity checks via method/TOOLS/acr.py.
  2. Reproducible vector SVG figure generation into candidate_closeout/figures/
     directly from the verified primary JSON files and exact PGC-Exact dynamics.

Writes candidate_closeout/audit_output.json. Does NOT modify any prior directory.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

CLOSEOUT_DIR = Path(__file__).resolve().parent
NEON_ROOT = CLOSEOUT_DIR.parent
FIG_DIR = CLOSEOUT_DIR / "figures"


class CloseoutAuditError(RuntimeError):
    pass


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise CloseoutAuditError(msg)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------------------
# Self-contained exact PGC-Exact step (identical to ../reference67/ref_verify.py)
# Used solely to render exact spacetime traces in Figure 3 without touching ../reference67
# ---------------------------------------------------------------------------

def step_pgc_exact(M: list[int], R: list[int], Lw: list[int]) -> tuple[list[int], list[int], list[int]]:
    n = len(M)
    r_at = [R[(i - 1) % n] for i in range(n)]
    l_at = [Lw[(i + 1) % n] for i in range(n)]
    d = [0] * n
    for i in range(n):
        if M[i]:
            if r_at[i] and not l_at[i]:
                d[i] = -1
            elif l_at[i] and not r_at[i]:
                d[i] = +1
    swL = [False] * n
    swR = [False] * n
    for i in range(n):
        j = (i + 1) % n
        if M[i] and M[j] and d[i] == +1 and d[j] == -1:
            swL[i] = True
            swR[j] = True
    arr = [[] for _ in range(n)]
    for i in range(n):
        if not M[i]:
            continue
        if swL[i]:
            arr[i].append(i)
        elif swR[i]:
            pass
        else:
            arr[(i + d[i]) % n].append(i)
    nM = [1 if arr[i] else 0 for i in range(n)]
    nR = [0] * n
    nL = [0] * n
    for i in range(n):
        im1 = (i - 1) % n
        ip1 = (i + 1) % n
        if not M[i]:
            if len(arr[i]) == 0:
                if r_at[i]:
                    nR[i] = 1
                if l_at[i]:
                    nL[i] = 1
            elif len(arr[i]) == 1:
                if arr[i][0] == im1:
                    if r_at[i] or l_at[i]:
                        nR[i] = 1
                else:
                    if l_at[i] or r_at[i]:
                        nL[i] = 1
        else:
            if swL[i] or swR[i]:
                pass
            elif d[i] == 0:
                if r_at[i] and (im1 not in arr[i]):
                    nL[i] = 1
                if l_at[i] and (ip1 not in arr[i]):
                    nR[i] = 1
            elif d[i] == +1:
                if len(arr[ip1]) == 1:
                    nR[ip1] = 1
            elif d[i] == -1:
                if len(arr[im1]) == 1:
                    nL[im1] = 1
    return nM, nR, nL


# ---------------------------------------------------------------------------
# 1. Cryptographic & Structural QA Audit of All 6 Archived Passes
# ---------------------------------------------------------------------------

ARCHIVED_PASSES = [
    ("TLRU_main", "toy_universe", 130),
    ("TLRU_interior", "toy_universe/interior", 76),
    ("TLRU_storage", "toy_universe/storage", 19),
    ("TLRU_selection", "toy_universe/selection", 28),
    ("RGD_post_tlru", "after_tlru", 52),
    ("PGC_reference67", "reference67", 41),
]

ARCHIVED_CORRIGENDA = [
    ("TLRU_response", "toy_universe/response_checks.json"),
    ("TLRU_interior_clarification", "toy_universe/interior/clarification_checks.json"),
]


def run_acr_fidelity(fidelity_path: Path) -> str:
    acr_tool = NEON_ROOT / "method/TOOLS/acr.py"
    proc = subprocess.run(
        [sys.executable, str(acr_tool), "fidelity", str(fidelity_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    require(proc.returncode == 0, f"acr.py fidelity failed on {fidelity_path}: {proc.stderr}")
    data = json.loads(proc.stdout)
    require(data.get("issues") == [], f"Fidelity issues on {fidelity_path}: {data}")
    return str(data["result"])


def audit_archives() -> dict:
    passes_report = {}
    total_guest_metrics = 0
    total_neg_controls = 0
    scheduled_checks = 0
    executed_checks = 0
    passed_checks = 0

    for label, rel_dir, exp_metrics in ARCHIVED_PASSES:
        d = NEON_ROOT / rel_dir
        checks_p = d / "checks_output.json"
        ver_p = d / "guest_run/verification.json"
        ser_p = d / "guest_run/serial.log"
        fid_p = d / "fidelity_record.json"

        for p in (checks_p, ver_p, ser_p, fid_p):
            scheduled_checks += 1
            require(p.exists(), f"Missing archived artifact: {p}")
            executed_checks += 1
            passed_checks += 1

        ver = json.loads(ver_p.read_text(encoding="utf-8"))
        ser_text = ser_p.read_text(encoding="utf-8", errors="replace")
        actual_ser_sha = sha256_file(ser_p)

        # Receipt self-consistency checks
        receipt_checks = [
            (ver["serial_log_sha256"] == actual_ser_sha, f"{label}: serial_log_sha256 mismatch"),
            (ver["elf_sha256"] in ser_text, f"{label}: elf_sha256 absent from serial.log"),
            (f"{ver['kernel_sha256']} (measured; equal" in ser_text, f"{label}: kernel attestation absent from serial.log"),
            ("Research ended DONE: exit 0" in ser_text, f"{label}: DONE marker absent from serial.log"),
            ("ended FAULT" not in ser_text and "KERNEL STOPPED:" not in ser_text, f"{label}: fault marker in serial.log"),
            (int(ver["metrics_verified_count"]) == exp_metrics, f"{label}: metric count != {exp_metrics}"),
            (int(ver["mismatches_vs_python_reference"]) == 0, f"{label}: nonzero mismatches"),
            (int(ver["fail_closed_negative_controls_passed"]) == 7, f"{label}: neg controls != 7"),
            (str(ver["termination"]).startswith("CONFIRMED"), f"{label}: termination not CONFIRMED"),
        ]
        for cond, msg in receipt_checks:
            scheduled_checks += 1
            executed_checks += 1
            require(cond, msg)
            passed_checks += 1

        scheduled_checks += 1
        executed_checks += 1
        fid_res = run_acr_fidelity(fid_p)
        require(fid_res == "CONSISTENT_AS_DECLARED", f"{label}: fidelity result={fid_res}")
        passed_checks += 1

        total_guest_metrics += int(ver["metrics_verified_count"])
        total_neg_controls += int(ver["fail_closed_negative_controls_passed"])

        passes_report[label] = {
            "relative_dir": f"../{rel_dir}",
            "checks_output_sha256": sha256_file(checks_p),
            "verification_json_sha256": sha256_file(ver_p),
            "serial_log_sha256": actual_ser_sha,
            "fidelity_record_sha256": sha256_file(fid_p),
            "guest_uuid": ver["guest_uuid"],
            "elf_sha256": ver["elf_sha256"],
            "kernel_sha256": ver["kernel_sha256"],
            "metrics_verified": int(ver["metrics_verified_count"]),
            "negative_controls_passed": int(ver["fail_closed_negative_controls_passed"]),
            "termination": ver["termination"],
            "acr_fidelity_result": fid_res,
        }

    corrigenda_report = {}
    for label, rel_path in ARCHIVED_CORRIGENDA:
        p = NEON_ROOT / rel_path
        scheduled_checks += 1
        executed_checks += 1
        require(p.exists(), f"Missing corrigendum JSON: {p}")
        passed_checks += 1
        corrigenda_report[label] = {
            "relative_path": f"../{rel_path}",
            "sha256": sha256_file(p),
        }

    # Check if closeout fidelity_record.json already exists and validate it if present
    closeout_fid_p = CLOSEOUT_DIR / "fidelity_record.json"
    closeout_fid_status = "NOT_YET_WRITTEN"
    if closeout_fid_p.exists():
        scheduled_checks += 1
        executed_checks += 1
        closeout_fid_status = run_acr_fidelity(closeout_fid_p)
        require(closeout_fid_status == "CONSISTENT_AS_DECLARED", f"Closeout fidelity={closeout_fid_status}")
        passed_checks += 1

    # Numerical QA: independently recompute ALL aggregated reference67 totals from primary JSONs
    ref67_json = json.loads((NEON_ROOT / "reference67/checks_output.json").read_text(encoding="utf-8"))
    ref67_ver = json.loads((NEON_ROOT / "reference67/guest_run/verification.json").read_text(encoding="utf-8"))
    ex = ref67_json["REF2_pgc_exact_reference_growth"]["exhaustive_by_L"]
    all_12_Ls = ("3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "15")
    perfect_7_Ls = ("3", "4", "5", "7", "9", "11", "13")
    guest_7_Ls = ("7", "8", "9", "10", "11", "13", "15")

    sum_12_aper = sum(int(ex[k]["aperiodic_states"]) for k in all_12_Ls)
    sum_12_uniq = sum(int(ex[k]["unique_grown"]) for k in all_12_Ls)
    sum_12_wipe = sum(int(ex[k]["wipeouts"]) for k in all_12_Ls)
    sum_12_mono = sum(int(ex[k]["monotone_violations"]) for k in all_12_Ls)
    sum_12_drift = sum(int(ex[k]["unique_drifting"]) for k in all_12_Ls)
    sum_12_clk_ok = sum(int(ex[k]["unique_exact_clock_L"]) for k in all_12_Ls)
    sum_12_clk_viol = sum(int(ex[k]["unique_clock_violations"]) for k in all_12_Ls)
    sum_perf7_aper = sum(int(ex[k]["aperiodic_states"]) for k in perfect_7_Ls)
    sum_perf7_uniq = sum(int(ex[k]["unique_grown"]) for k in perfect_7_Ls)
    sum_guest7_aper = sum(int(ex[k]["aperiodic_states"]) for k in guest_7_Ls)
    sum_guest7_uniq = sum(int(ex[k]["unique_grown"]) for k in guest_7_Ls)
    guest_ver_uniq = sum(int(ref67_ver["guest_metrics"][f"ref2_L{k}_unique"]) for k in guest_7_Ls)

    # Exact algebraic check: (2^L - 1) / 8^L == 4^(-L) - 8^(-L) < 4^(-L) for all L in 3..15
    frac_identity_ok = all(
        Fraction((1 << L) - 1, 8 ** L) == Fraction(1, 4 ** L) - Fraction(1, 8 ** L)
        and Fraction((1 << L) - 1, 8 ** L) < Fraction(1, 4 ** L)
        for L in range(3, 16)
    )

    num_checks = [
        (tuple(sorted(ex.keys(), key=int)) == all_12_Ls, "Unexpected L keys in reference67/checks_output.json"),
        (sum_12_aper == 48948, f"sum_12_aper={sum_12_aper} != 48948"),
        (sum_12_uniq == 47283, f"sum_12_uniq={sum_12_uniq} != 47283"),
        (sum_12_wipe == 0 and sum_12_mono == 0 and sum_12_drift == 0 and sum_12_clk_viol == 0, "Nonzero violation in REF2 totals"),
        (sum_12_clk_ok == sum_12_uniq, "Exact clock count != unique count"),
        (sum_perf7_aper == 10914 and sum_perf7_uniq == 10914, f"perfect-7 sum mismatch: {sum_perf7_aper}, {sum_perf7_uniq}"),
        (sum_guest7_aper == 44826, f"sum_guest7_aper={sum_guest7_aper} != 44826"),
        (sum_guest7_uniq == 43839 and guest_ver_uniq == 43839, f"sum_guest7_uniq mismatch: {sum_guest7_uniq} vs {guest_ver_uniq}"),
        (frac_identity_ok, "Exact fraction identity (2^L-1)/8^L == 4^(-L) - 8^(-L) failed"),
    ]
    for cond, msg in num_checks:
        scheduled_checks += 1
        executed_checks += 1
        require(cond, msg)
        passed_checks += 1

    # Closeout prose & portable relative-link QA (runs whenever manuscript/records exist)
    prose_files = [
        CLOSEOUT_DIR / "MANUSCRIPT.md",
        CLOSEOUT_DIR / "EVIDENCE_INDEX.md",
        CLOSEOUT_DIR / "CLOSEOUT_ACR_RECORD.md",
        CLOSEOUT_DIR / "README.md",
        CLOSEOUT_DIR / "fidelity_record.json",
    ]
    links_checked = 0
    broken_links = []
    stale_hits = []
    for pf in prose_files:
        if not pf.exists():
            continue
        txt = pf.read_text(encoding="utf-8")
        # Guard against regression to the +100 error (49,048) outside explicit errata mention of the defect itself
        # Specifically: require 48,948 present in MANUSCRIPT, CLOSEOUT_ACR_RECORD, and fidelity_record
        if pf.name in ("MANUSCRIPT.md", "CLOSEOUT_ACR_RECORD.md", "fidelity_record.json"):
            scheduled_checks += 1
            executed_checks += 1
            require("48,948" in txt, f"{pf.name} missing verified total 48,948")
            passed_checks += 1
            scheduled_checks += 1
            executed_checks += 1
            require("47,283" in txt, f"{pf.name} missing verified total 47,283")
            passed_checks += 1
        # Guard against wrong exact equality `2^L - 1 = 4^{-L}` or `/8^L = 4^{-L}` (without `- 8^{-L}`)
        if re.search(r"(?:2\^L\s*-\s*1|/8\^L)\s*=\s*(?:4\^\{-L\}|4\^\(-L\)|4\^-L)(?!\s*-\s*(?:8\^\{-L\}|8\^\(-L\)|8\^-L))", txt):
            stale_hits.append(f"{pf.name}: missing - 8^(-L) term")
        # Verify all portable Markdown links resolve cleanly on disk (no absolute file:// or broken paths)
        if pf.suffix == ".md":
            for target in re.findall(r"\]\(([^)#]+)", txt):
                if target.startswith(("http://", "https://")):
                    continue
                links_checked += 1
                if target.startswith("file://") or re.match(r"^[A-Za-z]:", target):
                    broken_links.append(f"{pf.name}: non-portable link {target}")
                else:
                    resolved = (pf.parent / target).resolve()
                    if not resolved.exists():
                        broken_links.append(f"{pf.name}: missing target {target}")
    scheduled_checks += 1
    executed_checks += 1
    require(not stale_hits, f"Stale algebraic text detected: {stale_hits}")
    passed_checks += 1
    scheduled_checks += 1
    executed_checks += 1
    require(not broken_links, f"Broken or non-portable Markdown links: {broken_links}")
    passed_checks += 1

    return {
        "passes": passes_report,
        "corrigenda": corrigenda_report,
        "closeout_fidelity_status": closeout_fid_status,
        "reference67_numerical_qa": {
            "exhaustive_12_L_set": list(all_12_Ls),
            "sum_12_aperiodic_states": sum_12_aper,
            "sum_12_unique_grown": sum_12_uniq,
            "sum_12_wipeouts": sum_12_wipe,
            "sum_12_monotone_violations": sum_12_mono,
            "sum_12_drifting": sum_12_drift,
            "sum_12_exact_clock_L": sum_12_clk_ok,
            "sum_12_clock_violations": sum_12_clk_viol,
            "perfect_7_L_set": list(perfect_7_Ls),
            "sum_perfect_7_aperiodic_and_unique": sum_perf7_uniq,
            "guest_7_L_set": list(guest_7_Ls),
            "sum_guest_7_aperiodic_states": sum_guest7_aper,
            "sum_guest_7_unique_grown": sum_guest7_uniq,
            "guest_ver_7_unique_grown_match": (guest_ver_uniq == sum_guest7_uniq),
            "exact_fraction_2L_minus_1_over_8L_verified": frac_identity_ok,
            "portable_markdown_links_verified": links_checked,
        },
        "totals": {
            "archived_pcp_os_runs": len(ARCHIVED_PASSES),
            "total_pcp_os_metrics_verified": total_guest_metrics,
            "total_fail_closed_negative_controls_passed": total_neg_controls,
            "qa_checks_scheduled": scheduled_checks,
            "qa_checks_executed": executed_checks,
            "qa_checks_evaluable": executed_checks,
            "qa_checks_passed": passed_checks,
        },
    }


# ---------------------------------------------------------------------------
# 2. Publication-Grade Vector SVG Figure Generation (Directly from Verified Data)
# ---------------------------------------------------------------------------

def generate_fig1_lineage() -> Path:
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 410" font-family="Segoe UI, Arial, sans-serif">
  <rect width="980" height="410" fill="#fafafa"/>
  <text x="490" y="32" text-anchor="middle" font-size="18" font-weight="700" fill="#1a1a2e">Three Distinct Stipulated Constructions — Do Not Conflate Into One Theory</text>
  <text x="490" y="52" text-anchor="middle" font-size="12" fill="#555">Every construction below is a stipulated toy model/mechanism; none establishes an ontology of physical reality.</text>

  <!-- Box 1: TLRU (54R) -->
  <rect x="28" y="76" width="290" height="295" rx="10" fill="#fff5f5" stroke="#c0392b" stroke-width="2.2"/>
  <rect x="28" y="76" width="290" height="42" rx="10" fill="#c0392b"/>
  <text x="173" y="96" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">1. TLRU (Rule 54R)</text>
  <text x="173" y="112" text-anchor="middle" font-size="11" fill="#fdecea">Original Total-Ontology Candidate — RETIRED</text>
  <text x="42" y="138" font-size="11.5" font-weight="700" fill="#222">Primitives:</text>
  <text x="42" y="154" font-size="11" fill="#333">• Finite unlabeled 2-relation plaquette graph</text>
  <text x="42" y="169" font-size="11" fill="#333">• Binary field X(t,i), 2nd-order reversible 54R</text>
  <text x="42" y="191" font-size="11.5" font-weight="700" fill="#222">What Survived (Diagnostic):</text>
  <text x="42" y="207" font-size="11" fill="#1e6b3a">• Well-posed reversible dynamics &amp; support core</text>
  <text x="42" y="222" font-size="11" fill="#1e6b3a">• Pre-recurrence M0 exactness (T &lt;= 21)</text>
  <text x="42" y="237" font-size="11" fill="#1e6b3a">• Non-destructive B(4,6) mirror ROM readout</text>
  <text x="42" y="259" font-size="11.5" font-weight="700" fill="#222">Why Retired as Total Ontology:</text>
  <text x="42" y="275" font-size="11" fill="#9b1c1c">• M3 refuted: loops, disconnected, P50 Möbius</text>
  <text x="42" y="290" font-size="11" fill="#9b1c1c">• Permanent 11-walls (immutable static ROM;</text>
  <text x="50" y="304" font-size="11" fill="#9b1c1c">P63 finite-budget measure camouflage)</text>
  <text x="42" y="319" font-size="11" fill="#9b1c1c">• Subcritical mean pinch; deep 50% collapse</text>
  <text x="42" y="334" font-size="11" fill="#9b1c1c">• External size (L,T), law, &amp; sampling measure</text>
  <text x="42" y="358" font-size="10.5" fill="#666">Archive: ../toy_universe/ (+ 3 sub-ACRs, 253 C metrics)</text>

  <!-- Arrow 1->2 -->
  <line x1="318" y1="220" x2="344" y2="220" stroke="#777" stroke-width="2" stroke-dasharray="4,3"/>
  <polygon points="344,215 354,220 344,225" fill="#777"/>

  <!-- Box 2: RGD -->
  <rect x="354" y="76" width="286" height="295" rx="10" fill="#fffaf0" stroke="#d35400" stroke-width="2.2"/>
  <rect x="354" y="76" width="286" height="42" rx="10" fill="#d35400"/>
  <text x="497" y="96" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">2. RGD (Rule R_&gt;=8)</text>
  <text x="497" y="112" text-anchor="middle" font-size="11" fill="#fef5e7">Subsequent Non-Field Candidate — RETIRED</text>
  <text x="368" y="138" font-size="11.5" font-weight="700" fill="#222">Primitives (Dropped Fields &amp; Lattice):</text>
  <text x="368" y="154" font-size="11" fill="#333">• Unlabeled 3-edge-colored cubic graph (gem)</text>
  <text x="368" y="169" font-size="11" fill="#333">• Reversible Dehn twist (r=3 test, r=6 update)</text>
  <text x="368" y="191" font-size="11.5" font-weight="700" fill="#222">What Improved Over TLRU:</text>
  <text x="368" y="207" font-size="11" fill="#1e6b3a">• Conserves connectedness &amp; 2D orientability</text>
  <text x="368" y="222" font-size="11" fill="#1e6b3a">• Exact time-reversal Theta^2 = id</text>
  <text x="368" y="237" font-size="11" fill="#1e6b3a">• No literal finite edge-invariant wall (RGD-4)</text>
  <text x="368" y="259" font-size="11.5" font-weight="700" fill="#222">Why Retired as Total Ontology:</text>
  <text x="368" y="275" font-size="11" fill="#9b1c1c">• t0*t1*t2 conjugacy &amp; Z2^2 sector invariants</text>
  <text x="368" y="290" font-size="11" fill="#9b1c1c">• 108/108 single swaps detonate flat hex vacuum</text>
  <text x="368" y="305" font-size="11" fill="#9b1c1c">• Wall-free G16^(m) covering-tower camouflage</text>
  <text x="376" y="319" font-size="11" fill="#9b1c1c">(m9 vs m10 match to r=16 tracked / r=17 anon)</text>
  <text x="368" y="334" font-size="11" fill="#9b1c1c">• External 2N, initial slice, predicate &amp; measure</text>
  <text x="368" y="358" font-size="10.5" fill="#666">Archive: ../after_tlru/ (52 C metrics)</text>

  <!-- Arrow 2->3 -->
  <line x1="640" y1="220" x2="666" y2="220" stroke="#777" stroke-width="2" stroke-dasharray="4,3"/>
  <polygon points="666,215 676,220 666,225" fill="#777"/>

  <!-- Box 3: PGC-Exact -->
  <rect x="676" y="76" width="276" height="295" rx="10" fill="#f0f7ff" stroke="#1f618d" stroke-width="2.2"/>
  <rect x="676" y="76" width="276" height="42" rx="10" fill="#1f618d"/>
  <text x="814" y="96" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">3. PGC-Exact (reference67)</text>
  <text x="814" y="112" text-anchor="middle" font-size="11" fill="#d6eaf8">Targeted Mechanism — NOT a Total Ontology</text>
  <text x="690" y="138" font-size="11.5" font-weight="700" fill="#222">Primitives (Dissipative Reference Growth):</text>
  <text x="690" y="154" font-size="11" fill="#333">• Anonymous oriented ring Z_L, 3 bits/cell (8 st.)</text>
  <text x="690" y="169" font-size="11" fill="#333">• Exact radius-2 (9-bit) coalescing CA on I_0(L)</text>
  <text x="690" y="191" font-size="11.5" font-weight="700" fill="#222">Established Positive Mechanism:</text>
  <text x="690" y="207" font-size="11" fill="#1e6b3a">• Bypasses REF-1 full-uniform reversible ceiling</text>
  <text x="690" y="222" font-size="11" fill="#1e6b3a">• 0 wipeouts, 0 drift; 100% unique on L=3..13*</text>
  <text x="690" y="237" font-size="11" fill="#1e6b3a">• Exact internal clock dt = L (47,283/47,283)</text>
  <text x="690" y="259" font-size="11.5" font-weight="700" fill="#222">Explicit Boundaries &amp; Refutations:</text>
  <text x="690" y="275" font-size="11" fill="#9b1c1c">• Even-L antipodal &amp; L=15 2:1 pressure locks</text>
  <text x="690" y="290" font-size="11" fill="#9b1c1c">• Periodic k-covers expose only L/k (not L)</text>
  <text x="690" y="305" font-size="11" fill="#9b1c1c">• Off-manifold: 0-photon freeze &amp; clock error</text>
  <text x="690" y="320" font-size="11" fill="#9b1c1c">• REF-4 heuristic; REF-1 fixed-time uniform scope</text>
  <text x="690" y="358" font-size="10.5" fill="#666">Archive: ../reference67/ (41 C metrics)</text>

  <text x="490" y="395" text-anchor="middle" font-size="10.5" fill="#555">*100.00% on L in {3,4,5,7,9,11,13}; 97.39% on L=15; 83.28%–89.90% on even L in {6,8,10,12}. Separate constructions — not a unified theory.</text>
</svg>
"""
    p = FIG_DIR / "fig1_lineage_separation.svg"
    p.write_text(svg, encoding="utf-8")
    return p


def generate_fig2_ref1_vs_pgc(ref67_data: dict) -> Path:
    r1 = ref67_data["REF1_reversible_ceiling"]["by_L"]
    r2 = ref67_data["REF2_pgc_exact_reference_growth"]["exhaustive_by_L"]

    # Plot L from 3 to 15 (x axis) vs Percentage (0 to 100%, y axis)
    W, H = 900, 460
    ml, mr, mt, mb = 75, 40, 65, 70
    pw = W - ml - mr
    ph = H - mt - mb

    def x_pos(L: int) -> float:
        return ml + (L - 3) * (pw / 12.0)

    def y_pos(pct: float) -> float:
        return mt + ph * (1.0 - pct / 100.0)

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Segoe UI, Arial, sans-serif">',
        f'  <rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'  <text x="{W/2:.1f}" y="28" text-anchor="middle" font-size="16" font-weight="700" fill="#1a1a2e">Reversible Full-Uniform Ceiling (REF-1) vs. PGC-Exact Exhaustive Reference Growth</text>',
        f'  <text x="{W/2:.1f}" y="47" text-anchor="middle" font-size="11.5" fill="#555">Exact exhaustive percentages from ../reference67/checks_output.json (Note: REF-1 applies to full uniform Sigma^L, not thin cold slices)</text>',
    ]

    # Grid lines
    for pct in (0, 20, 40, 60, 80, 100):
        y = y_pos(pct)
        lines.append(f'  <line x1="{ml}" y1="{y:.1f}" x2="{W-mr}" y2="{y:.1f}" stroke="#e5e7eb" stroke-width="1"/>')
        lines.append(f'  <text x="{ml-10}" y="{y+4:.1f}" text-anchor="end" font-size="11" fill="#444">{pct}%</text>')

    for L in range(3, 16):
        x = x_pos(L)
        lines.append(f'  <line x1="{x:.1f}" y1="{mt}" x2="{x:.1f}" y2="{mt+ph}" stroke="#f3f4f6" stroke-width="1"/>')
        lines.append(f'  <text x="{x:.1f}" y="{mt+ph+18}" text-anchor="middle" font-size="11" fill="#444">{L}</text>')

    # Axes
    lines.append(f'  <line x1="{ml}" y1="{mt}" x2="{ml}" y2="{mt+ph}" stroke="#222" stroke-width="1.5"/>')
    lines.append(f'  <line x1="{ml}" y1="{mt+ph}" x2="{W-mr}" y2="{mt+ph}" stroke="#222" stroke-width="1.5"/>')
    lines.append(f'  <text x="{ml + pw/2:.1f}" y="{H-18}" text-anchor="middle" font-size="12" font-weight="600" fill="#222">Ring Size L (L=14 omitted in exhaustive JSON)</text>')
    lines.append(f'  <text x="22" y="{mt + ph/2:.1f}" text-anchor="middle" font-size="12" font-weight="600" fill="#222" transform="rotate(-90 22 {mt + ph/2:.1f})">Unique Reference Fraction (%)</text>')

    # Series 1: Theorem REF-1 disjoint bound (L=6..13)
    pts_b = " ".join(f"{x_pos(L):.1f},{y_pos(r1[str(L)]['theorem_ref1_bound_pct']):.1f}" for L in range(6, 14))
    lines.append(f'  <polyline fill="none" stroke="#95a5a6" stroke-width="2" stroke-dasharray="6,4" points="{pts_b}"/>')

    # Series 2: Exact max over all 255 nonzero radius-1 predicates on uniform {0,1}^L (L=6..13)
    pts_r1 = " ".join(f"{x_pos(L):.1f},{y_pos(r1[str(L)]['max_unique_pct']):.1f}" for L in range(6, 14))
    lines.append(f'  <polyline fill="none" stroke="#c0392b" stroke-width="2.5" points="{pts_r1}"/>')
    for L in range(6, 14):
        pct = r1[str(L)]["max_unique_pct"]
        x, y = x_pos(L), y_pos(pct)
        lines.append(f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="#c0392b"/>')
        if L in (6, 9, 11, 13):
            lines.append(f'  <text x="{x:.1f}" y="{y+16:.1f}" text-anchor="middle" font-size="10" fill="#9b1c1c">{pct:.1f}%</text>')

    # Series 3: PGC-Exact exhaustive aperiodic unique growth (L in 3..13, 15)
    pgc_Ls = [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15]
    pts_pgc_main = " ".join(f"{x_pos(L):.1f},{y_pos(r2[str(L)]['unique_pct']):.1f}" for L in range(3, 14))
    lines.append(f'  <polyline fill="none" stroke="#1f618d" stroke-width="2.5" points="{pts_pgc_main}"/>')
    # Dashed segment from L=13 to L=15 (since L=14 is not in exhaustive JSON)
    lines.append(f'  <line x1="{x_pos(13):.1f}" y1="{y_pos(r2["13"]["unique_pct"]):.1f}" x2="{x_pos(15):.1f}" y2="{y_pos(r2["15"]["unique_pct"]):.1f}" stroke="#1f618d" stroke-width="2" stroke-dasharray="4,4"/>')

    for L in pgc_Ls:
        pct = r2[str(L)]["unique_pct"]
        x, y = x_pos(L), y_pos(pct)
        col = "#1e8449" if pct == 100.0 else "#1f618d"
        lines.append(f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="4.8" fill="{col}" stroke="#fff" stroke-width="1"/>')
        if L in (6, 8, 10, 12):
            lines.append(f'  <text x="{x:.1f}" y="{y+16:.1f}" text-anchor="middle" font-size="10" fill="#1f618d">{pct:.1f}%</text>')
        elif L == 15:
            lines.append(f'  <text x="{x-4:.1f}" y="{y+16:.1f}" text-anchor="middle" font-size="10" fill="#1f618d">97.4%</text>')

    # Legend box
    lx, ly = 95, 290
    lines.append(f'  <rect x="{lx}" y="{ly}" width="370" height="82" rx="6" fill="#fafafa" stroke="#d1d5db"/>')
    lines.append(f'  <line x1="{lx+12}" y1="{ly+18}" x2="{lx+38}" y2="{ly+18}" stroke="#1f618d" stroke-width="2.5"/>')
    lines.append(f'  <circle cx="{lx+25}" cy="{ly+18}" r="4" fill="#1e8449"/>')
    lines.append(f'  <text x="{lx+46}" y="{ly+22}" font-size="11" fill="#222">PGC-Exact on aperiodic I_0(L) (green = 100.0%)</text>')
    lines.append(f'  <line x1="{lx+12}" y1="{ly+42}" x2="{lx+38}" y2="{ly+42}" stroke="#c0392b" stroke-width="2.5"/>')
    lines.append(f'  <circle cx="{lx+25}" cy="{ly+42}" r="4" fill="#c0392b"/>')
    lines.append(f'  <text x="{lx+46}" y="{ly+46}" font-size="11" fill="#222">Reversible exact max (all 255 r=1 preds, uniform 2^L)</text>')
    lines.append(f'  <line x1="{lx+12}" y1="{ly+66}" x2="{lx+38}" y2="{ly+66}" stroke="#95a5a6" stroke-width="2" stroke-dasharray="6,4"/>')
    lines.append(f'  <text x="{lx+46}" y="{ly+70}" font-size="11" fill="#555">Theorem REF-1 disjoint-block bound (p=1/8, m=floor(L/3))</text>')

    lines.append("</svg>")
    p = FIG_DIR / "fig2_ref1_vs_pgc.svg"
    p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return p


def generate_fig3_spacetime() -> Path:
    """Render 3 exact side-by-side PGC-Exact spacetime panels:
      (a) L=11 autonomous reference growth + exact dt=11 clock ('00101101110')
      (b) L=15 asymmetric 2:1 photon-pressure resonance ('000001001001101', period 20)
      (c) L=7 off-manifold symmetric 2-pair clock corruption (R=[1,1,0..], L=[1,0..0,1], intervals [1,6])
    """
    panels = []

    # Panel A: L=11 generic aperiodic state -> unique grown breather/stationary clock
    sA = "00101101110"
    MA = [int(c) for c in sA[::-1]]
    panels.append(("A. L=11 Autonomous Growth (dt = 11)", 11, MA, list(MA), list(MA), 34))

    # Panel B: L=15 asymmetric 2:1 photon-pressure resonance
    sB = "000001001001101"
    MB = [int(c) for c in sB[::-1]]
    panels.append(("B. L=15 Asymmetric 2:1 Lock (per = 20)", 15, MB, list(MB), list(MB), 34))

    # Panel C: L=7 off-manifold sym-2 clock corruption
    MC = [1, 0, 0, 0, 0, 0, 0]
    RC = [1, 1, 0, 0, 0, 0, 0]
    LC = [1, 0, 0, 0, 0, 0, 1]
    panels.append(("C. L=7 Off-Manifold Clock Error [1,6]", 7, MC, RC, LC, 34))

    cell = 14
    W, H = 960, 560
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Segoe UI, Arial, sans-serif">',
        f'  <rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'  <text x="{W/2:.1f}" y="26" text-anchor="middle" font-size="16" font-weight="700" fill="#1a1a2e">Exact PGC-Exact Spacetime Traces: Success, 2:1 Resonance Failure, and Off-Manifold Clock Corruption</text>',
        f'  <text x="{W/2:.1f}" y="44" text-anchor="middle" font-size="11" fill="#555">Dark blue = Marker M  |  Orange = Right photon R  |  Teal = Left photon L  |  Purple = R &amp; L coincidence  (Time increases downward, t = 0..33)</text>',
    ]

    x_offsets = [65, 315, 655]
    top_y = 78

    for idx, (title, L, M0, R0, L0, steps) in enumerate(panels):
        ox = x_offsets[idx]
        lines.append(f'  <text x="{ox + (L*cell)/2:.1f}" y="{top_y - 12}" text-anchor="middle" font-size="12.5" font-weight="700" fill="#222">{title}</text>')
        cM, cR, cL = list(M0), list(R0), list(L0)
        for t in range(steps):
            y = top_y + t * cell
            if t % 5 == 0:
                lines.append(f'  <text x="{ox - 6}" y="{y + 10}" text-anchor="end" font-size="9.5" fill="#666">{t}</text>')
            for i in range(L):
                x = ox + i * cell
                if cM[i]:
                    fill = "#1b4f72"
                elif cR[i] and cL[i]:
                    fill = "#8e44ad"
                elif cR[i]:
                    fill = "#e67e22"
                elif cL[i]:
                    fill = "#16a085"
                else:
                    fill = "#f8f9fa"
                lines.append(f'  <rect x="{x}" y="{y}" width="{cell-1}" height="{cell-1}" fill="{fill}" stroke="#e5e7eb" stroke-width="0.4"/>')
            cM, cR, cL = step_pgc_exact(cM, cR, cL)
        # Site axis labels
        for i in range(L):
            if i == 0 or i == L - 1 or i % 3 == 0:
                lines.append(f'  <text x="{ox + i*cell + cell/2:.1f}" y="{top_y + steps*cell + 13}" text-anchor="middle" font-size="9" fill="#666">{i}</text>')

    lines.append("</svg>")
    p = FIG_DIR / "fig3_pgc_spacetime.svg"
    p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return p


def main() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    audit = audit_archives()

    ref67_data = json.loads((NEON_ROOT / "reference67/checks_output.json").read_text(encoding="utf-8"))
    f1 = generate_fig1_lineage()
    f2 = generate_fig2_ref1_vs_pgc(ref67_data)
    f3 = generate_fig3_spacetime()

    audit["generated_figures"] = {
        "fig1_lineage_separation": {"path": "figures/fig1_lineage_separation.svg", "sha256": sha256_file(f1)},
        "fig2_ref1_vs_pgc": {"path": "figures/fig2_ref1_vs_pgc.svg", "sha256": sha256_file(f2)},
        "fig3_pgc_spacetime": {"path": "figures/fig3_pgc_spacetime.svg", "sha256": sha256_file(f3)},
    }

    out_path = CLOSEOUT_DIR / "audit_output.json"
    out_text = json.dumps(audit, indent=2) + "\n"
    out_path.write_text(out_text, encoding="utf-8")
    sha = sha256_file(out_path)
    tot = audit["totals"]
    print(
        f"CLOSEOUT AUDIT PASSED (-O active: {not __debug__}): "
        f"{tot['archived_pcp_os_runs']} PCP-OS runs ({tot['total_pcp_os_metrics_verified']} metrics, "
        f"{tot['total_fail_closed_negative_controls_passed']} neg controls), "
        f"QA checks {tot['qa_checks_passed']}/{tot['qa_checks_scheduled']}, "
        f"3 SVG figures generated, audit_output.json sha256={sha}"
    )


if __name__ == "__main__":
    main()
