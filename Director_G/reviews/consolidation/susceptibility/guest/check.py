import csv
from fractions import Fraction
from pathlib import Path

def main():
    path=Path(__file__).with_name("observations.csv")
    with path.open(newline="") as f:
        rows=list(csv.DictReader(f))
    seen=set()
    for row in rows:
        n,s=int(row["n"]),int(row["s"])
        a=Fraction(1,n)
        expected=(1-s)*(4-s)/((a-s)*(2-s)*(8-s))
        actual=Fraction(int(row["numerator"]),int(row["denominator"]))
        if (n,s) in seen or actual!=expected:
            raise ValueError((n,s,actual,expected))
        seen.add((n,s))
    if seen!={(n,s) for n in range(2,33) for s in (0,1,4)}:
        raise ValueError("Incomplete grid")
    print("93 exact rational matches. Static endpoints 1/2 and 8; both probes vanish.")
if __name__=="__main__": main()
