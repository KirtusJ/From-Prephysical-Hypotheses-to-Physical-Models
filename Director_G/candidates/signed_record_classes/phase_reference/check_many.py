"""Exact checks of the reference-free thermal test and a correlated counterfeit.

Run python -B check_many.py with the standard library. The companion proof is
in many_copies.md. The program uses no numerical optimizer or random sampling.
"""
from fractions import Fraction
from itertools import product

if not __debug__:
    raise RuntimeError("Rerun without -O or -OO so every assertion executes.")

LABELS = tuple(product((1, -1), repeat=2))
ONE = Fraction(1)


def graph_weights(t, transpose=False):
    """Thermal eigenvalues or those after transposing the second station."""
    sign = -1 if transpose else 1
    return tuple((1 + t*(a+b) + sign*t*t*a*b)/4 for a, b in LABELS)


def swapped_measurement_invariance(n):
    """Every visible graph-label monomial has an even count of C factors."""
    t = Fraction(9, 20)
    ordinary, transposed = graph_weights(t), graph_weights(t, True)
    observables = [(1, 1, 1, 1), tuple(a for a, _ in LABELS),
                   tuple(b for _, b in LABELS), tuple(a*b for a, b in LABELS)]

    def means(weights):
        return tuple(sum(x*y for x, y in zip(values, weights)) for values in observables)

    original_means, flipped_means = means(ordinary), means(transposed)
    for word in product(range(4), repeat=n):
        p = q = ONE
        for axis in word:
            p *= original_means[axis]
            q *= flipped_means[axis]
        assert q == (-1)**word.count(3)*p


def pathwise_checks(n):
    """Check the record of Y_1 Y_j parities and the basic Bell-label inequality."""
    t = Fraction(9, 20)
    c, gap = t*t, 2*t+t*t-1
    eta = gap/4
    for labels in product(LABELS, repeat=n):
        left = sum(a for a, _ in labels)/Fraction(n)
        right = sum(b for _, b in labels)/Fraction(n)
        hidden = [a*b for a, b in labels]
        mean = Fraction(sum(hidden), n)
        relative = [hidden[0]*value for value in hidden]
        assert abs(Fraction(sum(relative), n)) == abs(mean)
        assert 1-left-right+mean >= 0
        if left >= t-eta and right >= t-eta and abs(mean) >= c-eta:
            assert mean >= c-eta


def counterfeit(t, n):
    """Return the exact criterion, its all-string worst-case value and marginal."""
    base, flipped = graph_weights(t), graph_weights(t, True)
    gap = 2*t+t*t-1
    alpha = gap/(2*t*t)
    q, w = gap/(1-t)**2, (1+t*t)/(1-t*t)
    assert 0 < q <= 1 < w
    assert (1-alpha)/alpha == 1/q
    ratio = tuple(x/y for x, y in zip(flipped, base))
    assert 0 < ratio[0] < 1 and ratio[1:] == (w, w, -q)
    marg = tuple((1-alpha)*x + alpha*y for x, y in zip(base, flipped))
    assert marg == (ONE/2, t/2, t/2, ONE/2-t)
    assert sum(marg) == 1 and min(marg) >= 0 and max(marg) == ONE/2
    # Enumerate sectors by their three counts rather than all 4^n strings.
    ratios = [ratio[0]**p * w**(n-p-m) * (-q)**m
              for p in range(n+1) for m in range(n-p+1)]
    worst = min(ratios)
    assert worst == -q * w**(n-1)
    positive = (1-alpha) + alpha*worst >= 0
    criterion = q*q * w**(n-1)
    assert positive == (criterion <= 1)
    return positive, criterion


def ceil_fraction(x):
    return -((-x.numerator)//x.denominator)


def binomial_window(n, prob, lo, hi):
    """Exact mass of lo <= successes <= hi; all terms use one denominator."""
    assert 0 < prob < 1
    lo, hi = max(0, lo), min(n, hi)
    if lo > hi:
        return Fraction(0)
    success, denominator = prob.numerator, prob.denominator
    failure = denominator-success
    term = failure**n
    mass = 0
    for j in range(hi+1):
        if j >= lo:
            mass += term
        if j < hi:
            dividend, divisor = term*(n-j)*success, (j+1)*failure
            term, rem = divmod(dividend, divisor)
            assert rem == 0
    return Fraction(mass, denominator**n)


def count_below(n, mean):
    """Largest binomial count with observed sign mean strictly below mean."""
    return ceil_fraction(n*(1+mean)/2)-1


def count_above(n, mean):
    """Smallest binomial count with observed sign mean strictly above mean."""
    cutoff = n*(1+mean)/2
    return cutoff.numerator//cutoff.denominator+1


def honest_scores(t, n):
    """Observable one-sided bound, using all three exact honest setting laws."""
    c = t*t
    gap = 2*t+c-1
    eta = gap/4
    a, h = t-eta, c-eta
    assert h > 0 and 2*a+h > 1
    a_tail = binomial_window(n, (1+t)/2, 0, count_below(n, a))
    c_tail = binomial_window(n, (1+c)/2, count_above(n, -h), count_below(n, h))
    total_tail = 2*a_tail+c_tail
    lower_fidelity = (1+2*t+h-(1+h)*total_tail)/4
    return total_tail, lower_fidelity


def rounded_interval(value, digits=8):
    scale = 10**digits
    x = value*scale
    low = x.numerator//x.denominator
    high = ceil_fraction(x)

    def fixed(n):
        integer, part = divmod(abs(n), scale)
        return f"{'-' if n < 0 else ''}{integer}.{part:0{digits}d}"

    return f"[{fixed(low)}, {fixed(high)}]"


def universal_bound_example(t, n):
    """Prove a sufficient exponential bound using a rational lower bound on exp."""
    c, gap = t*t, 2*t+t*t-1
    eta = gap/4
    x = n*eta*eta/2
    term = partial_sum = ONE
    for j in range(1, 21):
        term *= x/j
        partial_sum += term
    alpha_upper = 3/partial_sum
    return 2*t+c-eta-(1+c-eta)*alpha_upper > 1


if __name__ == "__main__":
    for n in range(1, 6):
        pathwise_checks(n)
        swapped_measurement_invariance(n)
    assert binomial_window(31, Fraction(9, 20), 0, 31) == 1
    for n, mean in [(9, Fraction(1, 3)), (10, Fraction(0))]:
        eligible = {i for i in range(n+1) if abs(Fraction(2*i-n, n)) < mean}
        computed = set(range(count_above(n, -mean), count_below(n, mean)+1))
        assert eligible == computed

    for t in (Fraction(9, 20), Fraction(21, 50)):
        n = 1
        while counterfeit(t, n)[0]:
            n += 1
        passed = counterfeit(t, n-1)[1]
        failed = counterfeit(t, n)[1]
        print(f"t={t}: fixed-form counterfeit PSD through n={n-1}, fails at n={n}; "
              f"criterion {rounded_interval(passed)} then {rounded_interval(failed)}")

    t = Fraction(9, 20)
    for n in (4096, 8192):
        tail, fidelity = honest_scores(t, n)
        print(f"t={t}, n={n}: total bad-event probability bound {rounded_interval(tail)}, "
              f"average target Bell fidelity >= {rounded_interval(fidelity)}")
        assert (fidelity > ONE/2) == (n == 8192)
    assert universal_bound_example(t, 16384)
    print("The analytical exponential bound also certifies t=9/20 at n=16384.")
