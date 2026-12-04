"""Integer certificates for terminal rail and cyclic-sheet randomizations."""
from fractions import Fraction
from itertools import product

from pathlib import Path
import runpy

loss_check = runpy.run_path(str(Path(__file__).with_name("check_coherent_loss.py")))
amplitudes = loss_check["amplitudes"]
probe = loss_check["probe"]

RAILS = (-1, 1)
LOSS = Fraction(5, 216)


def echo(site, rail, wide):
    """Record the signed sheet gain and final site/rail of one four-tick loop."""
    gain = 0
    start = site
    for step in ((-1, -1, 1, 1) if wide else (-1, 1, -1, 1)):
        gain += site // 2
        direction = rail * step
        site += direction
    assert site == start and direction == rail
    return gain


def certificates(order, site, state):
    def branch(rail, sheet, tag):
        return state.get((site, rail, sheet % order, tag), 0)

    def delta(r,j,v,k):
        return sum(branch(r,j,t)*branch(v,k,6-t) for t in (2,4))

    trace = sum(delta(r,j,r,j) for r,j in product(RAILS,range(order)))
    columns = {}
    for action in ('translation', 'echo'):
        totals = []
        for r,v in product(RAILS,repeat=2):
            slope = 1 if action == 'translation' else r*v
            orbit_sums = [sum(delta(r,j,v,slope*j+h) for j in range(order))
                          for h in range(order)]
            totals.append(sum(map(abs,orbit_sums)))
        columns[action] = (sum(totals), trace-LOSS*sum(totals))
    rail_cost = sum(abs(delta(r,j,r,k)) for r,j,k in
                    product(RAILS,range(order),range(order)))
    columns['rail sign'] = (rail_cost,trace-LOSS*rail_cost)
    cells = list(product(RAILS,range(order)))
    a,b = ([branch(r,j,t) for r,j in cells] for t in (2,4))
    _,_,floor,_,matched,_,_ = probe(a,b)
    assert floor >= 1-LOSS and matched > 0  # probe also checks cancellation.
    return columns


def main():
    expected = {(29,-2):(216,224,300), (29,2):(1828,1788,2664),
                (30,-2):(212,220,300), (30,2):(1884,1824,2664)}
    for order in (29,30):
        state = amplitudes(order)
        for site,rail in product(range(-10,11),RAILS):
            assert echo(site,rail,True)-echo(site,rail,False) == -rail
        for site in (-2,2):
            data = certificates(order,site,state)
            assert tuple(cost for cost,_ in data.values()) == expected[order,site]
            assert all(data[control][1] > 0 for control in ('translation','echo'))
            if site == -2:
                assert data['rail sign'][1] == Fraction(55,18)
            print(order,site,data)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('This exact checker requires Python assertions enabled.')
    main()
