"""Independent character evaluation of the common panel modulo 23."""
from flint import nmod_mat
import numpy as np
from finite_panel import DIRECTIONS, ORDER, direction, frequencies


def verify():
    # 2 has order 11 in the multiplicative group modulo 23.
    assert pow(2, ORDER, 23) == 1 and 2 != 1
    values = np.array([(pow(2, k, 23) + pow(2, -k, 23)) % 23 for k in range(ORDER)])
    lines = np.array([direction(i) for i in range(DIRECTIONS)])
    for endpoint, vectors in frequencies():
        # The last rail fixes the penultimate site. Both last-rail choices
        # from that site have the same set of departure vectors.
        if endpoint[1] != 1:
            continue
        exponents = lines @ vectors.T
        rows = [np.full((1, len(vectors)), 2)]
        rows.extend(values[(k * exponents) % ORDER] for k in range(1, 6))
        matrix = nmod_mat(np.vstack(rows).tolist(), 23)
        rank = matrix.rank()
        if rank != len(vectors):
            raise ValueError(f"Character rank {rank} of {len(vectors)} at {endpoint}")
        print(endpoint, rank, flush=True)


if __name__ == "__main__":
    verify()
