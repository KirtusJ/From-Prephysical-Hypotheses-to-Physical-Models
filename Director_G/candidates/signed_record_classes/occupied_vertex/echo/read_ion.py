"""Check Hadamard and return counts in the primary Blume-Kohout et al. data.

Input files (from ExperimentalData/ in the pinned GitHub supplement) are:
  2015_03_30-RB_0320_condensed.txt
  2015_03_30-GST_BB1_XYXY_8192_condensed.txt
Commit: fc939f90f7a2b32a20aec34f36465259f38837a3.
The data use chronological gate words. Two independently supplied files
are required. No records are simulated or read from fitted gate estimates.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.stats import beta


def rows(path, expected):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != expected:
        raise ValueError(f'Unexpected source bytes in {path}')
    lines = raw.decode('ascii').replace('\r', '').splitlines()
    assert lines[0] == '## Columns = plus count, count total'
    return [(w[0], int(float(w[1])), int(w[2])) for line in lines[1:] if (w := line.split())]


def main(rb_path, gst_path):
    rb = rows(rb_path, '95ec756e5d4ead57ac6ba67b9302f11badc1dc72b956f0c4cbc585c3e47026c9')
    gst = rows(gst_path, '5ca509cb8e6cfe8996b8a1339457bc7f96d4efe0a3bdb8b550c3c496ce53f686')
    x = np.array([[0, 1], [1, 0]])
    y = np.array([[0, -1j], [1j, 0]])
    h = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    rx, ry = [(np.eye(2) - 1j * a) / np.sqrt(2) for a in (x, y)]
    assert np.allclose(rx @ rx @ ry, -1j*h)
    for source, data, word in [('GST', gst, '{}'), ('GST', gst, 'GyGxGx'),
                               ('RB', rb, 'GiGi'), ('RB', rb, 'GyGxGxGyGxGx')]:
        matching = [(count, n) for name, count, n in data if name == word]
        count, n = np.sum(matching, axis=0)
        upper = beta.ppf(.95, count+1, n-count)
        print(f'{source:3s} {word:14s} {matching}  {count}/{n}  one-sided 95% upper {upper:.7f}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('rb_file', type=Path)
    parser.add_argument('gst_file', type=Path)
    args = parser.parse_args()
    main(args.rb_file, args.gst_file)
