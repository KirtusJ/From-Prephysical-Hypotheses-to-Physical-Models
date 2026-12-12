"""Replay the UQ hardware counts and reconstructed Choi spectrum from Giarmatzi et al."""

import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from scipy.io import loadmat


ROOT = "https://raw.githubusercontent.com/Christina-Giar/NMN-tomo/154235f8bbf5e70eb71c325370a67b1894490452/"
DIGESTS = {
    "NMN_lab_rslts.json": "b52afa57cced174839059e6438e17dc49ead33ae6687c44f58f6f2c664dcdc43",
    "Ws/Wphys_all.mat": "b218569927447b06fe3357859f5b31dc2214d74fd34af6400b46e02c5a35c981",
}


def read_data(name, directory):
    if directory is None:
        with urlopen(ROOT + name, timeout=40) as response:
            data = response.read()
    else:
        data = (directory / Path(name).name).read_bytes()
    if sha256(data).hexdigest() != DIGESTS[name]:
        raise ValueError(f"Unexpected SHA-256 digest for {name}")
    return data


def time_transpose(matrix):
    # Indices: first interval ket, second interval ket, first bra, second bra.
    return matrix.reshape(4, 4, 4, 4).transpose(2, 1, 0, 3).reshape(16, 16)


def entropy(matrix):
    values = np.linalg.eigvalsh(matrix)
    positive = values[values > 0]
    return -np.dot(positive, np.log(positive))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, help="Directory with both files by basename (default: download to memory)")
    directory = parser.parse_args().data_dir
    counts = json.loads(read_data("NMN_lab_rslts.json", directory))["97,97"]
    totals = [sum(row.values()) for row in counts.values()]
    if (len(totals), min(totals), max(totals)) != (324, 8189, 10243):
        raise ValueError("Unexpected setting inventory")
    print(f"{len(totals)} count rows, totals {min(totals)} to {max(totals)}")
    rates = []
    for key in ("zp,z,zp,z", "zm,z,zp,z"):
        row = counts[key]
        total = row["00"] + row["01"]
        rate = row["01"] / total
        rates.append(rate)
        print(f"{key}: {row['01']}/{total} = {rate:.9f}, four-bin total {sum(row.values())}")
    print(f"Difference = {rates[1] - rates[0]:.9f}")

    matrix = loadmat(BytesIO(read_data("Ws/Wphys_all.mat", directory)))["Wph_uq_9797"]
    np.testing.assert_allclose(matrix, matrix.conj().T, atol=1e-9)
    np.testing.assert_allclose(np.trace(matrix), 4, atol=1e-8)
    rho = matrix / np.trace(matrix)
    values = np.linalg.eigvalsh(rho)[::-1]
    if min(values) < -1e-8:
        raise ValueError("Unexpected negative eigenvalue of the physical reconstruction")
    for dimension in (2, 4, 8):
        print(f"Minimum trace distance to rank <= {dimension}: {sum(values[dimension:]):.9f}")

    reshaped = rho.reshape(4, 4, 4, 4)
    earlier = np.trace(reshaped, axis1=1, axis2=3)
    later = np.trace(reshaped, axis1=0, axis2=2)
    mutual_information = entropy(earlier) + entropy(later) - entropy(rho)
    eigenvalues, vectors = np.linalg.eigh(time_transpose(rho))
    negative = eigenvalues < 0
    negativity = -sum(eigenvalues[negative])
    print(f"Temporal mutual information {mutual_information:.9f} nats")
    print(f"Partial-transpose negative eigenvalues {eigenvalues[negative]}")
    print(f"Negativity {negativity:.9f}")
    subspace = vectors[:, negative]
    witness = time_transpose(subspace @ subspace.conj().T)
    spread = np.ptp(np.linalg.eigvalsh(witness))
    print(f"Witness lower bound on trace distance to PPT {negativity / spread:.9f}")
    np.testing.assert_allclose(
        [rates[1] - rates[0], sum(values[2:]), sum(values[4:]), sum(values[8:]),
         mutual_information, negativity, negativity / spread],
        [0.062567822, 0.294517068, 0.149591503, 0.015176341,
         0.230117574, 0.021657468, 0.015485921], atol=1e-8, rtol=0,
    )


if __name__ == "__main__":
    main()
