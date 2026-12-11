"""Replay Zhu et al.'s record summaries and a disjoint-fragment guessing test."""
from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
from itertools import combinations
from pathlib import Path
from zipfile import ZipFile

import h5py
import numpy as np


EXPECTED = "534465181bc26c8db3f31eb3d327c7ea1bab413a196a6257ac43ac7e5b9d3751"


def read_arrays(archive, name, keys):
    with h5py.File(BytesIO(archive.read(name))) as group:
        return [group[key][:] for key in keys]


def mean_sd(values):
    return f"{np.mean(values):.8f} +/- {np.std(values, ddof=1):.8f}"


def group_labels(bits):
    values = np.arange(1024)
    labels = np.zeros(1024, dtype=int)
    for j, bit in enumerate(bits):
        labels |= ((values >> bit) & 1) << j
    return labels


def check(art):
    if sha256(art.read_bytes()).hexdigest() != EXPECTED:
        raise ValueError("Unexpected Zenodo data.zip SHA-256")
    with ZipFile(art) as z:
        theta, mi, holevo, discord = read_arrays(
            z, "MI_valid=1_corr=1_tq_error_0.304.h5",
            ("thetas_exp", "MIs_exp", "chis_exp", "discords_exp"))
        theta2, obs = read_arrays(z, "measure_O_corr=1_tq_error_0.304.h5",
                                  ("thetas_exp", "Os_exp"))
        if mi.shape != (5,11,4) or not np.array_equal(theta, theta2):
            raise ValueError("Unexpected angle or run layout")
        np.testing.assert_allclose(mi, holevo + discord, rtol=0, atol=1e-14)
        for angle in (0, np.pi/2):
            j, = np.flatnonzero(np.isclose(theta, angle))
            print(f"theta/pi={angle/np.pi:g} (five runs, mean +/- sample SD)")
            print("O", mean_sd(obs[:, j]))
            for m in (1,2,3,4):
                print(m, *[mean_sd(a[:,j,m-1]) for a in (mi,holevo,discord)])

        # Projected logical central-qubit tomography. corr=0 gives nonnegative
        # weights summing to one on the retained sample. These are fitted z values.
        path = "bloch_N=10_ptrace_env={}_corr=0_valid=1_tq_error_0.363.h5"
        weights, zs, ideal_weights, ideal_zs = read_arrays(
            z, path.format(10), ("Xs_exp", "zs_exp", "Xs_sim_ideal", "zs_sim_ideal"))
        one, = read_arrays(z, path.format(1), ("Xs_exp",))
        assert weights.shape == zs.shape == (10,1024)
        assert np.min(weights) >= 0 and np.max(abs(zs)) <= 1
        np.testing.assert_allclose(weights.sum(axis=1), 1, rtol=0, atol=1e-10)
        # All 100 archived one-bit weights identify the bit-string indexing.
        for bit in range(10):
            label = group_labels([bit])
            for seed in range(10):
                np.testing.assert_allclose(
                    np.bincount(label, weights[seed]),
                    one[(9-bit)*10+seed], rtol=0, atol=1e-10)

        # For each equal bipartition generate two optimal computational-basis
        # guesses of logical Z, each using only its own bits. Resolve ties to +.
        np.testing.assert_allclose(ideal_weights.sum(axis=1), 1, rtol=0, atol=1e-10)
        assert np.isfinite(ideal_weights*ideal_zs).all()
        partitions = []
        for rest in combinations(range(1, 10), 4):
            left = (0, *rest)
            right = sorted(set(range(10)).difference(left))
            partitions.append((group_labels(left), group_labels(right)))
        assert len(partitions) == 126
        # Fix ideal-model decoders without the experimental central Z readings.
        # Rotate the ten decoder labels by one row for the pairing control.
        for label, training in (
            ("in-sample optimum", weights*zs),
            ("ideal model", ideal_weights*ideal_zs),
            ("shifted ideal model", np.roll(ideal_weights*ideal_zs, 1, axis=0)),
        ):
            rows = []
            for weight, zmean, prediction in zip(weights, zs, training):
                parts = []
                for halves in partitions:
                    guesses = []
                    for labels in halves:
                        score = np.bincount(labels, prediction, minlength=32)
                        guesses.append(np.where(score[labels] >= 0, 1, -1))
                    a, b = guesses
                    same = (a == b)
                    accuracy = np.sum(weight*(2 + (a+b)*zmean)/4)
                    both_correct = np.sum(weight*same*(1+a*zmean)/2)
                    parts.append((accuracy, np.sum(weight*same), both_correct))
                rows.append(parts)
            trials = np.array(rows)
            print(label, "mean +/- sample SD across 10 rows, averaging partitions within row")
            for name, values in zip(("single accuracy", "agreement", "both correct"),
                                    trials.mean(axis=1).T):
                print(name, mean_sd(values))
            print("min", trials.min(axis=(0,1)), "max", trials.max(axis=(0,1)))


if __name__ == "__main__":
    args=ArgumentParser(description=__doc__)
    args.add_argument("data_zip",type=Path)
    check(args.parse_args().data_zip)
