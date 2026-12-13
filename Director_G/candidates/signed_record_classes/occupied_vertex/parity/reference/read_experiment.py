"""Replay selected Fig. 2 injection-only hardware shots, Google Quantum AI.

Extract fig2/injection from fig2.zip at doi:10.5281/zenodo.17872003,
then pass the extracted directory. No additional Python packages are needed.
Each measurement row holds 11 bits. Compute the seven circuit detector
parities and the raw logical bit directly from these bits. With --cross-check,
compare shot-by-shot with the authors' separate detector and observable files.
"""
import argparse
from collections import defaultdict
from hashlib import file_digest
from pathlib import Path
import re


DIGESTS = {
    "measurements.csv": "334906be9413be03ab714d9311dbb4dcaf87e197db839faf4819f975e5d46ca8",
    "stim_X.stim": "6e91d92e9c9fe003354a66835ac36b8dc2cfbab6bba077930e08bca48021fbcb",
    "stim_Z.stim": "c44bdbdd3908e949fb4ff615dc0a67601e003bb44b078d0cd174eafd8591b5b3",
    "detection_events.csv": "a2b85e9ed2a61a17b13fff6a5ca0fff2c91cd08218aacb99ffa4cbdbafb5e834",
    "raw_observables.csv": "63f0528dc6b95655276c735766a067c4c054b69e6b0508191c51d1253ad8481f",
}

# The column theta labels a fraction of a full turn. The sweep includes
# 1/8 exactly, and brackets the antipode at 19/31 and 20/31.
ANGLES = {b"0.0", b"0.125", b"0.6129032258064516", b"0.6451612903225806"}


def load_masks(stim_path):
    checks, observables = [], []
    for line in stim_path.read_text().splitlines():
        if line.startswith(("DETECTOR(", "OBSERVABLE_INCLUDE(")):
            indices = [11 + int(k) for k in re.findall(r"rec\[(-\d+)\]", line)]
            mask = sum(1 << idx for idx in indices)
            if line.startswith("DETECTOR("):
                checks.append(mask)
            else:
                observables.append(mask)
    assert len(checks) == 7 and len(observables) == 1
    return checks, observables[0]


def rows(path, scanned_settings=None):
    with path.open("rb") as stream:
        next(stream)
        for line in stream:
            basis, angle, remainder = line.rstrip().split(b",", 2)
            if scanned_settings is not None:
                scanned_settings.add((basis, angle))
            if angle in ANGLES:
                shot, bits = remainder.split(b",", 1)
                yield (basis, angle, int(shot)), tuple(int(b) for b in bits.split(b","))


def replay(folder, cross_check=False):
    files = list(DIGESTS) if cross_check else ["measurements.csv", "stim_X.stim", "stim_Z.stim"]
    for name in files:
        with (folder / name).open("rb") as stream:
            if file_digest(stream, "sha256").hexdigest() != DIGESTS[name]:
                raise ValueError(f"Unexpected source bytes for {name}")
    masks = {a: load_masks(folder / f"stim_{a.decode()}.stim") for a in (b"X", b"Z")}
    tally = defaultdict(lambda: [0, 0, 0, 0])  # n, raw +, accepted, accepted +
    if cross_check:
        detectors = rows(folder / "detection_events.csv")
        observables = rows(folder / "raw_observables.csv")
    scanned_settings = set()
    for key, bits in rows(folder / "measurements.csv", scanned_settings):
        basis, angle, shot = key
        assert len(bits) == 11
        word = sum(bit << idx for idx, bit in enumerate(bits))
        check_masks, obs_mask = masks[basis]
        syndromes = tuple((word & m).bit_count() % 2 for m in check_masks)
        obs = (word & obs_mask).bit_count() % 2
        if cross_check:
            assert next(detectors) == (key, syndromes)
            assert next(observables) == (key, (obs,))
        accepted = not any(syndromes)
        counts = tally[basis, angle]
        assert shot == counts[0]
        counts[0] += 1
        counts[1] += 1 - obs
        counts[2] += accepted
        counts[3] += accepted * (1 - obs)
    if cross_check:
        assert next(detectors, None) is None and next(observables, None) is None
    assert all(float(angle) != 5 / 8 for _, angle in scanned_settings)
    assert set(tally) == {(basis, angle) for basis in masks for angle in ANGLES}
    assert all(counts[0] == 100_000 for counts in tally.values())
    print("basis  angle(t/turn)  attempts  raw-plus  accepted  accepted-plus  accepted-minus")
    for (basis, angle), (n, raw_plus, kept, plus) in sorted(tally.items()):
        print(basis.decode(), angle.decode(), n, raw_plus, kept, plus, kept - plus, sep="\t")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("injection_directory", type=Path)
    cli.add_argument("--cross-check", action="store_true")
    args = cli.parse_args()
    replay(args.injection_directory, args.cross_check)
