"""Read Fig. 2(a) origin markers and 68% Clopper-Pearson caps from the PDF paths."""
from hashlib import sha256
from pathlib import Path
import sys

import pymupdf


def extract(pdf):
    if sha256(pdf.read_bytes()).hexdigest() != "ccefcef192fbff9c7282317bfd43948358b2a555893138ea4fa070ac6c37beef":
        raise ValueError("unexpected source PDF")
    with pymupdf.open(pdf) as document:
        paths = document[2].get_drawings()
    intervals = []
    for tick, top in zip((0, 4, 8, 12, 16), (252, 301, 350, 399, 448)):
        axis, caps, markers = [], [], []
        for path in paths:
            box = path["rect"]
            y = (box.y0 + box.y1) / 2
            if not top - 1 < y < top + 44:
                continue
            if abs(box.x0 - 92.24) < 0.1 and abs(box.width - 3.806) < .03 and abs(box.height - .40) < .02:
                axis.append(y)
            if abs((box.x0 + box.x1) / 2 - 187.38) > .05 or len(path["items"]) != 1 or path["items"][0][0] != "re":
                continue
            if abs(box.width - 2.991) < .02 and abs(box.height - .761) < .02:
                caps.append(y)
            if abs(box.width - 2.675) < .02 and abs(box.height - 2.675) < .02:
                markers.append(y)
        if (len(axis), len(caps), len(markers)) != (3, 2, 1):
            raise ValueError(f"ambiguous vector geometry at tick {tick}: {axis}, {caps}, {markers}")
        one, half, zero = sorted(axis)
        if abs(half - (zero + one) / 2) > .02 or not min(caps) < markers[0] < max(caps):
            raise ValueError(f"axis or marker registration failed at tick {tick}")
        row = tuple((zero - y) / (zero - one) for y in (max(caps), markers[0], min(caps)))
        intervals.append(row)
        print(tick, *(f"{value:.5f}" for value in row))
    return intervals


if __name__ == "__main__":
    rows = extract(Path(sys.argv[1]))
    weights = (3, 2, 0, -2, -2)
    low = sum(w * (lo if w >= 0 else hi) for w, (lo, mid, hi) in zip(weights, rows))
    high = sum(w * (hi if w >= 0 else lo) for w, (lo, mid, hi) in zip(weights, rows))
    center = sum(w * mid for w, (lo, mid, hi) in zip(weights, rows))
    print(f"Weighted center {center:.5f}; marginal interval rectangle [{low:.5f}, {high:.5f}]")
