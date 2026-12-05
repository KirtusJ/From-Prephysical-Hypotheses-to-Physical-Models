"""Exact three-bit control for the seven-step position marginal at zero field."""
from collections import Counter
from math import comb

# After a left shift, XOR the entry for the arrival site in increasing
# order from -tick+2 to tick-2. All omitted events have zero mask.
rows = {2:(6,),3:(1,2),4:(3,4,1),5:(4,4,1,4),6:(6,3,1,0,5)}
masks = {(tick,x):m for tick,row in rows.items()
         for x,m in zip(range(-tick+2,tick,2),row,strict=True)}

def propagate(pi_site=None):
    state = {(0,1,0):1}
    for tick in range(1,8):
        after = Counter()
        for (x,rail,tag),amp in state.items():
            for step in (-1,1):
                y=x+step
                mask=masks.get((tick,y),0) if step==-1 else 0
                sign=(-1 if x==pi_site else 1)*(-1 if rail==step==-1 else 1)
                after[y,step,tag^mask]+=amp*sign
        state=after
    pos=Counter()
    for (x,rail,tag),amp in state.items():
        pos[x]+=amp*amp
    return tuple(pos[x] for x in range(-7,8,2))

if __name__=='__main__':
    target=tuple(comb(7,k) for k in range(8))
    assert propagate()==target
    print('Zero field:',target)
    for site in range(-6,7):
        law=propagate(site)
        if law!=target:
            assert sum(law)==128
            print('Pi field at',site,':',law)
            break
    else:
        raise AssertionError('Expected a failing single-site phase')
