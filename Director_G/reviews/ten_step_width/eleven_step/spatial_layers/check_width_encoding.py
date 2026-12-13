"""Adverse controls for the width-conditioned clausal relaxation used at five layers."""
from functools import reduce
from operator import xor
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from five_cnf import encode


def forced_model(clauses):
    """Run only unit propagation. These fixtures fix every free output word."""
    assigned = set()
    while True:
        units = set()
        unresolved = False
        for clause in clauses:
            if any(lit in assigned for lit in clause):
                continue
            rest = [lit for lit in clause if -lit not in assigned]
            if not rest:
                return False
            unresolved = True
            if len(rest)==1:
                units.add(rest[0])
        if not unresolved:
            return True
        if not units:
            raise AssertionError("Control has unconstrained output bits")
        if any(-lit in units for lit in units):
            return False
        assigned |= units


def check():
    # Even the seven low-coordinate labels are not in the standard basis.
    basis = [3,2,4,8,16,32,64]
    def lift(word):
        return reduce(xor,(b for i,b in enumerate(basis) if word >> i & 1),0)
    for u,v in ((0,0),(17,91),(127,1),(64,64)):
        excluded = {lift(i) for i in range(1,128)}
        for high, value in ((128,u),(256,v)):
            excluded.update(high^lift(i) for i in range(128) if i!=value)
        single = 128 ^ lift(u)
        joint = 384 ^ lift(u ^ v)
        row = {single:-7,joint:7}
        _, positive = encode(9, excluded, [row], basis)
        _, negative = encode(9, excluded, [row,{joint:1}], basis)
        assert forced_model(positive)
        assert not forced_model(negative)
    print("Four linear maps satisfy their positive models; four corrupted rows fail.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check()
