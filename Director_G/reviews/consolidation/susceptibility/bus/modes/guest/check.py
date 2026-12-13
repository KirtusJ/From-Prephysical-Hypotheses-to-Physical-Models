import csv
from pathlib import Path
from reference import replay

if __name__=="__main__":
    expected=replay()
    with Path(__file__).with_name("observations.csv").open(newline="") as f:
        rows=list(csv.DictReader(f))
    actual={f"{r['send_index']},{r['overlap_index']}":int(r['score_ppm']) for r in rows}
    if len(rows)!=len(actual) or actual.keys()!=expected.keys():raise ValueError("Incomplete grid")
    delta=max(abs(v-expected[k]) for k,v in actual.items())
    if delta>1:raise ValueError(delta)
    print(f"Verified {len(rows)} scores against the reduced six-mode state; max difference {delta} ppm.")
