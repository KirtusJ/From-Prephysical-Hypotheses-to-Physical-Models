"""Seven-step response to a continuous phase at -2 on eight binary backgrounds."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb

MASKS = {t: dict(zip(range(2-t, t, 2), row)) for t, row in enumerate(
    [(5,), (4, 1), (6, 2, 7), (5, 6, 2, 2), (1, 3, 6, 4, 4)], 2)}
POSITIONS = tuple(range(-7, 8, 2))
BACKGROUNDS = tuple(product((0, 1), repeat=3))


def harmonics(background):
    """Return exact coefficients of 128 times the position discrepancy."""
    cells = defaultdict(list)
    field = {x for x, bit in zip((-1, 0, 1), background) if bit}
    for word in product((-1, 1), repeat=7):
        x, rail, tag, sign, visits = 0, 1, 0, 1, 0
        for t, move in enumerate(word, 1):
            if x in field:
                sign *= -1
            visits += x == -2
            x += move
            if move == -1:
                sign *= rail
                tag ^= MASKS.get(t, {}).get(x, 0)
            rail = move
        cells[x, rail, tag].append((sign, visits))
    coefficients = Counter()
    for (x, rail, tag), paths in cells.items():
        for (a, u), (b, v) in combinations(paths, 2):
            coefficients[x, abs(u-v)] += 2*a*b
    return {key: value for key, value in coefficients.items() if value}



def position_law(background, angle):
    from cmath import exp
    field = {x: -1 for x, bit in zip((-1, 0, 1), background) if bit}
    field[-2] = exp(-1j * angle)
    state = {(0, 1, 0): 1}
    for t in range(1, 8):
        updated = defaultdict(complex)
        for (x, rail, tag), amplitude in state.items():
            amplitude *= field.get(x, 1)
            updated[x+1, 1, tag] += amplitude
            updated[x-1, -1, tag ^ MASKS.get(t, {}).get(x-1, 0)] += rail * amplitude
        state = updated
    law = Counter()
    for (x, rail, tag), amplitude in state.items():
        law[x] += abs(amplitude)**2 / 128
    return law


def check():
    from math import cos, pi
    for background in BACKGROUNDS:
        left, center, right = background
        direction = (left == right) * (-1)**center
        expected = {(1, 0): 4*direction, (1, 1): -4*direction,
                    (-1, 0): -4*direction, (-1, 1): 4*direction}
        assert harmonics(background) == {k: v for k, v in expected.items() if v}
        for i in range(65):
            angle = pi*i/32
            law = position_law(background, angle)
            for k, x in enumerate(POSITIONS):
                shift = direction * (1-cos(angle))/32 if x == 1 else 0
                if x == -1:
                    shift = -direction * (1-cos(angle))/32
                assert abs(law[x] - comb(7, k)/128 - shift) < 1e-14


def figure():
    import matplotlib.pyplot as plt
    import numpy as np
    from pathlib import Path
    from matplotlib.ticker import PercentFormatter
    fig, (law, response) = plt.subplots(1, 2, figsize=(9.5, 3.65), layout='constrained')
    sites = np.array(POSITIONS)
    target = np.array([comb(7, k)/128 for k in range(8)])
    measured = position_law((0, 0, 0), np.pi)
    law.bar(sites-.35, target, .68, color='#a7b1b9', label='Binomial target')
    law.bar(sites+.35, [measured[x] for x in sites], .68, color='#206486',
            label='Three-bit record')
    law.set(xticks=sites, xlabel='Final position', ylabel='Probability',
            title='Phase of π at site −2 alone')
    law.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
    law.legend(frameon=False, fontsize=9)
    angles = np.linspace(0, 2*np.pi, 257)
    for factor, color, label in [(1, '#206486', 'Equal flanks, center 0'),
                                 (0, '#545b61', 'Unequal flanks'),
                                 (-1, '#b45226', 'Equal flanks, center π')]:
        response.plot(angles, factor*(1-np.cos(angles))/32, color=color, label=label, lw=2)
    response.set(xticks=[0, np.pi, 2*np.pi], xticklabels=['0', 'π', '2π'],
                 yticks=[-1/16, 0, 1/16], yticklabels=['−1/16', '0', '+1/16'],
                 xlabel='Phase at site −2 (radians)', ylabel='Probability shift at +1',
                 title='Response on eight binary backgrounds', ylim=(-.105, .105))
    response.legend(loc='lower left', ncol=1, frameon=False, fontsize=8,
                    bbox_to_anchor=(1.01, .29))
    for ax in (law, response):
        ax.spines[['right', 'top']].set_visible(False)
    fig.savefig(Path(__file__).with_name('w7_phase_response.pdf'))


if __name__ == '__main__':
    check()
    figure()
