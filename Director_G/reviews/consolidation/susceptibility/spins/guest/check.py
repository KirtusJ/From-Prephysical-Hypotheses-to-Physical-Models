from pathlib import Path
import csv
from reference import replay

if __name__=="__main__":
    with Path(__file__).with_name("observations.csv").open(newline="") as f:
        rows=list(csv.DictReader(f))
    actual={f"{row['index']},{row['angle_index']}":int(row['ppm']) for row in rows}
    expected=replay()
    if actual.keys()!=expected.keys() or len(actual)!=len(rows):raise ValueError("Incomplete grid")
    error=max(abs(v-expected[k]) for k,v in actual.items())
    if error>1:raise ValueError(error)
    print(f"Verified {len(rows)} probabilities and norms from eight-state propagation. Maximum discrepancy {error} ppm.")
