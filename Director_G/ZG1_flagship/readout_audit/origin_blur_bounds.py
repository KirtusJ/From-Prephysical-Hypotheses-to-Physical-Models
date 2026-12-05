"""Conditional sharp bounds for the frozen origin read and a stationary detector."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys


def main(result):
    row=json.loads(Path(result).read_text())["exact"]["rows"][8]
    # Deliberately wide plotting brackets. These are not confidence limits.
    first=(F(87,100),F(88,100))
    eighth=(F(585,1000),F(595,1000))
    for law in ("square","count"):
        cells={}
        for site in row["sites"]:
            if site["square"][1]:
                raise ValueError("unexpected irrational entry")
            cells[site["x"]]=F(site["square"][0] if law=="square" else site["count"],row["denominator"])
        center=cells.pop(0)
        other=max(cells.values())
        low=min(a*center for a in first)
        high=max(a*center+(1-a)*other for a in first)
        gap=max(low-eighth[1],eighth[0]-high,0)
        if gap<=0:
            raise ValueError("intervals overlap")
        print(law,"range",low,high,"minimum gap",gap,float(gap))
    print("count retention ceiling",float(F(70,256)/eighth[0]))


if __name__=="__main__":
    main(sys.argv[1])
