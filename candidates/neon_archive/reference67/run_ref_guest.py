"""Fail-closed isolated offline PCP-OS guest runner for reference67/ref_guest.c.

Cross-checks every emitted REF_CHECK integer metric against
reference67/checks_output.json with zero Python `assert` statements,
enforcing `-nic none`, `snapshot=on`, measured kernel & ELF SHA-256, and
7 fail-closed negative controls even under `-IBO`.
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
from pathlib import Path
from typing import Dict

REF_DIR = Path(__file__).resolve().parent
ROOT = REF_DIR.parent
sys.path.insert(0, str(ROOT / "work/pcp-directors"))

import supervise as sv  # noqa: E402


class GuestVerificationError(RuntimeError):
    pass


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise GuestVerificationError(msg)


def expected_metrics(py_ref: dict) -> Dict[str, int]:
    r1 = py_ref["REF1_reversible_ceiling"]["by_L"]
    r2 = py_ref["REF2_pgc_exact_reference_growth"]
    loc = r2["locality_audit"]
    ex = r2["exhaustive_by_L"]
    r3 = py_ref["REF3_adversarial_multi_marker_refutation"]
    res15 = r3["odd_L15_2to1_pressure_resonance"]
    ant8 = r3["even_L8_antipodal_phase_lock"]
    r4 = py_ref["REF4_adversarial_covers_and_off_manifold"]
    off7 = r4["off_manifold_L7_all_16383_nonempty_photons"]
    sym2 = r4["off_manifold_sym2_clock_corruption_witness_L7"]

    checked_Ls = ("7", "8", "9", "10", "11", "13", "15")
    return {
        "ref1_L6_max_unique": int(r1["6"]["max_unique_any_r1_pred"]),
        "ref1_L9_max_unique": int(r1["9"]["max_unique_any_r1_pred"]),
        "ref1_L11_max_unique": int(r1["11"]["max_unique_any_r1_pred"]),
        "ref1_L13_max_unique": int(r1["13"]["max_unique_any_r1_pred"]),
        "ref2_locality_9bit_mismatches": int(loc["core_9bit_exterior_mismatches"]),
        "ref2_radius1_insufficient": 1 if loc["radius1_insufficiency_witness_confirmed"] else 0,
        "ref2_L7_unique": int(ex["7"]["unique_grown"]),
        "ref2_L8_unique": int(ex["8"]["unique_grown"]),
        "ref2_L9_unique": int(ex["9"]["unique_grown"]),
        "ref2_L10_unique": int(ex["10"]["unique_grown"]),
        "ref2_L10_multi_sym": int(ex["10"]["multi_sym"]),
        "ref2_L10_multi_asym": int(ex["10"]["multi_asym"]),
        "ref2_L11_unique": int(ex["11"]["unique_grown"]),
        "ref2_L13_unique": int(ex["13"]["unique_grown"]),
        "ref2_L15_aperiodic": int(ex["15"]["aperiodic_states"]),
        "ref2_L15_unique": int(ex["15"]["unique_grown"]),
        "ref2_L15_multi_sym": int(ex["15"]["multi_sym"]),
        "ref2_L15_multi_asym": int(ex["15"]["multi_asym"]),
        "ref2_total_wipeouts": sum(int(ex[k]["wipeouts"]) for k in checked_Ls),
        "ref2_total_mono_violations": sum(int(ex[k]["monotone_violations"]) for k in checked_Ls),
        "ref2_total_drifting": sum(int(ex[k]["unique_drifting"]) for k in checked_Ls),
        "ref2_total_clock_violations": sum(int(ex[k]["unique_clock_violations"]) for k in checked_Ls),
        "ref3_L15_res_transient": int(res15["transient_t"]),
        "ref3_L15_res_period": int(res15["attractor_period"]),
        "ref3_L15_res_markers": int(res15["marker_count"]),
        "ref3_L15_res_gap0": int(res15["gaps"][0]),
        "ref3_L15_res_gap1": int(res15["gaps"][1]),
        "ref3_L15_res_photons": int(res15["total_photons"]),
        "ref3_L15_res_rot_period": int(res15["attractor_rotational_period"]),
        "ref3_L8_antip_period": int(ant8["attractor_period"]),
        "ref3_L8_antip_markers": int(ant8["marker_count"]),
        "ref3_L8_antip_rot_period": int(ant8["attractor_rotational_period"]),
        "ref4_L6_2cover_clock": int(r4["periodic_covers"]["L6_2cover"]["local_clock_interval"]),
        "ref4_L12_3cover_clock": int(r4["periodic_covers"]["L12_3cover"]["local_clock_interval"]),
        "ref4_zero_photon_frozen": 1 if r4["off_manifold_zero_photon_frozen"] else 0,
        "ref4_off_L7_span1": int(off7["self_healed_span1"]),
        "ref4_off_L7_span2": int(off7["self_healed_span2"]),
        "ref4_off_L7_drifting": int(off7["drifting_count"]),
        "ref4_off_L7_clock_corrupted": int(off7["clock_corrupted_count"]),
        "ref4_sym2_min_interval": int(min(sym2["hit_intervals"])),
        "ref4_sym2_max_interval": int(max(sym2["hit_intervals"])),
    }


def verify_guest_serial(serial_text: str, expected: Dict[str, int], elf_sha: str, kernel_sha: str) -> Dict[str, int]:
    require("ended FAULT" not in serial_text and "KERNEL STOPPED:" not in serial_text, "Fault marker in serial log")
    require(
        re.search(rf"starting Research \(\d+ bytes, SHA-256 {re.escape(elf_sha)}\)", serial_text) is not None,
        f"Missing measured Research ELF SHA-256 {elf_sha}",
    )
    require(f"{kernel_sha} (measured; equal" in serial_text, f"Missing measured kernel attestation {kernel_sha}")
    require(re.search(r"^REF_GUEST_ALL_DONE\r?$", serial_text, re.M) is not None, "Missing REF_GUEST_ALL_DONE")
    require("Research ended DONE: exit 0" in serial_text, "Missing 'Research ended DONE: exit 0'")

    pairs = re.findall(r"^REF_CHECK ([A-Za-z0-9_]+) (-?\d+)\r?$", serial_text, re.M)
    actual: Dict[str, int] = {}
    dups = []
    for k, v in pairs:
        if k in actual:
            dups.append(k)
        actual[k] = int(v)
    require(not dups, f"Duplicate keys: {dups}")

    missing = sorted(set(expected.keys()) - set(actual.keys()))
    extra = sorted(set(actual.keys()) - set(expected.keys()))
    require(not missing and not extra, f"Key mismatch: missing={missing}, extra={extra}")

    mismatches = {k: {"expected": expected[k], "actual": actual[k]} for k in expected if actual[k] != expected[k]}
    require(not mismatches, f"Mismatches vs Python reference: {mismatches}")
    return actual


def run_self_test(serial_text: str, expected: Dict[str, int], elf_sha: str, kernel_sha: str) -> dict:
    cases = [
        ("missing_elf", serial_text.replace(elf_sha, "0" * 64)),
        ("missing_kernel", serial_text.replace(kernel_sha, "f" * 64)),
        ("fault_injected", serial_text + "\nResearch ended FAULT\n"),
        ("missing_done", serial_text.replace("REF_GUEST_ALL_DONE", "INCOMPLETE")),
        ("duplicate_key", serial_text.replace("REF_GUEST_ALL_DONE", "REF_CHECK ref2_L13_unique 8190\nREF_GUEST_ALL_DONE")),
        ("extra_key", serial_text.replace("REF_GUEST_ALL_DONE", "REF_CHECK rogue 1\nREF_GUEST_ALL_DONE")),
        ("tampered_metric", serial_text.replace("REF_CHECK ref2_L15_unique 31875", "REF_CHECK ref2_L15_unique 31874", 1)),
    ]
    audit = {}
    for name, bad in cases:
        rejected = False
        reason = ""
        try:
            verify_guest_serial(bad, expected, elf_sha, kernel_sha)
        except GuestVerificationError as exc:
            rejected = True
            reason = str(exc)
        require(rejected, f"Self-test failed to reject {name}")
        audit[name] = {"rejected": True, "reason": reason[:140]}
    return audit


def main() -> None:
    parser = argparse.ArgumentParser(description="Fail-closed PCP-OS guest verification for reference67 ACR.")
    parser.add_argument("--out-dir", type=Path, default=REF_DIR / "guest_run")
    args = parser.parse_args()
    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    checks_path = REF_DIR / "checks_output.json"
    require(checks_path.exists(), f"Missing {checks_path}")
    py_ref = json.loads(checks_path.read_text(encoding="utf-8"))
    expected = expected_metrics(py_ref)

    with tempfile.TemporaryDirectory(dir=ROOT / "work") as tmp:
        folder = Path(tmp)
        shutil.copy(REF_DIR / "ref_guest.c", folder / "research_guest.c")
        sv.HERE = folder
        disk, elf_sha = sv.build(folder)

        cfg = json.loads((sv.VM / "current.json").read_bytes())["command"]
        cfg[cfg.index("-display") + 1] = "none"
        guest_uuid = str(uuid.uuid4())
        cfg[cfg.index("-uuid") + 1] = guest_uuid
        cfg[cfg.index("-name") + 1] = "reference67 PGC-Exact ACR independent C check"
        cfg[cfg.index("-qmp") + 1] = "tcp:127.0.0.1:0,server=on,wait=off"
        cfg = [arg.replace(str(sv.VM / "pcp-research.raw"), str(disk)) for arg in cfg]

        require("-nic" in cfg and cfg[cfg.index("-nic") + 1] == "none", "Missing '-nic none'")
        require(any("snapshot=on" in arg for arg in cfg), "Missing 'snapshot=on'")
        shutil.copy(sv.VM / "firmware/edk2-i386-vars.fd", folder / "vars.fd")

        t0 = time.monotonic()
        with (folder / "err.log").open("wb") as err:
            proc = subprocess.Popen(
                cfg, cwd=folder, creationflags=subprocess.CREATE_NO_WINDOW, stdout=err, stderr=err
            )
            termination = "UNKNOWN"
            try:
                serial_path = folder / "serial.log"
                serial_text = ""
                for _ in range(600):
                    if serial_path.exists():
                        serial_text = serial_path.read_text(errors="replace")
                    if "Research ended DONE: exit 0" in serial_text:
                        break
                    if proc.poll() is not None or "ended FAULT" in serial_text or "KERNEL STOPPED:" in serial_text:
                        raise GuestVerificationError(
                            "Guest faulted:\n" + serial_text[-1500:] + "\nSTDERR:\n" + (folder / "err.log").read_text(errors="replace")[-1000:]
                        )
                    time.sleep(0.2)
                else:
                    raise TimeoutError("Guest timed out:\n" + serial_text[-1500:])
            finally:
                if proc.poll() is None:
                    proc.terminate()
                rc = proc.wait(timeout=15)
                termination = f"CONFIRMED (exit_code={rc})"

        elapsed = round(time.monotonic() - t0, 3)
        serial_text = (folder / "serial.log").read_text(errors="replace")
        actual = verify_guest_serial(serial_text, expected, elf_sha, sv.MEASURE["kernel"])
        audit = run_self_test(serial_text, expected, elf_sha, sv.MEASURE["kernel"])

        shutil.copy(folder / "serial.log", out_dir / "serial.log")
        receipt = {
            "guest_uuid": guest_uuid,
            "elf_sha256": elf_sha,
            "kernel_sha256": sv.MEASURE["kernel"],
            "disk_base_sha256": sv.MEASURE["disk"],
            "serial_log_sha256": sv.digest(out_dir / "serial.log"),
            "elapsed_seconds": elapsed,
            "termination": termination,
            "python_optimize_active": not __debug__,
            "metrics_verified_count": len(actual),
            "expected_metrics_count": len(expected),
            "mismatches_vs_python_reference": 0,
            "fail_closed_negative_controls_passed": len(audit),
            "fail_closed_audit": audit,
            "guest_metrics": actual,
        }
        (out_dir / "verification.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
        print(
            f"PCP-OS REF67 GUEST VERIFIED (fail-closed, -O active: {not __debug__}): "
            f"{len(actual)}/{len(expected)} exact integer metrics match Python reference, "
            f"{len(audit)}/7 negative-control rejections passed, "
            f"elf={elf_sha[:16]}..., elapsed={elapsed}s, termination={termination}"
        )


if __name__ == "__main__":
    main()
