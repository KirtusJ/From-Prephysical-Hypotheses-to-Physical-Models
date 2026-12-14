"""Replay Fig. 3(b)(ii) of Sephton et al. using the original CCD intensities.

Download QW_Results_and_correction.xlsx from https://doi.org/10.5281/zenodo.2597399
and pass its path as the sole argument. The timing model is in supplement S15–S19,
https://doi.org/10.1371/journal.pone.0214891.s001. Python standard library only.
"""
import argparse
import hashlib
import json
from math import erf, fsum, sqrt
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile


SHA256 = "7ff98df0f5984f538224b87bce5b4a08e3269be034fdfcbbfe5415e34476acdf"
SITES = range(-8, 9)
STEPS = range(2, 7)
NAMESPACE = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def read_workbook(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA256:
        raise ValueError("Expected the original workbook in Zenodo record 2597399")
    with ZipFile(path) as archive:
        sheet = ET.fromstring(archive.read("xl/worksheets/sheet2.xml"))
        strings = ET.fromstring(archive.read("xl/sharedStrings.xml"))
    cells = {cell.attrib["r"]: cell.findtext("s:v", namespaces=NAMESPACE)
             for cell in sheet.findall(".//s:c", NAMESPACE)}
    labels = ["".join(strings[int(cells[ref])].itertext()) for ref in ("B1", "B2", "C2", "D2")]
    if labels != ["STEP 4 Asym QW", "Corr Theo", "Theo", "Meas"]:
        raise ValueError("Unexpected source table or column labels")
    columns = [[float(cells[f"{column}{row}"]) for row in range(3, 20)] for column in "ABCD"]
    positions, gated_theory, step_four_theory, measured = columns
    if positions != list(SITES):
        raise ValueError("Unexpected OAM positions")
    return gated_theory, step_four_theory, measured


def rail_masses():
    # Horizontal input in the two circular rails. Use the workbook's OAM sign.
    # Shift first, then apply the Hadamard coin (paper Eq. 4). Track signed
    # integer numerators so destructive interference gives an exact zero.
    amplitudes = {0: (1, 1)}
    depths = {}
    for step in range(1, max(STEPS) + 1):
        next_amplitudes = {}
        for site in range(-step, step + 1):
            left = amplitudes.get(site + 1, (0, 0))[0]
            right = amplitudes.get(site - 1, (0, 0))[1]
            next_amplitudes[site] = (left + right, left - right)
        amplitudes = next_amplitudes
        denominator = 2 ** (step + 1)
        depths[step] = [tuple(v * v / denominator for v in amplitudes.get(site, (0, 0)))
                        for site in SITES]
    return depths


def normalize(values):
    total = fsum(values)
    return [v / total for v in values]


def gate_fraction(step):
    # A 50:50 beamsplitter, 10 ns round trip, 10 ns gate centered at step 4,
    # and measured Gaussian width sigma = 6.107 ns. Common factors cancel.
    center = (step - 4) * 10
    scale = sqrt(2) * 6.107
    return 2 ** (-step - 1) * (erf((center + 5) / scale) - erf((center - 5) / scale))


def camera_distribution(masses, gate, power, basis, normalize_each_step):
    mixed = [0.0] * len(SITES)
    for step, fraction in zip(STEPS, gate):
        if basis == "circular_rails":
            weights = [a ** (power / 2) + b ** (power / 2) for a, b in masses[step]]
        else:
            weights = [(a + b) ** (power / 2) for a, b in masses[step]]
        if normalize_each_step:
            weights = normalize(weights)
        mixed = [value + fraction * weight for value, weight in zip(mixed, weights)]
    return normalize(mixed)


def replay(path):
    source_gate, source_step, measured = read_workbook(path)
    masses = rail_masses()
    gate = normalize([gate_fraction(step) for step in STEPS])
    quadratic = camera_distribution(masses, gate, 2, "circular_rails", False)
    gate_error = max(abs(x - y) for x, y in zip(quadratic, normalize(source_gate)))
    step_error = max(abs(a + b - y) for (a, b), y in zip(masses[4], source_step))
    if max(step_error, gate_error) > 1e-13:
        raise ValueError("Walk orientation or timing prediction differs from the source")
    observed = normalize(measured)  # Column D is rounded; column E is model-corrected.
    peak = SITES.index(-2)
    comparisons = []
    for basis in ("circular_rails", "pooled_site"):
        for power in (1, 2, 3, 4):
            for each_step in (False, True):
                model = camera_distribution(masses, gate, power, basis, each_step)
                distance = fsum(abs(x - y) for x, y in zip(observed, model)) / 2
                comparisons.append({"basis": basis, "amplitude_power": power,
                                    "normalize_each_step": each_step,
                                    "total_variation": distance, "peak_minus_two": model[peak]})
    return {"workbook_sha256": SHA256, "gate_steps": list(STEPS), "gate_fractions": gate,
            "source_check_max_abs_step": step_error, "source_check_max_abs_gate": gate_error,
            "ccd_column_sum": fsum(measured), "ccd_peak_minus_two": observed[peak],
            "comparisons": comparisons}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    print(json.dumps(replay(parser.parse_args().workbook), indent=2))
