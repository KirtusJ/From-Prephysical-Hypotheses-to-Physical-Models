"""One degree-two, eighth-root clock for all signs and both record settings."""
from itertools import product
import numpy as np

labels = tuple(product(range(2), repeat=5))  # A, B, scratch, record, erase
index = {label: i for i, label in enumerate(labels)}
dim = len(labels)
root = np.exp(1j * np.pi / 4)


def alternatives(tick, label):
    a, b, h, r, erase = label
    for output in (0, 1):
        if tick == 0:       # T H on A
            yield (output,b,h,r,erase), (4*a*output + output) % 8
        elif tick == 1:     # T H on B
            yield (a,output,h,r,erase), (4*b*output + output) % 8
        elif tick == 2:     # CNOT, copy the new B into the record, H on scratch
            yield (a,b^a,output,r^b^a,erase), 4*h*output
        elif tick == 3:     # J, optional uncopy, second H restores scratch
            yield (a,b,output,r^(erase*b),erase), (4*h*output-2*a*(1-b)) % 8
        elif tick == 4:     # H on A writes the relative sign
            yield (output,b,h,r,erase), 4*a*output
        else:               # H on B converts its X read to the coordinate read
            yield (a,output,h,r,erase), 4*b*output


def run():
    tick_matrix = np.zeros((6*dim, 6*dim), dtype=complex)
    for tick in range(6):
        for col, label in enumerate(labels):
            for dest, exponent in alternatives(tick, label):
                tick_matrix[((tick+1) % 6)*dim + index[dest], tick*dim + col] = root**exponent / np.sqrt(2)
    support = abs(tick_matrix) > 0
    assert np.all(support.sum(axis=0) == 2) and np.all(support.sum(axis=1) == 2)
    assert np.max(abs(tick_matrix.conj().T @ tick_matrix - np.eye(6*dim))) < 1e-14
    for u,v,erase in product(range(2), repeat=3):
        wave = np.zeros(6*dim, dtype=complex)
        wave[index[u,v,0,0,erase]] = 1
        for tick in range(6):
            wave = tick_matrix @ wave
            if tick == 4:
                here = wave[5*dim:]
                right = sum(abs(here[i])**2 for i,(a,b,h,r,e) in enumerate(labels)
                            if a == u^v and h == 0 and e == erase)
                assert abs(right - 1) < 2e-14
        assert np.linalg.norm(wave[dim:]) < 1e-14
        bright = sum(abs(wave[i])**2 for i,(a,b,h,r,e) in enumerate(labels) if b == 0)
        target = (1 + erase*(-1)**v / np.sqrt(2))/2
        assert abs(bright-target) < 2e-14
        print(f"sharp sign bits {u}{v}, erase={erase}, agreement bit={u^v}, reference bright={bright:.9f}")
    print("192 vertices, one unitary tick, two incoming/outgoing edges at every vertex.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    run()
