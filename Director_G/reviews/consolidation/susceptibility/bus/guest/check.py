from pathlib import Path
import csv
from reference import replay

if __name__=="__main__":
    with Path(__file__).with_name("observations.csv").open(newline="") as f:
        rows=list(csv.DictReader(f))
    measured={f"{r['readout']},{r['d_index']}":int(r['ppm']) for r in rows}
    expected=replay()
    if len(rows)!=len(measured) or set(expected)!=set(measured):
        raise ValueError("Observation grid differs")
    err=max(abs(v-measured[k]) for k,v in expected.items())
    if err>1:raise ValueError(err)
    print(f"Checked {len(rows)} numerical values; maximum difference {err} ppm.")
