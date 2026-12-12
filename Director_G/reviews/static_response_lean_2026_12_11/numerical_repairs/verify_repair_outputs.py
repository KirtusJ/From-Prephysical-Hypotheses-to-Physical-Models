"""Compare supplied-v2 and repaired outputs, including integer counts and exact CIs.

No new simulation is performed. Provide results directories from completed runs.
This checker treats changed values as observations, while invalid counts/CIs
raise an assertion. Its CI check uses scipy.stats.binomtest, separately from
the replay's direct beta-quantile construction; both share the SciPy TCB.
"""
from pathlib import Path
import argparse
import hashlib
import json
import numpy as np
from scipy.stats import binomtest


def differences(old, new, path=""):
    changes, added, removed = [], [], []
    if isinstance(old, dict) and isinstance(new, dict):
        for key in old.keys() - new.keys():
            removed.append(path + "/" + key)
        for key in new.keys() - old.keys():
            added.append(path + "/" + key)
        for key in old.keys() & new.keys():
            c, a, r = differences(old[key], new[key], path + "/" + key)
            changes += c
            added += a
            removed += r
    elif isinstance(old, list) and isinstance(new, list) and len(old) == len(new):
        for i, (a, b) in enumerate(zip(old, new)):
            c, aa, r = differences(a, b, path + "/" + str(i))
            changes += c
            added += aa
            removed += r
    elif old != new:
        changes.append({"path": path, "old": old, "new": new})
    return sorted(changes, key=lambda x: x["path"]), sorted(added), sorted(removed)


def compare(original_dir, repaired_dir):
    names = [f"replay_0{i}_results.json" for i in range(1, 5)]
    originals = {n: json.loads((original_dir / n).read_text()) for n in names}
    repaired = {n: json.loads((repaired_dir / n).read_text()) for n in names}
    result = {"shared_json_comparisons": {}, "rate_comparisons": []}
    checked_cis = 0
    for n in names:
        changed, added, removed = differences(originals[n], repaired[n])
        result["shared_json_comparisons"][n] = {
            "added_paths": added, "removed_paths": removed, "shared_value_changes": changed}
    old4, new4 = originals[names[3]]["power_audit"], repaired[names[3]]["power_audit"]
    with np.load(original_dir / "table2_raw_trials.npz", allow_pickle=False) as old_npz, \
         np.load(repaired_dir / "table2_raw_trials.npz", allow_pickle=False) as new_npz:
        assert set(old_npz.files) == set(new_npz.files) and len(old_npz.files) == 28
        arrays = []
        for key in old_npz.files:
            a, b = old_npz[key], new_npz[key]
            assert a.shape == b.shape == (2000,)
            assert np.isfinite(a).all() and np.isfinite(b).all()
            arrays.append({"key": key, "exact_equal": bool(np.array_equal(a, b)),
                "max_absolute_difference": float(np.max(np.abs(a - b))), "all_finite": True})
        result["raw_statistic_array_comparisons"] = arrays
        for drive, entry in old4.items():
            for model, old_model in entry["models"].items():
                new_model = new4[drive]["models"][model]
                safe = f"{drive}__{model.replace(' ', '_').replace('=', '').replace('(', '').replace(')', '').replace('.', 'p')}"
                for metric, suffix, threshold_key in [("delta", "delta", "delta_crit"), ("T", "Tres", "T_crit")]:
                    counts = []
                    for data, json_entry, model_entry in [(old_npz, entry, old_model), (new_npz, new4[drive], new_model)]:
                        a = data[safe + "__" + suffix]
                        k = int(np.count_nonzero(a > json_entry[threshold_key]))
                        assert abs(model_entry["rej_" + metric + "_pct"] - 100 * k / len(a)) < 1e-12
                        ci = binomtest(k, len(a)).proportion_ci(.95, method="exact")
                        expected = [100 * ci.low, 100 * ci.high]
                        reported = model_entry["rej_" + metric + "_ci95"]
                        assert len(reported) == 2
                        assert max(abs(a - b) for a, b in zip(expected, reported)) < 1e-8
                        checked_cis += 1
                        counts.append(k)
                    result["rate_comparisons"].append({"drive": drive, "model": model, "metric": metric,
                        "n": 2000, "old_count": counts[0], "new_count": counts[1],
                        "changed": counts[0] != counts[1],
                        "old_rate_pct": old_model["rej_" + metric + "_pct"],
                        "new_rate_pct": new_model["rej_" + metric + "_pct"],
                        "old_ci_pct": old_model["rej_" + metric + "_ci95"],
                        "new_ci_pct": new_model["rej_" + metric + "_ci95"]})
    assert len(result["rate_comparisons"]) == 28 and checked_cis == 56
    result["changed_rate_cells"] = sum(row["changed"] for row in result["rate_comparisons"])
    result["rate_ci_checks_passed"] = checked_cis
    result["figure1_shared_data_exactly_unchanged"] = originals[names[1]]["fig1_data"] == repaired[names[1]]["fig1_data"]
    result["figure2B_bar_heights_exactly_unchanged"] = all(
        row["old_rate_pct"] == row["new_rate_pct"] for row in result["rate_comparisons"] if row["metric"] == "T")
    result["optimizer_failure_trials"] = {
        drive: {"null_calibration": entry.get("null_optimizer_failure_trials"),
                "models": {name: model.get("optimizer_failure_trials") for name, model in entry["models"].items()}}
        for drive, entry in new4.items()}
    result["input_sha256"] = {label: {name: hashlib.sha256((directory / name).read_bytes()).hexdigest()
        for name in names + ["table2_raw_trials.npz"]}
        for label, directory in [("original", original_dir), ("repaired", repaired_dir)]}
    result["scope"] = "Fixed seeded finite design. Individual binomial CIs; delta CIs condition on the realized calibrated threshold. No global optimization, uniform-size, or simultaneous-CI certificate."
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--original-results", type=Path, required=True)
    parser.add_argument("--repaired-results", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = compare(args.original_results, args.repaired_results)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    print(json.dumps({"status": "PASS", "rate_ci_checks_passed": result["rate_ci_checks_passed"],
        "changed_rate_cells": result["changed_rate_cells"],
        "shared_json_change_counts": {n: len(v["shared_value_changes"]) for n, v in result["shared_json_comparisons"].items()},
        "optimizer_failure_trials": result["optimizer_failure_trials"]}, indent=2))
