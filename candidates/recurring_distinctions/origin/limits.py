"""Integer controls for the two orders of limits. Standard library only."""
from fractions import Fraction


def center(j):
    return (j // 2) * (-1 if j % 2 else 1)


def survives(x, n):
    return all((x-center(j)) % 8**(j+1) for j in range(1, n+1))


def check(ok):
    if not ok:
        raise ValueError("limit control failed")


check([center(j) for j in range(1, 8)] == [0, 1, -1, 2, -2, 3, -3])
for n in range(1, 6):
    period = 8**(n+1)
    count = sum(survives(-t, n) for t in range(period))
    # Retain a cylinder only if no shorter one already covers its center.
    removed = sum(8**(n-j) for j in range(1, n+1)
                  if all((center(j)-center(i)) % 8**(i+1) for i in range(1, j)))
    check(count == period-removed and 56*count >= 55*period)
    print(n, count, period, Fraction(count, period))
for T in range(1, 101):
    check(not any(survives(-t, 2*T-1) for t in range(T)))
    check(survives(1-T, 2*T-2) == (T != 65))
print("100 windows checked. The one-step-short detector already excludes the last point for T=65.")
