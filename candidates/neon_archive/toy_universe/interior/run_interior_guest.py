"""Fail-closed isolated offline PCP-OS guest runner for toy_universe/interior/interior_guest.c.

Cross-checks every emitted INT_CHECK integer metric against
toy_universe/interior/checks_output.json with zero Python `assert` statements,
enforcing `-nic none`, `snapshot=on`, measured kernel & ELF SHA-256, and
running a 7-case fail-closed negative-control self-test even under `-IBO`.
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

INT_DIR = Path(__file__).resolve().parent
ROOT = INT_DIR.parent.parent
sys.path.insert(0, str(ROOT / "work/pcp-directors"))

import supervise as sv  # noqa: E402


class GuestVerificationError(RuntimeError):
    pass


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise GuestVerificationError(msg)


def expected_metrics(py_ref: dict) -> Dict[str, int]:
    ic1 = py_ref["IC1_equivariance_and_perrin"]
    ic2 = py_ref["IC2_periods_and_glide"]
    ic3 = py_ref["IC3_positive_and_breakdown"]
    ic4 = py_ref["IC4_full_period_obstruction"]
    ic5 = py_ref["IC5_rivals_and_controls"]

    exp: Dict[str, int] = {
        "ic1_equivariance_ok": 1 if ic1["equivariance_512_patches_passed"] else 0,
        "ic1_m0_active_patches": int(ic1["M0_active_3x3_patches_out_of_512"]),
        "ic1_codex_active_patches": int(ic1["Codex_active_3x3_patches_out_of_512"]),
        "ic1_perrin_L8": int(ic1["perrin_period4_counts"]["8"]),
        "ic1_perrin_L10": int(ic1["perrin_period4_counts"]["10"]),
        "ic1_perrin_L12": int(ic1["perrin_period4_counts"]["12"]),
        "ic1_perrin_L13": int(ic1["perrin_period4_counts"]["13"]),
        "ic1_m0_fires_on_perrin": int(ic1["M0_fires_on_all_perrin_orbits"]),
        "ic1_codex_perrin_near": int(ic1["Codex_perrin_full_period_near"]),
        "ic1_codex_perrin_far": int(ic1["Codex_perrin_full_period_far"]),
        "ic2_maxP_L8": int(ic2["by_width"]["8"]["max_P"]),
        "ic2_maxP_L10": int(ic2["by_width"]["10"]["max_P"]),
        "ic2_maxP_L12": int(ic2["by_width"]["12"]["max_P"]),
        "ic2_maxP_L13": int(ic2["by_width"]["13"]["max_P"]),
        "ic2_palindrome_verified_seeds": int(ic2["total_blank_rim_seeds_palindrome_verified"]),
        "ic2_L8_lcm_period": int(ic2["L8_global_lcm_period"]),
        "ic2_glide_s5_ok": 1 if ic2["glide_witness_L8_s5"]["glide_shift4_verified"] else 0,
        "ic2_glide_s5_t4_near": int(ic2["glide_witness_L8_s5"]["M0_at_t4_near"]),
        "ic2_glide_s5_t10_far": int(ic2["glide_witness_L8_s5"]["M0_at_t10_far"]),
        "ic3_T20_pooled_m0_near": int(ic3["T20_pooled_M0_near"]),
        "ic3_T20_pooled_m0_far": int(ic3["T20_pooled_M0_far"]),
        "ic3_all6_first_far_is_t10": 1
        if all(ic3["by_width"][str(L)]["M0_first_far_layer"] == 10 for L in (8, 10, 12, 13, 14, 15))
        else 0,
        "ic4_L8_P3360_m0_near": int(ic4["M0_near"]),
        "ic4_L8_P3360_m0_far": int(ic4["M0_far"]),
        "ic4_L8_P3360_cx_near": int(ic4["Codex_near"]),
        "ic4_L8_P3360_cx_far": int(ic4["Codex_far"]),
        "ic5_R1_rev_toward_rim0": int(ic5["R1_reversed_PH_sub_L8_to_13_T20"]["calls_toward_rim0"]),
        "ic5_R1_rev_toward_far": int(ic5["R1_reversed_PH_sub_L8_to_13_T20"]["calls_toward_far_rim"]),
        "ic5_R2_bulk_L6_near": int(ic5["R2_equilibrium_bulk_L6_T20"]["M0_near"]),
        "ic5_R2_bulk_L6_far": int(ic5["R2_equilibrium_bulk_L6_T20"]["M0_far"]),
        "ic5_A3_mobius_up": int(ic5["A3_active_Mobius_n13_D58"]["M0_calls_toward_j0"]),
        "ic5_A3_mobius_down": int(ic5["A3_active_Mobius_n13_D58"]["M0_calls_toward_j58"]),
        "ic5_A4_PH_S_T16_near": int(ic5["A4_non_blank_rim_L8"]["PH_S_T16"]["M0_near"]),
        "ic5_A4_PH_S_T16_far": int(ic5["A4_non_blank_rim_L8"]["PH_S_T16"]["M0_far"]),
        "ic5_A4_PH_S_T20_near": int(ic5["A4_non_blank_rim_L8"]["PH_S_T20"]["M0_near"]),
        "ic5_A4_PH_S_T20_far": int(ic5["A4_non_blank_rim_L8"]["PH_S_T20"]["M0_far"]),
        "ic5_A4_Janus_S_T16_near": int(ic5["A4_non_blank_rim_L8"]["Janus_S_T16"]["M0_near"]),
        "ic5_A4_Janus_S_T16_far": int(ic5["A4_non_blank_rim_L8"]["Janus_S_T16"]["M0_far"]),
        "ic5_A4_Janus_S_T20_near": int(ic5["A4_non_blank_rim_L8"]["Janus_S_T20"]["M0_near"]),
        "ic5_A4_Janus_S_T20_far": int(ic5["A4_non_blank_rim_L8"]["Janus_S_T20"]["M0_far"]),
    }

    for L in (8, 10, 12, 13, 14, 15):
        w = ic3["by_width"][str(L)]["by_T"]
        exp[f"ic3_L{L}_T20_m0_near"] = int(w["20"]["M0_near"])
        exp[f"ic3_L{L}_T20_m0_far"] = int(w["20"]["M0_far"])
        exp[f"ic3_L{L}_T30_m0_near"] = int(w["30"]["M0_near"])
        exp[f"ic3_L{L}_T30_m0_far"] = int(w["30"]["M0_far"])
        exp[f"ic3_L{L}_T20_cx_near"] = int(w["20"]["Codex_near"])
        exp[f"ic3_L{L}_T20_cx_far"] = int(w["20"]["Codex_far"])
    return exp


def verify_guest_serial(serial_text: str, expected: Dict[str, int], elf_sha: str, kernel_sha: str) -> Dict[str, int]:
    require(
        "ended FAULT" not in serial_text and "KERNEL STOPPED:" not in serial_text,
        "Guest serial log contains fault or kernel stop marker",
    )
    require(
        re.search(rf"starting Research \(\d+ bytes, SHA-256 {re.escape(elf_sha)}\)", serial_text) is not None,
        f"Missing measured Research ELF SHA-256 {elf_sha}",
    )
    require(f"{kernel_sha} (measured; equal" in serial_text, f"Missing measured kernel attestation {kernel_sha}")
    require(re.search(r"^INT_GUEST_ALL_DONE\r?$", serial_text, re.M) is not None, "Missing INT_GUEST_ALL_DONE")
    require("Research ended DONE: exit 0" in serial_text, "Missing kernel reap marker 'Research ended DONE: exit 0'")

    pairs = re.findall(r"^INT_CHECK ([A-Za-z0-9_]+) (-?\d+)\r?$", serial_text, re.M)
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
        ("missing_done", serial_text.replace("INT_GUEST_ALL_DONE", "INCOMPLETE")),
        ("duplicate_key", serial_text.replace("INT_GUEST_ALL_DONE", "INT_CHECK ic1_equivariance_ok 1\nINT_GUEST_ALL_DONE")),
        ("extra_key", serial_text.replace("INT_GUEST_ALL_DONE", "INT_CHECK rogue 1\nINT_GUEST_ALL_DONE")),
        ("tampered_metric", serial_text.replace("INT_CHECK ic3_T20_pooled_m0_near 3730", "INT_CHECK ic3_T20_pooled_m0_near 3729", 1)),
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
    parser = argparse.ArgumentParser(description="Fail-closed PCP-OS guest verification for interior ACR.")
    parser.add_argument("--out-dir", type=Path, default=INT_DIR / "guest_run")
    args = parser.parse_args()
    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    checks_path = INT_DIR / "checks_output.json"
    require(checks_path.exists(), f"Missing {checks_path}")
    py_ref = json.loads(checks_path.read_text(encoding="utf-8"))
    expected = expected_metrics(py_ref)

    with tempfile.TemporaryDirectory(dir=ROOT / "work") as tmp:
        folder = Path(tmp)
        shutil.copy(INT_DIR / "interior_guest.c", folder / "research_guest.c")
        sv.HERE = folder
        disk, elf_sha = sv.build(folder)

        cfg = json.loads((sv.VM / "current.json").read_bytes())["command"]
        cfg[cfg.index("-display") + 1] = "none"
        guest_uuid = str(uuid.uuid4())
        cfg[cfg.index("-uuid") + 1] = guest_uuid
        cfg[cfg.index("-name") + 1] = "TLRU interior reader independent C check"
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
            f"PCP-OS INTERIOR GUEST VERIFIED (fail-closed, -O active: {not __debug__}): "
            f"{len(actual)}/{len(expected)} exact integer metrics match Python reference, "
            f"{len(audit)}/7 negative-control rejections passed, "
            f"elf={elf_sha[:16]}..., elapsed={elapsed}s, termination={termination}"
        )


if __name__ == "__main__":
    main()
