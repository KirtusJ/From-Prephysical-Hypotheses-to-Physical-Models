"""Exact witness attaining the two-event zero-field locality lower bound."""
from collections import Counter
from math import comb

def law(exceptions, pi_site=None):
    left_masks=(0,1,2,3,4,5,0)
    state={(0,1,0):1}
    for tick,base in enumerate(left_masks,1):
        following=Counter()
        for (site,rail,tag),amp in state.items():
            for step in (-1,1):
                end=site+step
                write=(base if step==-1 else 0) ^ exceptions.get((tick,end,step),0)
                sign=(-1 if rail==step==-1 else 1)*(-1 if site==pi_site else 1)
                following[end,step,tag^write]+=amp*sign
        state=following
    counts=Counter()
    for (site,rail,tag),amp in state.items():
        counts[site]+=amp*amp
    return tuple(counts[x] for x in range(-7,8,2))

if __name__=='__main__':
    target=tuple(comb(7,k) for k in range(8))
    writes={(2,0,1):6,(4,0,-1):3}
    assert law(writes)==target
    for event in writes:
        assert law({event:writes[event]})!=target
    assert law({})!=target
    print('Both origin exceptions:',law(writes))
    for site in range(-6,7):
        shifted=law(writes,pi_site=site)
        if shifted!=target:
            print('Single pi shift at',site,':',shifted)
            break
    else:
        raise AssertionError('Expected single-site phase control to distinguish this record')
