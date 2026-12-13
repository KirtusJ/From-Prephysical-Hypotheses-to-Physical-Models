"""Fail-closed isolated offline PCP-OS guest runner for toy_universe/selection/selection_guest.c.

Cross-checks every emitted SEL_CHECK integer metric against
toy_universe/selection/checks_output.json with zero Python `assert` statements,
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
from fractions import Fraction
from pathlib import Path
from typing import Dict

SEL_DIR = Path(__file__).resolve().parent
ROOT = SEL_DIR.parent.parent
sys.path.insert(0, str(ROOT / "work/pcp-directors"))

import supervise as sv  # noqa: E402


class GuestVerificationError(RuntimeError):
    pass


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise GuestVerificationError(msg)


def parse_frac(s: str) -> tuple[int, int]:
    f = Fraction(s)
    return f.numerator, f.denominator


def expected_metrics(py_ref: dict) -> Dict[str, int]:
    s1 = py_ref["SEL1_bulk_projective_L6"]
    s2 = py_ref["SEL2_janus_S_sign_reversal_L8_T10"]
    s3 = py_ref["SEL3_support_invariance_PH_sub_L8"]

    tv_n, tv_d = parse_frac(s1["projective_TV_rational"])
    p00_n, p00_d = parse_frac(s1["mu_iso_T6_blk2_p00_rational"])
    lp_n, lp_d = parse_frac(s2["mu_lab"]["past"]["bayes_rational"])
    lf_n, lf_d = parse_frac(s2["mu_lab"]["fut"]["bayes_rational"])
    ip_n, ip_d = parse_frac(s2["mu_iso"]["past"]["bayes_rational"])
    if_n, if_d = parse_frac(s2["mu_iso"]["fut"]["bayes_rational"])
    lo_n, lo_d = parse_frac(s3["T30_strictly_positive_low_rational"])
    hi_n, hi_d = parse_frac(s3["T30_strictly_positive_high_rational"])

    return {
        "sel1_classes_T6": int(s1["unlabeled_D6xZ2_classes_T6"]),
        "sel1_classes_T7": int(s1["unlabeled_D6xZ2_classes_T7"]),
        "sel1_proj_tv_num": tv_n,
        "sel1_proj_tv_den": tv_d,
        "sel1_proj_diff_histories": int(s1["projective_differing_histories"]),
        "sel1_mu_iso_p00_num": p00_n,
        "sel1_mu_iso_p00_den": p00_d,
        "sel1_phi_orbits": int(s1["phi_orbits_total"]),
        "sel1_projective_orbit_families": int(s1["projective_D6xZ2_orbit_families"]),
        "sel2_janus_labeled": int(s2["labeled_count"]),
        "sel2_janus_classes": int(s2["unlabeled_D8xZ2_classes"]),
        "sel2_mulab_bp_num": lp_n,
        "sel2_mulab_bp_den": lp_d,
        "sel2_mulab_bf_num": lf_n,
        "sel2_mulab_bf_den": lf_d,
        "sel2_muiso_bp_num": ip_n,
        "sel2_muiso_bp_den": ip_d,
        "sel2_muiso_bf_num": if_n,
        "sel2_muiso_bf_den": if_d,
        "sel2_natural_bayes_sign_flip": 1 if s2["natural_bayes_sign_flip_mu_lab_vs_mu_iso"] else 0,
        "sel3_phsub_D8_classes": int(s3["unlabeled_D8_classes"]),
        "sel3_T20_measure_free_ok": 1 if s3["T20_measure_free_exact_100pct"] else 0,
        "sel3_T20_firing_classes": int(s3["T20_firing_class_count"]),
        "sel3_P3360_measure_free_ok": 1 if s3["P3360_measure_free_exact_50pct"] else 0,
        "sel3_T30_low_num": lo_n,
        "sel3_T30_low_den": lo_d,
        "sel3_T30_high_num": hi_n,
        "sel3_T30_high_den": hi_d,
    }


def verify_guest_serial(serial_text: str, expected: Dict[str, int], elf_sha: str, kernel_sha: str) -> Dict[str, int]:
    require("ended FAULT" not in serial_text and "KERNEL STOPPED:" not in serial_text, "Fault marker in serial log")
    require(
        re.search(rf"starting Research \(\d+ bytes, SHA-256 {re.escape(elf_sha)}\)", serial_text) is not None,
        f"Missing measured Research ELF SHA-256 {elf_sha}",
    )
    require(f"{kernel_sha} (measured; equal" in serial_text, f"Missing measured kernel attestation {kernel_sha}")
    require(re.search(r"^SEL_GUEST_ALL_DONE\r?$", serial_text, re.M) is not None, "Missing SEL_GUEST_ALL_DONE")
    require("Research ended DONE: exit 0" in serial_text, "Missing 'Research ended DONE: exit 0'")

    pairs = re.findall(r"^SEL_CHECK ([A-Za-z0-9_]+) (-?\d+)\r?$", serial_text, re.M)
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
        ("missing_done", serial_text.replace("SEL_GUEST_ALL_DONE", "INCOMPLETE")),
        ("duplicate_key", serial_text.replace("SEL_GUEST_ALL_DONE", "SEL_CHECK sel1_classes_T6 237\nSEL_GUEST_ALL_DONE")),
        ("extra_key", serial_text.replace("SEL_GUEST_ALL_DONE", "SEL_CHECK rogue 1\nSEL_GUEST_ALL_DONE")),
        ("tampered_metric", serial_text.replace("SEL_CHECK sel2_janus_classes 176", "SEL_CHECK sel2_janus_classes 175", 1)),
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
    parser = argparse.ArgumentParser(description="Fail-closed PCP-OS guest verification for selection ACR.")
    parser.add_argument("--out-dir", type=Path, default=SEL_DIR / "guest_run")
    args = parser.parse_args()
    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    checks_path = SEL_DIR / "checks_output.json"
    require(checks_path.exists(), f"Missing {checks_path}")
    py_ref = json.loads(checks_path.read_text(encoding="utf-8"))
    expected = expected_metrics(py_ref)

    with tempfile.TemporaryDirectory(dir=ROOT / "work") as tmp:
        folder = Path(tmp)
        shutil.copy(SEL_DIR / "selection_guest.c", folder / "research_guest.c")
        sv.HERE = folder
        disk, elf_sha = sv.build(folder)

        cfg = json.loads((sv.VM / "current.json").read_bytes())["command"]
        cfg[cfg.index("-display") + 1] = "none"
        guest_uuid = str(uuid.uuid4())
        cfg[cfg.index("-uuid") + 1] = guest_uuid
        cfg[cfg.index("-name") + 1] = "TLRU selection ACR independent C check"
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
            f"PCP-OS SELECTION GUEST VERIFIED (fail-closed, -O active: {not __debug__}): "
            f"{len(actual)}/{len(expected)} exact integer metrics match Python reference, "
            f"{len(audit)}/7 negative-control rejections passed, "
            f"elf={elf_sha[:16]}..., elapsed={elapsed}s, termination={termination}"
        )


if __name__ == "__main__":
    main()
