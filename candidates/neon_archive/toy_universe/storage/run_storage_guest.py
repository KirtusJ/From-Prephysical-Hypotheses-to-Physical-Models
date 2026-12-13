"""Fail-closed isolated offline PCP-OS guest runner for toy_universe/storage/storage_guest.c.

Cross-checks every emitted ST_CHECK integer metric against
toy_universe/storage/checks_output.json with zero Python `assert` statements,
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

ST_DIR = Path(__file__).resolve().parent
ROOT = ST_DIR.parent.parent
sys.path.insert(0, str(ROOT / "work/pcp-directors"))

import supervise as sv  # noqa: E402


class GuestVerificationError(RuntimeError):
    pass


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise GuestVerificationError(msg)


def expected_metrics(py_ref: dict) -> Dict[str, int]:
    sc1 = py_ref["SC1_vacuum_nogo"]
    sc2 = py_ref["SC2_all_ones_and_wall"]
    sc3 = py_ref["SC3_positive_B46"]
    sc4 = py_ref["SC4_wallfree_and_acquisition"]
    return {
        "sc1_vacuum_escaped": int(sc1["escaped_initial_box"]),
        "sc1_vacuum_trapped": int(sc1["remained_stationary_in_box"]),
        "sc2_b1_trapped": int(sc2["B1_strictly_trapped_for_30_steps"]),
        "sc2_b1_escaped": int(sc2["B1_escaped_box"]),
        "sc2_wall11_bidir_ok": int(sc2["wall_11_bidirectional_tests_passed"]),
        "sc3_arbitrary_delays_ok": sum(1 for v in sc3["arbitrary_delays_k1_to_5_L96"].values() if v["M1_intact"]),
        "sc3_2probe_exact_ok": 1 if sc3["repeated_2probe_L88_t90"]["M1_intact"] else 0,
        "sc3_right_side_GL0_ok": 1 if sc3["right_side_GL0_reflection_L64_t48"]["M1_intact"] else 0,
        "sc4_catalog_total": int(sc4["catalog_6bit_P6_total"]),
        "sc4_catalog_wall": int(sc4["catalog_11wall_count"]),
        "sc4_catalog_wallfree": int(sc4["catalog_wallfree_count"]),
        "sc4_wf_clean": int(sc4["wallfree_single_glider_clean"]),
        "sc4_wf_explosive": int(sc4["wallfree_single_glider_explosive"]),
        "sc4_clean_switches": int(sc4["all31_single_glider_clean_switches"]),
        "sc4_gr_gl_passthrough": int(sc4["two_glider_clean_passthrough"]),
        "sc4_gr_gl_created_stat": int(sc4["two_glider_created_stationary"]),
        "sc4_rev_write_debris_wt": int(sc4["time_reversed_write_ST_wf"]["debris_diff_weight_at_t48"]),
        "sc4_rev_write_debris_span": int(sc4["time_reversed_write_ST_wf"]["debris_diff_span_at_t48"]),
        "sc4_rev_write_exact_ok": 1 if sc4["time_reversed_write_ST_wf"]["exact_recovery_of_ST_wf_and_glider"] else 0,
    }


def verify_guest_serial(serial_text: str, expected: Dict[str, int], elf_sha: str, kernel_sha: str) -> Dict[str, int]:
    require("ended FAULT" not in serial_text and "KERNEL STOPPED:" not in serial_text, "Fault marker in serial log")
    require(
        re.search(rf"starting Research \(\d+ bytes, SHA-256 {re.escape(elf_sha)}\)", serial_text) is not None,
        f"Missing measured Research ELF SHA-256 {elf_sha}",
    )
    require(f"{kernel_sha} (measured; equal" in serial_text, f"Missing measured kernel attestation {kernel_sha}")
    require(re.search(r"^ST_GUEST_ALL_DONE\r?$", serial_text, re.M) is not None, "Missing ST_GUEST_ALL_DONE")
    require("Research ended DONE: exit 0" in serial_text, "Missing 'Research ended DONE: exit 0'")

    pairs = re.findall(r"^ST_CHECK ([A-Za-z0-9_]+) (-?\d+)\r?$", serial_text, re.M)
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
        ("missing_done", serial_text.replace("ST_GUEST_ALL_DONE", "INCOMPLETE")),
        ("duplicate_key", serial_text.replace("ST_GUEST_ALL_DONE", "ST_CHECK sc1_vacuum_escaped 255\nST_GUEST_ALL_DONE")),
        ("extra_key", serial_text.replace("ST_GUEST_ALL_DONE", "ST_CHECK rogue 1\nST_GUEST_ALL_DONE")),
        ("tampered_metric", serial_text.replace("ST_CHECK sc4_catalog_total 31", "ST_CHECK sc4_catalog_total 30", 1)),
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
    parser = argparse.ArgumentParser(description="Fail-closed PCP-OS guest verification for storage ACR.")
    parser.add_argument("--out-dir", type=Path, default=ST_DIR / "guest_run")
    args = parser.parse_args()
    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    checks_path = ST_DIR / "checks_output.json"
    require(checks_path.exists(), f"Missing {checks_path}")
    py_ref = json.loads(checks_path.read_text(encoding="utf-8"))
    expected = expected_metrics(py_ref)

    with tempfile.TemporaryDirectory(dir=ROOT / "work") as tmp:
        folder = Path(tmp)
        shutil.copy(ST_DIR / "storage_guest.c", folder / "research_guest.c")
        sv.HERE = folder
        disk, elf_sha = sv.build(folder)

        cfg = json.loads((sv.VM / "current.json").read_bytes())["command"]
        cfg[cfg.index("-display") + 1] = "none"
        guest_uuid = str(uuid.uuid4())
        cfg[cfg.index("-uuid") + 1] = guest_uuid
        cfg[cfg.index("-name") + 1] = "TLRU storage ACR independent C check"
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
            f"PCP-OS STORAGE GUEST VERIFIED (fail-closed, -O active: {not __debug__}): "
            f"{len(actual)}/{len(expected)} exact integer metrics match Python reference, "
            f"{len(audit)}/7 negative-control rejections passed, "
            f"elf={elf_sha[:16]}..., elapsed={elapsed}s, termination={termination}"
        )


if __name__ == "__main__":
    main()
