"""Read the two historical detector-control tables from the authors' 2013 chapter."""
import argparse
import hashlib
import json
from pathlib import Path

import pymupdf


def read_table(page, first, last):
    lines = page.get_text().splitlines()
    cells = lines[lines.index(first):lines.index(last)+1]
    if len(cells) != 42:
        raise ValueError("Unexpected table shape")
    rows = []
    for i in range(0,len(cells),6):
        raw = cells[i:i+6]
        trigger, reflected, transmitted, seconds, measured, printed = [
            float(item.replace(",","")) for item in raw]
        launches = trigger*seconds
        both = measured/launches
        one = (reflected+transmitted)/trigger-2*both
        independent = reflected*transmitted*seconds/trigger
        rows.append({"printed_cells":raw,"approx_gates_from_rates":launches,
                     "measured_double_total":int(measured),"independent_from_printed_rates":independent,
                     "printed_independent":printed,"p_both":both,"p_exactly_one":one,
                     "p_neither":1-one-both,"p_exactly_one_given_any":one/(one+both)})
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chapter",type=Path)
    parser.add_argument("--thesis",type=Path,help="Verify the scanned primary edition for the duration comparison")
    args = parser.parse_args()
    data = args.chapter.read_bytes()
    if hashlib.sha256(data).hexdigest() != "fd99c60eef304ddd1319a9f6b376f8f2b846b2e7ca3c9e0e34d2e9295a242ec7":
        raise ValueError("Different input edition")
    with pymupdf.open(stream=data,filetype="pdf") as pdf:
        cascade = read_table(pdf[27],"4720","367")
        diode = read_table(pdf[28],"4760","955")
    if not (2.01 < cascade[0]["independent_from_printed_rates"] < 2.02
            and cascade[0]["printed_independent"] == 25.5
            and cascade[1]["measured_double_total"] == 9
            and 50.7 < cascade[1]["independent_from_printed_rates"] < 50.8
            and diode[1]["measured_double_total"] == 153):
        raise ValueError("Historical control or adverse row did not reproduce")
    output = {"cascade_table_10_2":cascade,"diode_table_10_3":diode}
    if args.thesis is not None:
        scan = args.thesis.read_bytes()
        if hashlib.sha256(scan).hexdigest() != "459b52f319600574d62247d5abae8f3aa3fb39e171593bae42a3936a88d8c2f8":
            raise ValueError("Different thesis scan")
        # Visual transcription of original Table II-3, p. 103 (PDF p. 115).
        # A matching digest identifies the scan. The arithmetic does not read the pixels.
        seconds = 15200
        trigger,reflected,transmitted = map(float,cascade[0]["printed_cells"][:3])
        expected = reflected*transmitted*seconds/trigger
        if not 25.48 < expected < 25.49:
            raise ValueError("Earlier exposure fails to reproduce the stated independent count")
        output["thesis_first_cascade_row"] = {"visually_read_exposure_s":seconds,
                                             "expected_from_rates":expected,
                                             "measured_double_total":6}
    print(json.dumps(output,indent=2))
