"""Check a single-field test against full occupation vectors, using only integers."""
from collections import defaultdict
from itertools import accumulate, product
from math import isqrt

ORDER = 23593
SITES = range(-10, 11)


def verify():
    if any(ORDER % d == 0 for d in range(2, isqrt(ORDER) + 1)):
        raise ValueError("Field order must be prime")
    weights = [pow(11, x + 10, ORDER) for x in SITES]
    occupations = defaultdict(set)
    path_counts = defaultdict(int)
    for rails in product((-1, 1), repeat=11):
        sites = (0, *accumulate(rails))
        endpoint = sites[-1], rails[-1]
        occupations[endpoint].add(tuple(sites[:-1].count(x) for x in SITES))
        path_counts[endpoint] += 1

    sizes = []
    for endpoint, vectors in occupations.items():
        residues = {}
        for left in vectors:
            for right in vectors:
                delta = tuple(a - b for a, b in zip(left, right))
                key = sum(w * v for w, v in zip(weights, delta)) % ORDER
                if residues.setdefault(key, delta) != delta:
                    raise ValueError(f"Frequency collision at {endpoint}")
        sizes.append(len(residues))
    if max(sizes) >= ORDER:
        raise ValueError("Missing-coefficient argument unavailable")
    print(f"{sum(path_counts.values())} histories, {len(sizes)} endpoints")
    print(f"Maximum endpoint histories {max(path_counts.values())}")
    print(f"Maximum distinct endpoint frequencies {max(sizes)}")
    print(f"Verified injectivity modulo {ORDER} at every endpoint")


if __name__ == "__main__":
    verify()
