"""Replay the finite instrument-phase comparisons of Warren et al. Fig. 2b.
Requires numpy, h5py, and the original HDF5 file as its sole argument.
"""
from hashlib import sha256
from math import log, pi, sqrt
from pathlib import Path
import sys

import h5py
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

source = Path(sys.argv[1])
assert sha256(source.read_bytes()).hexdigest() == '7d38d317d7654bbe3dd19e25daba65cdd0347894af9dd12956bdcd27ebadd63c'
with h5py.File(source) as file:
    data = file['Data/Data'][:]
    names = [row[0].decode() for row in file['Data/Channel names'][:]]
    assert names[0] == 'Pulses - Phase, 2QB #12'
    phase = data[:, 0, :]
    delta = phase[50:, :] - phase[:-50, :]
    assert np.allclose(delta, 6.28)
    b = file['Data'].attrs
    steps = file['Step list'][:]
    fixed = {steps[k][0]: value for k, value in zip(b['Fixed step index'], b['Fixed step values'])}
    n = int(fixed[b'QA - Samples'])
    assert n == 5000 and fixed[b'QA - Averages'] == 1
    channel = names.index('State Discriminator 2 States - Population Qb3 0')
    raw_read = data[:, channel, :].T
    raw_joint = file['Traces/State Discriminator 2 States - Average state vector'][:, 0, :].reshape(8, 8, 101)
    counts = np.rint(n * raw_joint).astype(int)
    assert np.allclose(counts, n * raw_joint) and np.all(counts.sum(axis=0) == n)
    read_counts = counts[:4].sum(axis=0)
    assert np.allclose(read_counts / n, raw_read)

print('nominal phase gap after reducing modulo 2*pi', 2*pi - 6.28)
for label, rows in [('displayed', (0, 2, 4, 6)), ('all acquisition rows', tuple(range(8)))]:
    differences = read_counts[:, 50:] - read_counts[:, :-50]
    joint_diff = counts[:, :, 50:] - counts[:, :, :-50]
    for name, gaps, masks in [('Qb3 = 0', abs(differences)/n, 1),
                              ('full eight-bin total variation', abs(joint_diff).sum(axis=0)/(2*n), 127)]:
        selected = gaps[list(rows)]
        r, t = np.unravel_index(np.argmax(selected), selected.shape)
        row = rows[r]
        prob = selected[r, t]
        # The two-sample Hoeffding bound per subset (equal n, independent binary reports)
        # is 2 exp(-n e^2). There are 127 nontrivial complementary subset pairs of 8 bins.
        radius = sqrt(log(2*selected.size*masks/.05)/n)
        print(label, name, 'comparisons', selected.size, 'max', round(prob, 6),
              '95% simultaneous interval', (round(max(0, prob-radius),6), round(min(1,prob+radius),6)),
              'row, indices', (int(row),int(t),int(t+50)), 'phases', phase[[t,t+50],row].tolist())
        if masks == 1:
            print('  Qb3 zero counts',read_counts[row,[t,t+50]].tolist())
        else:
            print('  full outcomes', counts[:,row,t].tolist(), counts[:,row,t+50].tolist())
