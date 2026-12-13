"""Compare verified author-source operators with independent Abelian and tree controls.

Usage: python -B compare_packet.py /path/to/Neon_2D_Gauge_and_NonAbelian_S3_Replay.zip
"""
import argparse
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import sys
from types import ModuleType
from zipfile import ZipFile

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "neon_matter_ladder"))
from static_ladder import BOTTOM, NEUTRAL, ground, operators, outer_energies


def read_module(bundle, name, digest):
    member = name + ".py"
    data = bundle.read(member)
    if sha256(data).hexdigest() != digest:
        raise ValueError("Unrecognized source: " + member)
    module = ModuleType(name)
    exec(compile(data, member, "exec"), module.__dict__)
    return module


def connected(edges):
    reached = {0}
    for _ in range(5):
        for a, b in edges:
            if a in reached or b in reached:
                reached.update((a, b))
    return len(reached) == 6


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    with ZipFile(args.archive) as bundle:
        z3 = read_module(bundle, "replay_2d_z3_matter_gauge_ladder",
                         "cf13aa7e7302b8409a238c705c7968624ac623111f91c6de682bb34e593f9208")
        s3 = read_module(bundle, "replay_2d_s3_nonabelian_qca",
                         "7734b2864411f34e5925ffe7ce61f0bc1946ba81459edf29b6b073abf65b6263")
    for b in (0, 0.5):
        results = []
        for charges in (NEUTRAL, BOTTOM):
            space, index = z3.build_physical_sector(charges, N_fermion=3)
            ha = z3.build_ladder_operators(space, index, .3, 3, b)[0]
            own = operators(charges)
            # The full matrices use different enumeration orders. Compare spectra.
            hb = np.diag(.3*own["mass"]+1.5*own["electric"]) + own["hop"] + b*own["field"]
            assert np.max(abs(np.linalg.eigvalsh(ha) - np.linalg.eigvalsh(hb))) < 1e-11
            row = ground(own,.3,3,b)
            assert min(outer_energies(charges,.3,3,b)) > row["energy"]
            results.append(row)
        neutral, charged = results
        print("light bottom b", b, "V", charged["energy"]-neutral["energy"],
              "top E2 charged/neutral", charged["top2"], neutral["top2"],
              "defects charged/neutral", charged["defects"], neutral["defects"])
    # A complete reduction represents the same Hamiltonian on every spanning tree.
    # Change only the tree argument to the submitted model.
    links = s3.LADDER_LINKS
    trees = [ids for ids in combinations(range(7),5) if connected([links[i] for i in ids])]
    assert len(trees) == 15
    for charges in ({}, {0:"2"}, {0:"2",5:"2"}, {0:"2",2:"2",4:"2"}):
        values = []
        for tree in trees:
            _, he, hb, *_ = s3.build_exact_gauge_fixed_basis_and_H(
                6, links, s3.LADDER_PLAQ, tree, charges)
            values.append(np.linalg.eigvalsh(.5*he+2*hb)[0])
        print("charges", charges, "tree count", len(trees), "ground energy range",
              min(values), max(values), "spread", np.ptp(values))
        if len(charges) <= 1:
            assert np.ptp(values) < 1e-10
        else:
            assert np.ptp(values) > .01


if __name__ == "__main__":
    main()
