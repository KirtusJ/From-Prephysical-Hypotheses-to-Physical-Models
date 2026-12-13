"""Replay the G6 candidate ontology — givens and stipulations, partial v0.1.

Input paths are the original two HDF5 files from Zenodo 5497283, in temperature
order. Requires numpy and h5py. Read the experimental exclusions in the deposit.
"""
import argparse
import hashlib
import json
from pathlib import Path

import h5py
import numpy as np


SOURCES = [
    ("23", "d45d525407eb64668cdecbf085a93bd7da31d8c48690ea7bcaaa98e0c0402a6a",
     set(range(1, 81)) | {204, 222, 226, 45, 65, 156, 333, 366, 121, 227, 341, 46, 63, 252, 335, 376}),
    ("30", "e78c032673c3aabca6eff54c6f26a6b41f1f50f9e3fb7e9200e20ead291d53af",
     {186, 371, 47, 67, 149, 271, 335, 393, 272, 444, 446, 40, 424, 439, 301, 410, 51}),
]
PAIRS = [(1, 2), (2, 0), (0, 1)]  # BC, CA, AB in zero-based arm indices
BITS = [1, 2, 4]
FACETS = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])


def read_cycles(path, digest):
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Source digest mismatch for {path}")
    with h5py.File(path) as source:
        settings = source["shuttercombination"][:, 0, 0].astype(int)
        voltages = np.mean(source["PD signal"][:, :, 0], axis=1)
        blocks = int(source.attrs["cycles"])
    if len(settings) != 8 * blocks:
        raise ValueError("Incomplete acquisition")
    result = []
    for labels, values in zip(settings.reshape(-1, 8), voltages.reshape(-1, 8)):
        if set(labels) != set(range(8)):
            raise ValueError("Cycle lacks a shutter setting")
        lookup = dict(zip(labels, values))
        result.append([lookup[i] for i in range(8)])
    return np.array(result)


def differences(power):
    singles = power[BITS]
    cross = np.zeros((3, 3))
    for i, j in PAIRS:
        cross[i, j] = cross[j, i] = (power[BITS[i] + BITS[j]] - singles[i] - singles[j]) / 2
    return singles, cross


def contrasts(diagonal, cross):
    if min(diagonal) <= 0:
        raise ValueError("Nonpositive reconstructed single-arm intensity")
    return np.array([cross[i, j] / np.sqrt(diagonal[i] * diagonal[j]) for i, j in PAIRS])


def measure(cycles):
    triples = np.array([contrasts(*differences(row)) for row in cycles])
    witness = 1 + triples @ FACETS[1]
    closure = (cycles[:, 7] - cycles[:, [3, 5, 6]].sum(axis=1)
               + cycles[:, BITS].sum(axis=1)) / cycles[:, BITS].sum(axis=1)
    return {
        "n": len(cycles), "mean_BC_CA_AB": list(triples.mean(axis=0)),
        "mean_W": float(witness.mean()), "cycle_sd_W": float(witness.std(ddof=1)),
        "min_W": float(min(witness)), "max_W": float(max(witness)),
        "negative": int((witness < 0).sum()), "mean_normalized_closure": float(closure.mean()),
    }


def common_shutter_bound(power, amplitude_cap=0.017):
    """Enclose the maximal W on a compact nuisance interval for pooled means.

    For normalized Qtilde=|1-l|^2 Q, its diagonal is a monotone rational
    function in v. Interval endpoints thus bound each reciprocal square root.
    Sign-aware addition gives an upper enclosure. This evaluates measured
    floating-point inputs, not a confidence interval for their true means.
    """
    single, cross = differences(power)
    edge_sum = cross.sum(axis=1)
    # |l| <= r implies -2r/(1+r) <= v <= 2r/(1-r).
    grid = np.linspace(-2 * amplitude_cap / (1 + amplitude_cap),
                       2 * amplitude_cap / (1 - amplitude_cap), 1025)
    diagonal = (single[None, :] - grid[:, None] * edge_sum) / (1 + grid[:, None])
    if diagonal.min() <= 0:
        raise ValueError("Shutter range includes a nonpositive diagonal")
    low = np.minimum(diagonal[:-1], diagonal[1:])
    high = np.maximum(diagonal[:-1], diagonal[1:])
    upper = np.ones(len(low))
    for (i, j), sign in zip(PAIRS, FACETS[1]):
        weight = sign * cross[i, j]
        bound = low if weight >= 0 else high
        upper += weight / np.sqrt(bound[:, i] * bound[:, j])
    samples = np.array([1 + contrasts(d, cross) @ FACETS[1] for d in diagonal])
    return {"amplitude_cap": amplitude_cap, "pooled_zero_leak_W": 1 + contrasts(single, cross) @ FACETS[1],
            "grid_max_W": float(samples.max()), "upper_enclosure_W": float(upper.max())}


def check_phase_table_23(cycles):
    """Resolve the two beta entries in Table 1 using the zero-sum phase plane."""
    cosines = np.array([contrasts(*differences(row)) for row in cycles])
    if np.any(np.abs(cosines) > 1):
        raise ValueError("Cannot take a real principal phase in a retained cycle")
    angles = np.arccos(cosines)
    signs = np.array([[1, b, c] for b in [1, -1] for c in [1, -1]])
    totals = angles @ signs.T
    branch = np.argmin(np.abs(totals.mean(axis=0)))
    if not np.all(np.argmin(np.abs(totals), axis=1) == branch):
        raise ValueError("The minimum-shift phase branch changes within this dataset")
    signed = angles * signs[branch]
    projected = np.cos(signed - signed.mean(axis=1, keepdims=True))
    return {"branch_BC_CA_AB": signs[branch].tolist(), "n": len(cycles),
            "beta_direct_mean_sd": [float(cosines[:, 1].mean()), float(cosines[:, 1].std(ddof=1))],
            "beta_projected_mean_sd": [float(projected[:, 1].mean()), float(projected[:, 1].std(ddof=1))]}


def check_shutter_inversion():
    true = np.array([[1.0, .4, -.2], [.4, 1.4, -.3], [-.2, -.3, .8]])
    for leak in [0, .013, -.012, .009 + .008j]:
        settings = np.array([[1 if j & bit else leak for bit in BITS] for j in range(8)])
        power = np.array([np.vdot(row, true @ row).real + .37 for row in settings])
        singles, cross = differences(power - power[0])
        k = abs(1 - leak) ** 2
        v = 2 * (complex(leak).conjugate() * (1 - leak)).real / k
        np.fill_diagonal(cross, (singles - v * cross.sum(axis=1)) / (1 + v))
        if not np.allclose(cross, k * true, rtol=1e-13, atol=1e-13):
            raise ValueError("Forward and inverse shutter models disagree")


def unequal_shutter_control(raw):
    """A retrospective fit to the seven proper subsets. Predict the eighth."""
    leak = np.array([-.0052, .0002, -.017])
    offset = leak / (1 - leak)
    pooled = raw.mean(axis=0)
    single, cross = differences(pooled - pooled[0])
    diagonal = (single - 2 * cross @ offset) / (1 + 2 * offset)
    gram = cross + np.diag(diagonal)
    background = pooled[0] - offset @ gram @ offset
    mixture = (1 + FACETS @ contrasts(diagonal, cross)) / 4
    # Fix sign A=1. Signs B and C then equal correlations AB and CA at each vertex.
    signs = np.stack((np.ones(4), FACETS[:, 2], FACETS[:, 1]), axis=1)
    gain = np.sqrt(diagonal) / (1 - leak)
    predictions = []
    for mask in range(8):
        trans = np.array([1 if mask & bit else l for bit, l in zip(BITS, leak)])
        fields = signs @ (gain * trans)
        predictions.append(background + mixture @ (fields ** 2))
    errors = np.asarray(predictions) - pooled
    if min(mixture) < 0 or background < 0 or np.max(np.abs(errors[:7])) > 1e-12:
        raise ValueError("Counterfeit failed the dark, single or double settings")
    return {"real_blocked_arm_gains_ABC": list(leak), "positive_open_gains_ABC": list(gain),
            "background_V": float(background), "tetrahedron_weights": list(mixture),
            "min_retained_all_closed_dwell_V": float(raw[:, 0].min()),
            "all_closed_dwells_below_fitted_background": int((raw[:, 0] < background).sum()),
            "max_abs_error_first_seven_V": float(np.abs(errors[:7]).max()),
            "predicted_minus_observed_all_open_V": float(errors[7]),
            "all_open_error_over_pooled_net_single_sum": float(errors[7] / single.sum())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path, nargs=2, metavar="HDF5")
    paths = parser.parse_args().inputs
    check_shutter_inversion()
    report = {"label": "G6 candidate ontology — givens and stipulations | partial v0.1",
              "source": "https://doi.org/10.5281/zenodo.5497283", "temperatures": {}}
    for path, (temp, digest, excluded) in zip(paths, SOURCES):
        raw = read_cycles(path, digest)
        keep = [index + 1 not in excluded for index in range(len(raw))]
        cycles = raw - raw[:, :1]
        kept = cycles[keep]
        report["temperatures"][temp] = {
            "source_sha256": digest, "authors_kept": measure(kept), "all_cycles": measure(cycles),
            "pooled_common_shutter": common_shutter_bound(kept.mean(axis=0)),
            "pooled_unequal_shutter_control": unequal_shutter_control(raw[keep]),
        }
        if temp == "23":
            report["temperatures"][temp]["phase_table_crosscheck"] = check_phase_table_23(kept)
    print(json.dumps(report, indent=2, ensure_ascii=True))


if __name__ == "__main__":
    main()
