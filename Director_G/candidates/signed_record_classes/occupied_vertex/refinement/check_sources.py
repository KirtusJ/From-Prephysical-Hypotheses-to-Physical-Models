"""Verify the binary bound, source arithmetic and optional published IonQ archive."""
import csv
import hashlib
import sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from zipfile import ZipFile


def check_binary_histories():
    for a, b, c in product((-1, 1), repeat=3):
        excess = (a != c) - (a != -b) - (-b != c)
        f = 1 + a*b + b*c + a*c
        assert 2*excess == -f and excess <= 0


def check_measurements():
    for f, zeta, expected in [("-0.031", "0.150", "-0.1345"),
                               ("-0.296", "0.056", "0.092")]:
        assert -F(f)/2 - F(zeta) == F(expected)
    assert (F("1.44")-1)/2 == F("0.220")
    assert F(".12")/2 == F(".06") and F(".065")/2 == F(".0325")


def check_ionq(path):
    expected_hash = "377c2700cd19f48561ccd64c984fcb1af37157762d4d24f4bbd955362b7b7002"
    assert hashlib.sha256(path.read_bytes()).hexdigest() == expected_hash
    keys = [f"{i:03b}" for i in range(8)]
    with ZipFile(path) as archive:
        for series in range(2):
            name = f"results-ion/results_tests_lg_{series}.csv"
            rows = list(csv.DictReader(archive.read(name).decode().splitlines()))
            assert len(rows) == 200 and set(row['i'] for row in rows) == set("01234567")
            assert all(sum(int(row[key]) for key in keys) == 100000 for row in rows)
    print("Published IonQ raw file verified: 400 rows, 40,000,000 shots")


if __name__ == "__main__":
    check_binary_histories()
    check_measurements()
    if len(sys.argv) > 1:
        check_ionq(Path(sys.argv[1]))
    print("Eight binary histories and published aggregate arithmetic verified")
