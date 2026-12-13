"""Recalculate Martin et al., Fig. 4a, from the publisher's unmodified CSV."""
import argparse
from cmath import exp
from hashlib import sha256
from pathlib import Path

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def phase_harmonic(path):
    data = path.read_bytes()
    assert sha256(data).hexdigest() == '9d72694b5aa280dd51756b3dcadd4270a5b3e013027d041b247250764ad4ebdd'
    lines = data.decode('ascii').splitlines()

    def values(key):
        return list(map(float, lines[lines.index(key)+1].split(',')))

    angles = values('histogram_bin_edges')
    counts = values('histogram_bin_values')
    assert len(angles) == len(counts) == 61 and sum(counts) == 138205
    moment = sum(n*exp(1j*t) for n,t in zip(counts, angles))/sum(counts)
    return 2*abs(moment)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('publisher_csv',type=Path)
    value = phase_harmonic(parser.parse_args().publisher_csv)
    assert 0.4632243 < value < 0.4632245
    print(f"Twice the magnitude of the first circular moment: {value:.8f}")
