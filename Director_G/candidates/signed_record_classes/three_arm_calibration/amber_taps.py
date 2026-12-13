"""Per-frame optical tap replay from three ESO AMBER acquisition products.

Usage: python amber_taps.py TARGET SKY DARK
Input may be native .fits or the unmodified ESO .fits.Z downloads. Requires
numpy and astropy. For .Z, install unlzw3 or place gzip on PATH.
"""
import hashlib
import io
from pathlib import Path
import shutil
import subprocess
import sys

from astropy.io import fits
import numpy as np


FILES = {
    "target": ("01:24:02.824", "74e13fbcba3c6d2fd356db154a241dd8cd002596994bec395c88c64fa8d9662d"),
    "sky": ("01:36:23.112", "4005e296d6c20d3fd42f53f30293ba3144a969356f956227fa4adc98d8c4261c"),
    "dark": ("01:21:25.564", "1465f474c81c7c7980c9e36858903a8fce1b1603652c47af2911f278f6c1e2bd"),
}


def read_camera(path, label):
    raw = path.read_bytes()
    if raw.startswith(b"\x1f\x9d"):
        assert hashlib.sha256(raw).hexdigest() == FILES[label][1]
        gzip = shutil.which("gzip")
        if gzip:
            raw = subprocess.check_output([gzip, "-dc", str(path)])
        else:
            from unlzw3 import unlzw
            raw = unlzw(raw)
    with fits.open(io.BytesIO(raw)) as hdus:
        assert hdus[0].header["ARCFILE"].startswith("AMBER.2007-01-08T" + FILES[label][0])
        assert hdus[0].header["ESO DET DIT"] == .059
        regions = hdus["IMAGING_DETECTOR"].data
        assert regions["PORTS"].tolist() == [[0,0,0],[1,0,0],[0,2,0],[1,2,3],[0,0,3]]
        camera = hdus["IMAGING_DATA"].data
        assert len(camera) == 1000
        taps = np.stack([camera[f"DATA{i}"].mean(axis=(1,2), dtype=float)
                         for i in [1,2,3,5]], axis=1)
        cadence = np.median(np.diff(camera["TIME"])) * 86400
    return taps, cadence


def show(name, taps):
    mean = taps.mean(axis=0)
    assert (taps > 0).all()
    cv = taps.std(axis=0, ddof=1) / mean
    correlations = np.corrcoef(taps.T)[np.triu_indices(3,1)]
    # These are detector-unit or numerically equalized tap powers. A physical
    # combiner-output gain calibration is a separate experimental requirement.
    q = (taps**2).sum(axis=1).mean() / mean.sum()**2
    equalized = taps / mean
    q_equal = (equalized**2).sum(axis=1).mean()/9
    print(name, "means", mean, "sample CV", cv, "correlations 12/13/23", correlations,
          "q", q, "equalized G", 3*q_equal)


def main():
    target, sky, dark = [read_camera(Path(name), key) for name, key in zip(sys.argv[1:], FILES)]
    data, cadence = target
    sky = sky[0]
    dark = dark[0]
    print("1000 frames, integration 0.059 s, median cadence (s)", cadence)
    for name, baseline, reference in [("frame dark reference + sky",sky,True),
                                      ("sky alone",sky,False),
                                      ("frame dark reference + detector dark",dark,True)]:
        on = data[:,1:] - (data[:,:1] if reference else 0)
        off = baseline[:,1:] - (baseline[:,:1] if reference else 0)
        show(name, on-off.mean(axis=0))
    print("Framewise fluxes from three input taps and three-beam interference are distinct camera regions.")


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 4:
        raise SystemExit("Run without -O with target, sky and dark input paths")
    main()
