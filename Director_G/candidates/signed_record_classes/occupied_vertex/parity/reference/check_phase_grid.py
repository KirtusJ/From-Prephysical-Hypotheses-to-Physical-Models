"""Relative phase calibration on all attempts, using the Fig. 2 injection-only archive."""
from argparse import ArgumentParser
from hashlib import file_digest
from math import pi, sin, log, sqrt
from pathlib import Path

import numpy as np
from read_experiment import DIGESTS, load_masks

settings = [k / 31 for k in range(31)] + [1/8]
bases = [b'X', b'Z']


def counts(folder):
    for name in ("measurements.csv", "stim_X.stim", "stim_Z.stim"):
        with (folder / name).open('rb') as f:
            assert file_digest(f, 'sha256').hexdigest() == DIGESTS[name]
    table = np.zeros((2, 32, 3), dtype=np.int64)
    codes = {}
    for basis in bases:
        masks, observable = load_masks(folder / f'stim_{basis.decode()}.stim')
        for word in range(1 << 11):
            data = b','.join(str((word >> j) & 1).encode() for j in range(11))
            reject = any((word & m).bit_count() % 2 for m in masks)
            codes[basis, data] = 2 if reject else (word & observable).bit_count() % 2
    # Stored decimal approximations vary by a few ulps. Resolve each distinct label once.
    group = {}
    groups = {}
    with (folder / 'measurements.csv').open('rb') as f:
        next(f)
        for line in f:
            basis, angle, shot, bits = line.rstrip().split(b',', 3)
            key = basis, angle
            if key not in group:
                nearest = min(range(len(settings)), key=lambda j: abs(float(angle) - settings[j]))
                group[key] = None
                if abs(float(angle) - settings[nearest]) < 1e-12:
                    slot = bases.index(basis), nearest
                    assert slot not in groups
                    groups[slot] = key
                    group[key] = table[slot]
            bucket = group[key]
            if bucket is not None:
                bucket[codes[basis, bits]] += 1
    assert len(groups) == 64 and np.all(table.sum(axis=2) == 100_000)
    return table


def audit(table):
    data = table / 100_000
    # For a trinary read, TV distance is the maximum single-event difference.
    observed = np.max(abs(data[:, :, None, :] - data[:, None, :, :]), axis=(0, 3))
    scores = {}
    for j in range(1, 31):
        for l in (1, 3, 5, 7):
            angles = np.array([j*k/31 for k in range(31)] + [l/8])
            trace = abs(np.sin(np.pi * (angles[:, None]-angles[None, :])))
            scores[j, l] = np.max(observed-trace) / 2
    assert all(abs(v-scores[31-j, 8-l]) < 1e-12 for (j, l), v in scores.items())
    other = sorted((v, j, l) for (j, l), v in scores.items() if (j,l) not in ((1,1),(30,7)))
    print("Smallest common-read lower bounds (max per-setting TV error):", other[:4])
    print("Fixed 31-step calibration, eighth antipode:", scores[1,5])

    # A legitimate 3-outcome POVM for each basis. Fit only the 31 grid settings.
    t = 2 * np.pi * np.asarray(settings)
    design = np.column_stack((np.ones(32), np.sin(t), np.cos(t)))
    fitted = np.empty_like(data)
    for b in range(2):
        coef = np.linalg.lstsq(design[:31], data[b, :31], rcond=None)[0]
        radii = np.linalg.norm(coef[1:], axis=0)
        shrink = min(1., min(coef[0, j]/radii[j] for j in range(3) if radii[j] > 0))
        coef[1:] *= shrink
        assert np.min(coef[0]-np.linalg.norm(coef[1:], axis=0)) > -1e-12
        assert np.allclose(coef.sum(axis=1), [1,0,0])
        fitted[b] = design @ coef
        print(bases[b].decode(), "grid max residual", abs(fitted[b,:31]-data[b,:31]).max(),
              "held-out predicted", fitted[b,31], "observed", data[b,31])
    upper = abs(fitted-data).max()
    margin = sqrt(log(2*64*3/.05)/(2*100_000))
    print("Ordinary all-setting constructive upper", upper, "simultaneous 95% radius", margin)
    print("Error-separated ordinary and other classes", upper+margin, other[0][0]-margin)
    assert upper+margin < other[0][0]-margin
    assert list(table[1,31]) == [69452,10211,20337]
    # Direct check on two named settings independent of the global fit.
    z_delta = abs(data[1,31,0] - data[1,19,0])
    print("Z positive-event difference at 1/8 and 19/31", z_delta,
          "allowed for antipodal mapping", sin(3*pi/248))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('injection_directory', type=Path)
    args = parser.parse_args()
    audit(counts(args.injection_directory))
