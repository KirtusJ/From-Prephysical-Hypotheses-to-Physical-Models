"""Build, boot, verify via serial readback, and cleanly close an isolated offline
PCP-OS guest running toy_universe/tlru_guest.c, cross-checking every emitted
integer metric fail-closed against toy_universe/checks_output.json.

Hardened safeguards:
  - Zero Python `assert` statements (works identically under `python -O` / `-OO`).
  - Refuses to boot without `-nic none` and `snapshot=on`.
  - Verifies measured PCP-OS kernel SHA-256 and Research ELF SHA-256.
  - Verifies zero faults, exact key set (no duplicates/missing/extra), and 0 mismatches.
  - Includes `--self-test` fail-closed negative-control audit of the serial verifier.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
import uuid
from fractions import Fraction
from pathlib import Path
from typing import Dict

TOY_DIR = Path(__file__).resolve().parent
ROOT = TOY_DIR.parent
sys.path.insert(0, str(ROOT / "work/pcp-directors"))

import supervise as sv  # noqa: E402


class GuestVerificationError(RuntimeError):
    """Raised unconditionally when any guest launch or verification invariant fails."""


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise GuestVerificationError(msg)


def parse_frac(s: str) -> tuple[int, int]:
    f = Fraction(s)
    return f.numerator, f.denominator


def expected_metrics_from_python(py_ref: dict) -> Dict[str, int]:
    c1 = py_ref["C1_rule_census"]
    c2 = py_ref["C2_topology_witnesses"]
    c3 = py_ref["C3_bulk_and_torus_L6_T8"]
    c5_orb = py_ref["C5_orbit_and_pinch"]["L6_orbit_decomposition"]
    c5_sc = py_ref["C5_orbit_and_pinch"]["pinch_scaling_L6_to_L12"]
    c6 = py_ref["C4_C6_head_to_head_L8_T10"]

    exp: Dict[str, int] = {
        "c1_total_rules": int(c1["total_vacuum_preserving_symmetric_rules"]),
        "c1_linear_rules": len(c1["linear_rule_ids"]),
        "c1_nonlinear_rules": int(c1["nonlinear_count"]),
        "c1_nonpal_janus0_rules_L8": int(c1["rules_with_nonpal_janus0_at_L8_T_le_14_count"]),
        "c2_cylinder_valid": 1 if c2["cylinder"]["valid"] else 0,
        "c2_torus_valid": 1 if c2["torus"]["valid"] else 0,
        "c2_twisted_torus_valid": 1 if c2["twisted_torus"]["valid"] else 0,
        "c2_klein_bottle_valid": 1 if c2["klein_bottle"]["valid"] else 0,
        "c2_disconnected_union_valid": 1 if c2["disconnected_union"]["valid"] else 0,
        "c2_neg_broken_plaquette_valid": 1 if c2["neg_control_broken_plaquette"]["valid"] else 0,
        "c2_neg_bulk_defect_valid": 1 if c2["neg_control_bulk_defect"]["valid"] else 0,
        "c4_thm3_all18_ok": 1 if c6["theorem3_verified_ensemble_count"] == 18 else 0,
        "c6_thm5_wing_duality_all3_ok": 1 if c6["theorem5_wing_duality_verified_rules"] == 3 else 0,
    }

    for rname, tag in (("54R", "r54"), ("22R", "r22"), ("90R", "r90")):
        # C3 & C5 L=6
        b3 = c3[rname]
        o5 = c5_orb[rname]
        sub_n, sub_d = parse_frac(o5["regimes"]["sub"]["exact_orbit_avg_rational"])
        z_n, z_d = parse_frac(o5["regimes"]["0"]["exact_orbit_avg_rational"])
        exp[f"{tag}_bulk_ok"] = 1 if b3["bulk_exact_past_eq_fut"] else 0
        exp[f"{tag}_torus_n"] = int(b3["torus_count"])
        exp[f"{tag}_torus_sym"] = 1 if b3["torus_exact_past_eq_fut"] else 0
        exp[f"{tag}_L6_orbits"] = int(o5["num_orbits"])
        exp[f"{tag}_L6_maxorb"] = int(o5["top5_orbit_lengths"][0])
        exp[f"{tag}_L6_thm4_ok"] = 1
        exp[f"{tag}_L6_sub_num"] = sub_n
        exp[f"{tag}_L6_sub_den"] = sub_d
        exp[f"{tag}_L6_z_num"] = z_n
        exp[f"{tag}_L6_z_den"] = z_d

        # C5 L=12 pinch
        sc12 = c5_sc[rname]["12"]
        for Tcur in ("10", "15", "20"):
            exp[f"{tag}_L12_j0_T{Tcur}"] = int(sc12["janus0_nontriv"][Tcur])
            exp[f"{tag}_L12_jsub_T{Tcur}"] = int(sc12["janus_sub_nontriv"][Tcur])

        # C4/C6 L=8, T=10
        h2h = c6["head_to_head"][rname]
        ens = h2h["ensembles"]
        tv_j0_n, tv_j0_d = parse_frac(ens["Janus-0"]["TV_S1_vs_PH_rational"])
        tv_js_n, tv_js_d = parse_frac(ens["Janus-S"]["TV_S1_vs_PH_rational"])
        exp[f"{tag}_phsub_n"] = int(ens["PH-sub"]["count"])
        exp[f"{tag}_jsub_n"] = int(ens["Janus-sub"]["count"])
        exp[f"{tag}_j0_n"] = int(ens["Janus-0"]["count"])
        exp[f"{tag}_js_n"] = int(ens["Janus-S"]["count"])
        exp[f"{tag}_phs_n"] = int(ens["PH-S"]["count"])
        exp[f"{tag}_dca_goe"] = int(h2h["garden_of_eden_states_L8"])
        exp[f"{tag}_phsub_bp2"] = int(ens["PH-sub"]["t3_dt2_past"]["bayes_correct_int"])
        exp[f"{tag}_phsub_bf2"] = int(ens["PH-sub"]["t3_dt2_fut"]["bayes_correct_int"])
        exp[f"{tag}_js_bp2"] = int(ens["Janus-S"]["t3_dt2_past"]["bayes_correct_int"])
        exp[f"{tag}_js_bf2"] = int(ens["Janus-S"]["t3_dt2_fut"]["bayes_correct_int"])
        exp[f"{tag}_dca_bp2"] = int(ens["Rival-DCA"]["t3_dt2_past"]["bayes_correct_int"])
        exp[f"{tag}_dca_bf2"] = int(ens["Rival-DCA"]["t3_dt2_fut"]["bayes_correct_int"])
        exp[f"{tag}_tv_j0_num"] = tv_j0_n
        exp[f"{tag}_tv_j0_den"] = tv_j0_d
        exp[f"{tag}_tv_js_num"] = tv_js_n
        exp[f"{tag}_tv_js_den"] = tv_js_d

        # Janus-S T-scaling
        ts = c6["janus_S_T_scaling"][rname]
        for Tcur in (6, 8, 12, 14, 16, 18, 20):
            exp[f"{tag}_js_T{Tcur}"] = int(ts[str(Tcur)]["count"])

    return exp


def verify_guest_serial(
    serial_text: str,
    expected: Dict[str, int],
    elf_sha: str,
    kernel_sha: str,
) -> Dict[str, int]:
    require(
        "ended FAULT" not in serial_text and "KERNEL STOPPED:" not in serial_text,
        "Guest serial log contains fault or kernel stop marker",
    )
    require(
        re.search(
            rf"starting Research \(\d+ bytes, SHA-256 {re.escape(elf_sha)}\)",
            serial_text,
        )
        is not None,
        f"Guest serial log missing measured Research ELF SHA-256 {elf_sha}",
    )
    require(
        f"{kernel_sha} (measured; equal" in serial_text,
        f"Guest serial log missing measured kernel attestation {kernel_sha}",
    )
    require(
        re.search(r"^TLRU_GUEST_ALL_DONE\r?$", serial_text, re.M) is not None,
        "Guest serial log missing TLRU_GUEST_ALL_DONE completion marker",
    )
    require(
        "Research ended DONE: exit 0" in serial_text,
        "Guest serial log missing kernel reap marker 'Research ended DONE: exit 0'",
    )

    pairs = re.findall(r"^TLRU_CHECK ([A-Za-z0-9_]+) (-?\d+)\r?$", serial_text, re.M)
    actual: Dict[str, int] = {}
    duplicates = []
    for k, v in pairs:
        if k in actual:
            duplicates.append(k)
        actual[k] = int(v)
    require(not duplicates, f"Duplicate TLRU_CHECK keys: {duplicates}")

    missing = sorted(set(expected.keys()) - set(actual.keys()))
    extra = sorted(set(actual.keys()) - set(expected.keys()))
    require(not missing and not extra, f"Key-set mismatch: missing={missing}, extra={extra}")

    mismatches = {
        k: {"expected": expected[k], "actual": actual[k]}
        for k in expected
        if actual[k] != expected[k]
    }
    require(not mismatches, f"Guest vs Python reference mismatches: {mismatches}")
    return actual


def run_fail_closed_self_test(serial_text: str, expected: Dict[str, int], elf_sha: str, kernel_sha: str) -> dict:
    """Negative-control audit of verify_guest_serial (must reject every tampered log even under -O)."""
    cases = [
        ("missing_elf_attestation", serial_text.replace(elf_sha, "0" * 64)),
        ("missing_kernel_attestation", serial_text.replace(kernel_sha, "f" * 64)),
        ("fault_marker_injected", serial_text + "\nResearch ended FAULT\n"),
        ("missing_done_marker", serial_text.replace("TLRU_GUEST_ALL_DONE", "INCOMPLETE")),
        ("duplicate_key", serial_text.replace("TLRU_GUEST_ALL_DONE", "TLRU_CHECK c1_total_rules 32\nTLRU_GUEST_ALL_DONE")),
        ("extra_unknown_key", serial_text.replace("TLRU_GUEST_ALL_DONE", "TLRU_CHECK rogue_key 1\nTLRU_GUEST_ALL_DONE")),
        ("tampered_metric_value", serial_text.replace("TLRU_CHECK r54_js_n 3965", "TLRU_CHECK r54_js_n 3964", 1)),
    ]
    audit = {}
    for cname, bad_log in cases:
        rejected = False
        reason = ""
        try:
            verify_guest_serial(bad_log, expected, elf_sha, kernel_sha)
        except GuestVerificationError as exc:
            rejected = True
            reason = str(exc)
        require(rejected, f"Fail-closed self-test FAILED to reject case: {cname}")
        audit[cname] = {"rejected": True, "reason": reason[:140]}
    return audit


def main() -> None:
    parser = argparse.ArgumentParser(description="Fail-closed PCP-OS guest verification for TLRU ACR.")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=TOY_DIR / "guest_run",
        help="Output directory inside toy_universe/ for serial.log and verification.json",
    )
    args = parser.parse_args()
    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    checks_path = TOY_DIR / "checks_output.json"
    require(checks_path.exists(), f"Missing {checks_path}; run tlru_verify.py first")
    py_ref = json.loads(checks_path.read_text(encoding="utf-8"))
    expected = expected_metrics_from_python(py_ref)

    with tempfile.TemporaryDirectory(dir=ROOT / "work") as tmp:
        folder = Path(tmp)
        shutil.copy(TOY_DIR / "tlru_guest.c", folder / "research_guest.c")
        sv.HERE = folder
        disk, elf_sha = sv.build(folder)

        cfg = json.loads((sv.VM / "current.json").read_bytes())["command"]
        cfg[cfg.index("-display") + 1] = "none"
        guest_uuid = str(uuid.uuid4())
        cfg[cfg.index("-uuid") + 1] = guest_uuid
        cfg[cfg.index("-name") + 1] = "TLRU ACR independent C check"
        cfg[cfg.index("-qmp") + 1] = "tcp:127.0.0.1:0,server=on,wait=off"
        cfg = [arg.replace(str(sv.VM / "pcp-research.raw"), str(disk)) for arg in cfg]

        # Enforce offline + snapshot safeguards fail-closed even under -O
        require(
            "-nic" in cfg and cfg[cfg.index("-nic") + 1] == "none",
            "Refusing to boot guest without '-nic none' offline isolation",
        )
        require(
            any("snapshot=on" in arg for arg in cfg),
            "Refusing to boot guest without disk snapshot=on",
        )

        shutil.copy(sv.VM / "firmware/edk2-i386-vars.fd", folder / "vars.fd")

        t0 = time.monotonic()
        with (folder / "err.log").open("wb") as err:
            proc = subprocess.Popen(
                cfg,
                cwd=folder,
                creationflags=subprocess.CREATE_NO_WINDOW,
                stdout=err,
                stderr=err,
            )
            termination_status = "UNKNOWN"
            try:
                serial_path = folder / "serial.log"
                serial_text = ""
                for _ in range(600):
                    if serial_path.exists():
                        serial_text = serial_path.read_text(errors="replace")
                    if "Research ended DONE: exit 0" in serial_text:
                        break
                    if (
                        proc.poll() is not None
                        or "ended FAULT" in serial_text
                        or "KERNEL STOPPED:" in serial_text
                    ):
                        raise GuestVerificationError(
                            "Guest faulted or exited early:\n"
                            + serial_text[-1500:]
                            + "\nSTDERR:\n"
                            + (folder / "err.log").read_text(errors="replace")[-1000:]
                        )
                    time.sleep(0.2)
                else:
                    raise TimeoutError("Guest timed out:\n" + serial_text[-1500:])
            finally:
                if proc.poll() is None:
                    proc.terminate()
                rc = proc.wait(timeout=15)
                termination_status = f"CONFIRMED (exit_code={rc})"

        elapsed = round(time.monotonic() - t0, 3)

        serial_text = (folder / "serial.log").read_text(errors="replace")
        actual = verify_guest_serial(
            serial_text=serial_text,
            expected=expected,
            elf_sha=elf_sha,
            kernel_sha=sv.MEASURE["kernel"],
        )
        audit = run_fail_closed_self_test(
            serial_text=serial_text,
            expected=expected,
            elf_sha=elf_sha,
            kernel_sha=sv.MEASURE["kernel"],
        )

        shutil.copy(folder / "serial.log", out_dir / "serial.log")
        serial_sha = sv.digest(out_dir / "serial.log")
        receipt = {
            "guest_uuid": guest_uuid,
            "elf_sha256": elf_sha,
            "kernel_sha256": sv.MEASURE["kernel"],
            "disk_base_sha256": sv.MEASURE["disk"],
            "serial_log_sha256": serial_sha,
            "elapsed_seconds": elapsed,
            "termination": termination_status,
            "python_optimize_active": not __debug__,
            "metrics_verified_count": len(actual),
            "expected_metrics_count": len(expected),
            "mismatches_vs_python_reference": 0,
            "fail_closed_negative_controls_passed": len(audit),
            "fail_closed_audit": audit,
            "guest_metrics": actual,
        }
        (out_dir / "verification.json").write_text(
            json.dumps(receipt, indent=2) + "\n", encoding="utf-8"
        )
        print(
            f"PCP-OS TLRU GUEST VERIFIED (fail-closed, -O active: {not __debug__}): "
            f"{len(actual)}/{len(expected)} exact integer metrics match Python reference, "
            f"{len(audit)}/7 negative-control rejections passed, "
            f"elf={elf_sha[:16]}..., elapsed={elapsed}s, termination={termination_status}"
        )


if __name__ == "__main__":
    main()
