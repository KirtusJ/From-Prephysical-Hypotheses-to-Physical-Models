"""Parity-symmetric T-3 bit registers with any one selected odd varying layer."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_parity import direct_terminal


def fluxes(ticks, layer):
    if layer<3 or layer%2==0 or ticks<layer+2:
        raise ValueError("Choose an odd layer from 3 through T-2")
    middle = (layer-1)//2
    rows = [[1<<(s-1)]*s for s in range(1,layer)]
    row = []
    for index in range(layer):
        j = min(index,layer-1-index)
        # Alternating cross-layer parity bits flip exactly 2(j+1) initial steps.
        row.append(0 if j==middle else (4**(j+1)-1)//3)
    rows.append(row)
    for s in range(layer+1,ticks-1):
        rows.append([1<<(s-2)]*s)
    return rows


def check():
    for ticks in range(5,13):
        possibilities = list(range(3,ticks-1,2))
        for layer in possibilities:
            rows = fluxes(ticks,layer)
            assert max(map(max,rows)).bit_length() == ticks-3
            assert [i for i,row in enumerate(rows,1) if len(set(row))>1] == [layer]
            assert not direct_terminal(ticks,rows)
        print(ticks, "ticks, every static potential, passing exceptional layers", possibilities)
    corrupted = fluxes(11,9)
    corrupted[-1][4] = 1
    assert direct_terminal(11,corrupted)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check()
