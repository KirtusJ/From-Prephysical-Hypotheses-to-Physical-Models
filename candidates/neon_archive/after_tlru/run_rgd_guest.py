"""Fail-closed isolated offline PCP-OS guest runner for after_tlru/rgd_guest.c.

Cross-checks every emitted RGD_CHECK integer metric against
after_tlru/checks_output.json with zero Python `assert` statements,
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

RGD_DIR = Path(__file__).resolve().parent
ROOT = RGD_DIR.parent
sys.path.insert(0, str(ROOT / "work/pcp-directors"))

import supervise as sv  # noqa: E402


class GuestVerificationError(RuntimeError):
    pass


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise GuestVerificationError(msg)


def parity_str_to_mask(s: str) -> int:
    # "(a, b, c)" -> (a<<0)|(b<<1)|(c<<2)
    nums = [int(x) for x in re.findall(r"\d+", s)]
    require(len(nums) == 3, f"Bad parity string: {s}")
    return (nums[0] << 0) | (nums[1] << 1) | (nums[2] << 2)


def expected_metrics(py_ref: dict) -> Dict[str, int]:
    r1 = py_ref["RGD1_exact_2N8"]
    r1_ge8 = r1["rules"]["R_ge8"]
    r1_eq6 = r1["rules"]["R_eq6"]
    r2 = py_ref["RGD2_wall_breaching"]
    r2_adv = r2["adversarial_2N12_isolated_witness"]
    r3 = py_ref["RGD3_hex_torus_5x5"]
    r3_tr = {x["t"]: x for x in r3["canonical_chi0_swap_ballistic"]["trace_t1_to_t6"]}
    r4 = py_ref["RGD4_covering_tower_G16"]
    c9 = r4["covers_m1_to_m10"]["9"]
    c10 = r4["covers_m1_to_m10"]["10"]
    jiso = r4["joint_tracked_spacetime_film_iso_m9_vs_m10_48_substeps"]

    ge8_sym_viol = (
        r1_ge8["invertibility_violations"]
        + r1_ge8["theta_involution_violations"]
        + r1_ge8["theta_time_reversal_violations"]
        + r1_ge8["connectedness_violations"]
        + r1_ge8["bipartiteness_violations"]
        + r1_ge8["face_parity_violations"]
    )
    eq6_sym_viol = (
        r1_eq6["invertibility_violations"]
        + r1_eq6["theta_involution_violations"]
        + r1_eq6["theta_time_reversal_violations"]
        + r1_eq6["connectedness_violations"]
        + r1_eq6["bipartiteness_violations"]
        + r1_eq6["face_parity_violations"]
    )

    return {
        "rgd1_total_bipartite_2N8": int(r1["total_bipartite_2N8"]),
        "rgd1_connected_2N8": int(r1["connected_bipartite_2N8"]),
        "rgd1_disconn_comp_viol": int(r1["disconnected_component_set_violations_R_ge8"]),
        "rgd1_ge8_sym_violations": int(ge8_sym_viol),
        "rgd1_ge8_orbits": int(r1_ge8["total_orbits"]),
        "rgd1_ge8_fixed": int(r1_ge8["fixed_points"]),
        "rgd1_ge8_active_orbits": int(r1_ge8["active_orbits"]),
        "rgd1_ge8_max_period": int(r1_ge8["max_period"]),
        "rgd1_ge8_chi_changing_orbits": int(r1_ge8["chi_changing_orbits"]),
        "rgd1_sector_000": int(r1_ge8["parity_sector_sizes"]["(0, 0, 0)"]),
        "rgd1_sector_011": int(r1_ge8["parity_sector_sizes"]["(0, 1, 1)"]),
        "rgd1_sector_101": int(r1_ge8["parity_sector_sizes"]["(1, 0, 1)"]),
        "rgd1_sector_110": int(r1_ge8["parity_sector_sizes"]["(1, 1, 0)"]),
        "rgd1_eq6_sym_violations": int(eq6_sym_viol),
        "rgd1_eq6_orbits": int(r1_eq6["total_orbits"]),
        "rgd1_eq6_chi_changing_orbits": int(r1_eq6["chi_changing_orbits"]),
        "rgd2_adv12_iso_period2": 1 if r2_adv["isolated_period"] == 2 else 0,
        "rgd2_adv12_iso_frozen": int(r2_adv["isolated_frozen_count"]),
        "rgd2_adv12_shattered_1step": 1 if (r2_adv["shattered_in_substep1"] and r2_adv["shattered_in_fullstep1"]) else 0,
        "rgd2_color1_only_breached_1step": 1 if r2["canonical_gadgets"]["color1_only_2v_digon"]["breached_in_1_step"] else 0,
        "rgd3_vac_ge8_fixed": 1 if r3["vacuum_fixed_R_ge8"] else 0,
        "rgd3_vac_eq6_chi_step1": int(r3["vacuum_chi_after_1step_R_eq6"]),
        "rgd3_total_swaps": int(r3["total_local_2edge_swaps_dist_le_6"]),
        "rgd3_chi0_swaps": int(r3["swaps_preserving_chi0"]),
        "rgd3_chi_neg2_swaps": int(r3["swaps_with_chi_neg2"]),
        "rgd3_ge8_detonated_by_t5": int(r3["R_ge8_full_detonation_by_t5_count"]),
        "rgd3_ge8_chi_t10_min": int(r3["R_ge8_chi_t10_min"]),
        "rgd3_ge8_chi_t10_max": int(r3["R_ge8_chi_t10_max"]),
        "rgd3_eq8_frozen": int(r3["R_eq8_strictly_frozen_count"]),
        "rgd3_canon_t1_diff": int(r3_tr[1]["diff_verts"]),
        "rgd3_canon_t1_rad": int(r3_tr[1]["max_vac_radius"]),
        "rgd3_canon_t1_chi": int(r3_tr[1]["chi"]),
        "rgd3_canon_t4_diff": int(r3_tr[4]["diff_verts"]),
        "rgd3_canon_t4_rad": int(r3_tr[4]["max_vac_radius"]),
        "rgd3_canon_t4_chi": int(r3_tr[4]["chi"]),
        "rgd4_base_period": int(r4["base_period"]),
        "rgd4_m9_conn_bip": 1 if (c9["connected"] and c9["bipartite"]) else 0,
        "rgd4_m9_period": int(c9["period"]),
        "rgd4_m9_comm_viol": int(c9["commutation_violations_48_substeps"]),
        "rgd4_m9_chi_even": int(c9["chi_even"]),
        "rgd4_m9_chi_odd": int(c9["chi_odd"]),
        "rgd4_m9_parity_mask": parity_str_to_mask(c9["parity_sector"]),
        "rgd4_m10_conn_bip": 1 if (c10["connected"] and c10["bipartite"]) else 0,
        "rgd4_m10_period": int(c10["period"]),
        "rgd4_m10_comm_viol": int(c10["commutation_violations_48_substeps"]),
        "rgd4_m10_chi_even": int(c10["chi_even"]),
        "rgd4_m10_chi_odd": int(c10["chi_odd"]),
        "rgd4_m10_parity_mask": parity_str_to_mask(c10["parity_sector"]),
        "rgd4_joint_iso_r1": 1 if jiso["r1"] else 0,
        "rgd4_joint_iso_r2": 1 if jiso["r2"] else 0,
        "rgd4_joint_iso_r3": 1 if jiso["r3"] else 0,
        "rgd4_joint_iso_r4": 1 if jiso["r4"] else 0,
    }


def verify_guest_serial(serial_text: str, expected: Dict[str, int], elf_sha: str, kernel_sha: str) -> Dict[str, int]:
    require("ended FAULT" not in serial_text and "KERNEL STOPPED:" not in serial_text, "Fault marker in serial log")
    require(
        re.search(rf"starting Research \(\d+ bytes, SHA-256 {re.escape(elf_sha)}\)", serial_text) is not None,
        f"Missing measured Research ELF SHA-256 {elf_sha}",
    )
    require(f"{kernel_sha} (measured; equal" in serial_text, f"Missing measured kernel attestation {kernel_sha}")
    require(re.search(r"^RGD_GUEST_ALL_DONE\r?$", serial_text, re.M) is not None, "Missing RGD_GUEST_ALL_DONE")
    require("Research ended DONE: exit 0" in serial_text, "Missing 'Research ended DONE: exit 0'")

    pairs = re.findall(r"^RGD_CHECK ([A-Za-z0-9_]+) (-?\d+)\r?$", serial_text, re.M)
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
        ("missing_done", serial_text.replace("RGD_GUEST_ALL_DONE", "INCOMPLETE")),
        ("duplicate_key", serial_text.replace("RGD_GUEST_ALL_DONE", "RGD_CHECK rgd1_connected_2N8 10224\nRGD_GUEST_ALL_DONE")),
        ("extra_key", serial_text.replace("RGD_GUEST_ALL_DONE", "RGD_CHECK rogue 1\nRGD_GUEST_ALL_DONE")),
        ("tampered_metric", serial_text.replace("RGD_CHECK rgd3_ge8_detonated_by_t5 108", "RGD_CHECK rgd3_ge8_detonated_by_t5 107", 1)),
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
    parser = argparse.ArgumentParser(description="Fail-closed PCP-OS guest verification for post-TLRU RGD ACR.")
    parser.add_argument("--out-dir", type=Path, default=RGD_DIR / "guest_run")
    args = parser.parse_args()
    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    checks_path = RGD_DIR / "checks_output.json"
    require(checks_path.exists(), f"Missing {checks_path}")
    py_ref = json.loads(checks_path.read_text(encoding="utf-8"))
    expected = expected_metrics(py_ref)

    with tempfile.TemporaryDirectory(dir=ROOT / "work") as tmp:
        folder = Path(tmp)
        shutil.copy(RGD_DIR / "rgd_guest.c", folder / "research_guest.c")
        sv.HERE = folder
        disk, elf_sha = sv.build(folder)

        cfg = json.loads((sv.VM / "current.json").read_bytes())["command"]
        cfg[cfg.index("-display") + 1] = "none"
        guest_uuid = str(uuid.uuid4())
        cfg[cfg.index("-uuid") + 1] = guest_uuid
        cfg[cfg.index("-name") + 1] = "Post-TLRU RGD ACR independent C check"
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
            f"PCP-OS RGD GUEST VERIFIED (fail-closed, -O active: {not __debug__}): "
            f"{len(actual)}/{len(expected)} exact integer metrics match Python reference, "
            f"{len(audit)}/7 negative-control rejections passed, "
            f"elf={elf_sha[:16]}..., elapsed={elapsed}s, termination={termination}"
        )


if __name__ == "__main__":
    main()
