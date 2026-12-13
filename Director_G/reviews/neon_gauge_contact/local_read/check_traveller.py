"""Check local transport of the winding Fourier reader on a four-link Z3 ring."""
from itertools import product

L, M = 4, 3


def gauss(x, flux):
    return tuple((flux[i]-flux[i-1]+(x == i)-(i == 0)) % M for i in range(L))


def bond_swap(x, flux, bond):
    left, right = bond, (bond+1) % L
    out = list(flux)
    if x == left:
        out[bond] = (out[bond]+1) % M
        x = right
    elif x == right:
        out[bond] = (out[bond]-1) % M
        x = left
    return x, tuple(out)


def laps(x, flux, tag, sign):
    # Two fixed-duration tours. For inactive tag branches each addressed gate waits.
    bonds = range(L) if sign == 1 else reversed(range(L))
    schedule = tuple(bonds)
    for tour in (1, 2):
        if tag >= tour:
            for bond in schedule:
                x, flux = bond_swap(x, flux, bond)
    return x, flux


def check():
    configs = list(product(range(M), repeat=L))
    for x, flux, bond in product(range(L), configs, range(L)):
        new_x, out = bond_swap(x, flux, bond)
        assert gauss(new_x, out) == gauss(x, flux)
        assert bond_swap(new_x, out, bond) == (x, flux)
    for flux in configs:
        tag = flux[-1]  # charge starts at the cut, tag zero before copy
        x, cleared = laps(0, flux, tag, -1)
        assert x == 0 and cleared[-1] == 0
        assert cleared == tuple((v-tag) % M for v in flux)
        for output_tag in range(M):  # local Fourier branch at the cut
            phase = output_tag*tag % M
            x, out = laps(0, cleared, output_tag, +1)
            returned_tag = (output_tag-out[-1]) % M
            assert (x, returned_tag) == (0, 0)
            assert out == tuple((v-tag+output_tag) % M for v in flux)
            assert phase == flux[-1]*out[-1] % M
            assert gauss(x, out) == gauss(0, flux)
    print("1,296 bond columns preserve every modular defect and invert exactly; "
          "all 243 Fourier branches restore the charged probe and its tag")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    check()
