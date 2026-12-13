"""Check the Rabi reset law for a deterministic phase clock, including multiple reads."""
from itertools import product
from sympy import Rational, cos, pi, simplify, sqrt


def main():
    q = 5
    flip = [simplify((1-cos(pi*k/q))/2) for k in range(2*q)]
    weights = [simplify(flip[j]-flip[j-1]) for j in range(1,q+1)]
    assert all(w.is_positive for w in weights) and sum(weights)==1
    tv = simplify(sum(abs(w-Rational(1,q)) for w in weights)/2)
    assert simplify(tv-(5*sqrt(5)-7)/20)==0

    def evolved(start, lag):
        # Coordinates 0..q-1 carry bit 0, q..2q-1 carry bit 1.
        # A freshly prepared coordinate with waiting time j starts q-j steps into its block.
        row = [0,0]
        for j,w in enumerate(weights,1):
            phase = start*q + q-j
            row[((phase+lag)%(2*q))//q] += w
        return [simplify(x) for x in row]

    rows = {(s,k):evolved(s,k) for s,k in product(range(2),range(2*q))}
    for (s,k),row in rows.items():
        assert simplify(row[1-s]-flip[k])==0 and simplify(row[s]+flip[k]-1)==0
    # One intervening faithful read resets the clock within the reported sign.
    with_read = simplify(sum(rows[0,2][s]*rows[s,3][1] for s in (0,1)))
    assert simplify(with_read-(11-sqrt(5))/16)==0
    print("First-read latent TV:",tv, float(tv))
    print("Flip over five steps with and without a read after step two:", with_read,rows[0,5][1])


if __name__=="__main__":
    main()
