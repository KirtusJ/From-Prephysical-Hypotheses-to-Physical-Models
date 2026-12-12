#!/usr/bin/env python3
"""Replay six pinned Lean developments and three deliberate rejection controls.

This is a source-specific verification driver, not a general Lean parser or a
replacement for Lean's kernel. It appends axiom queries for every theorem in
these exact, reviewed single-namespace files. Python does not prove the results.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / ".verification"
MATHLIB = "c44e0c8ee63ca166450922a373c7409c5d26b00b"
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
SOURCES = {
    "FiniteSpectralBounds.lean": (
        "StaticResponse", 39,
        "2cbd3d6038bc65ac0e335ca530246166b20318b8bf6c6c543a2410136ff966f1"),
    "TwoPortSharp.lean": (
        "StaticResponse.TwoPort", 20,
        "c73b9dafe5d190c38826b88f84456f63ed33a61e516ca90ffafa72d9bc61b9bb"),
    "RevisionV2WeakLine.lean": (
        "StaticResponse.RevisionV2", 12,
        "52b50d3520a6afdb8a5290755d0dc204bea6f6b85ba9b83ff4a04e8cacee0001"),
    "RescaledNegativeFamily.lean": (
        "StaticResponse.RescaledNegative", 16,
        "118db39c698a0d18ad40a43dd0687a47ebbd059b5ef59ae665f71839cd174d6f"),
    "FixedGapKurtosis.lean": (
        "StaticResponse.FixedGap", 11,
        "e95a0c6e1300d7df0cd946194d5a88334e097b3598e794fbc56fc4ef048e0ed1"),
    "TailThresholdCertificate.lean": (
        "StaticResponse.Threshold", 14,
        "4d5ac5c073151bec7d9e8a5003e92ecfca84203aa5e8c879e750ab1033a53ba4"),
}
CONTROLS = {
    "UncertifiedFloorMustFail": (
        "FiniteSpectralBounds.lean",
        """
example : (-1 : ℝ) ≤ StaticResponse.floorRatio Finset.univ
    StaticResponse.falseFloorWeight StaticResponse.falseFloorGap 1 0 := by
  rw [StaticResponse.uncertified_floor_value]
  norm_num
"""),
    "StrictEndpointMustFail": (
        "TwoPortSharp.lean",
        """
example : StaticResponse.TwoPort.sharpBound 0 <
    StaticResponse.TwoPort.csBound 0 := by
  norm_num [StaticResponse.TwoPort.sharpBound, StaticResponse.TwoPort.csBound]
"""),
    "RoundedThresholdMustFail": (
        "TailThresholdCertificate.lean",
        """
set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
example : StaticResponse.Threshold.roundedRatio < (1 / 20 : ℝ) := by
  norm_num [StaticResponse.Threshold.roundedRatio, StaticResponse.Threshold.taylor,
    Finset.sum_range_succ, Nat.factorial]
"""),
}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def run(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(args, cwd=ROOT, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", check=False)


def checked_run(args: list[str]) -> str:
    result = run(args)
    if result.returncode:
        raise RuntimeError(f"Command failed ({result.returncode}): {args}\n"
                           f"{result.stdout}{result.stderr}")
    return result.stdout.strip()


def compile_file(path: Path) -> tuple[int, str, str]:
    relative = path.relative_to(ROOT).as_posix()
    result = run(["lake", "env", "lean", relative])
    output = result.stdout + result.stderr
    logfile = path.with_suffix(".log")
    logfile.write_text(output, encoding="utf-8")
    return result.returncode, output, logfile.relative_to(ROOT).as_posix()


def main() -> int:
    OUT.mkdir(exist_ok=True)
    summary = {
        "observed_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "Six exact Lean developments: finite spectral/matrix results and a real-exponential threshold bound; no physical, thermal, Gaussian-regression or global-fit certification",
        "driver_sha256": digest(Path(__file__).read_bytes()),
        "accepted": [], "expected_rejections": [], "status": "IN_PROGRESS",
    }
    destination = ROOT / "verification_summary.json"
    summary_temporary = OUT / "verification_summary.pending.json"

    def save_summary() -> None:
        summary_temporary.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n",
                                     encoding="utf-8")
        summary_temporary.replace(destination)

    # Replace any older PASS before starting a new run. If interrupted, this
    # run remains visibly incomplete instead of inheriting a stale result.
    save_summary()
    source_snapshots: dict[str, str] = {}
    try:
        version = checked_run(["lake", "env", "lean", "--version"])
        if not re.search(r"\bversion 4\.19\.0\b", version):
            raise RuntimeError(f"Unexpected Lean version: {version}")
        manifest = json.loads((ROOT / "lake-manifest.json").read_text())
        package = next(p for p in manifest["packages"] if p["name"] == "mathlib")
        if package["rev"] != MATHLIB:
            raise RuntimeError("The mathlib manifest pin changed")
        head = checked_run(["git", "-C", ".lake/packages/mathlib", "rev-parse", "HEAD"])
        if head != MATHLIB:
            raise RuntimeError(f"Installed mathlib checkout differs: {head}")
        checked_run(["git", "-C", ".lake/packages/mathlib", "diff", "--quiet", "HEAD", "--"])
        summary["lean_version"] = version
        summary["mathlib_revision"] = head
        summary["manifest_sha256"] = digest((ROOT / "lake-manifest.json").read_bytes())
        for name, (namespace, count, expected_hash) in SOURCES.items():
            content = (ROOT / name).read_bytes()
            if digest(content) != expected_hash:
                raise RuntimeError(f"Reviewed source hash changed: {name}")
            source = content.decode("utf-8")
            source_snapshots[name] = source
            namespaces = re.findall(r"^namespace (\S+)\s*$", source, re.MULTILINE)
            if namespaces != [namespace]:
                raise RuntimeError(f"Source-specific namespace assumption failed: {name}")
            local_names = re.findall(r"^theorem\s+(\S+)\s", source, re.MULTILINE)
            if len(local_names) != count or len(set(local_names)) != count:
                raise RuntimeError(f"Unexpected declaration inventory: {name}")
            names = [f"{namespace}.{n}" for n in local_names]
            audited = OUT / name
            audited.write_text(source + "\n" + "\n".join(
                f"#print axioms {n}" for n in names) + "\n", encoding="utf-8")
            code, output, logfile = compile_file(audited)
            if code or "warning:" in output or "error:" in output:
                raise RuntimeError(f"Lean rejected or warned for {name}; inspect {logfile}")
            found = {}
            for theorem, raw in re.findall(
                    r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", output, re.DOTALL):
                found[theorem] = [a.strip() for a in raw.split(",") if a.strip()]
            for theorem in re.findall(r"'([^']+)' does not depend on any axioms", output):
                found[theorem] = []
            missing = set(names) - set(found)
            if missing:
                raise RuntimeError(f"Missing axiom outputs for {name}: {sorted(missing)}")
            unexpected = {n: sorted(set(found[n]) - STANDARD_AXIOMS)
                          for n in names if set(found[n]) - STANDARD_AXIOMS}
            if unexpected:
                raise RuntimeError(f"Unexpected axioms: {unexpected}")
            summary["accepted"].append({
                "source": name, "source_sha256": expected_hash,
                "theorem_count": count, "exit_code": code,
                "axioms": {n: found[n] for n in names},
                "verification_log": logfile,
            })
            print(f"PASS {name}: {count} declarations; only standard axioms", flush=True)
        for name, (source_name, suffix) in CONTROLS.items():
            path = OUT / (name + ".lean")
            path.write_text(source_snapshots[source_name] + suffix, encoding="utf-8")
            code, output, logfile = compile_file(path)
            if code != 1 or "error: unsolved goals" not in output or "⊢ False" not in output:
                raise RuntimeError(f"Expected refutation not observed: {name}; inspect {logfile}")
            summary["expected_rejections"].append({
                "control": name, "source": source_name, "exit_code": code,
                "result": "Rejected with an unsolved False goal", "verification_log": logfile,
            })
            print(f"PASS rejection control {name}: Lean rejected the false claim", flush=True)
        summary["accepted_theorem_count"] = sum(x["theorem_count"] for x in summary["accepted"])
        summary["status"] = "PASS"
        return 0
    except Exception as exc:
        summary["status"] = "FAIL"
        summary["error"] = str(exc)
        print(str(exc), file=sys.stderr, flush=True)
        return 1
    finally:
        save_summary()


if __name__ == "__main__":
    raise SystemExit(main())
