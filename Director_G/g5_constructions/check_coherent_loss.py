"""One shared coherent detector that erases the hidden-copy contrast."""
from collections import defaultdict
from fractions import Fraction as F


def amplitudes(order):
    state = {(0,1,0,None):1}
    for tick in range(1,15):
        nxt = defaultdict(int)
        for (x,coin,sheet,tag),value in state.items():
            for direction in (-1,1):
                if tick in (2,4) and direction != (-1)**(tick//2):
                    continue
                y = x + direction
                branch = y if tick == 8 else tag
                if tick == 8 and branch not in (2,4):
                    continue
                key = (y,direction,(sheet+x//2)%order,branch)
                nxt[key] += -value if direction == coin == -1 else value
        state = nxt
    return state


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def probe(a,b):
    common = [x+y for x,y in zip(a,b)]
    p, q = dot(common,common), dot(a,a)+dot(b,b)
    diff = p-q
    if not diff:
        return p, q, F(1), F(0), p, p, q
    direction = 1 if diff > 0 else -1
    w = [(t > 0)-(t < 0) for x,y in zip(a,b) for t in (x+direction*y,)]
    alpha = F(diff, 2*dot(w,a)*dot(w,b))
    loss_eigenvalue = alpha*dot(w,w)
    if not 0 <= loss_eigenvalue <= 1:
        raise ValueError("not a detector effect")
    retained_p = p-alpha*dot(w,common)**2
    retained_q = q-alpha*(dot(w,a)**2+dot(w,b)**2)
    if retained_p != retained_q:
        raise ValueError("visible position still distinguished")
    diag = [1-alpha*t*t for t in w]
    twirled_p = sum(e*z*z for e,z in zip(diag,common))
    twirled_q = sum(e*(x*x+y*y) for e,x,y in zip(diag,a,b))
    return p, q, min(diag), loss_eigenvalue, retained_p, twirled_p, twirled_q


if __name__ == "__main__":
    for order in (29,30):
        state = amplitudes(order)
        floors = []
        rows = []
        for site in sorted({x for x,_,_,_ in state}):
            cells = [(site,rail,sheet) for rail in (-1,1) for sheet in range(order)]
            a,b = ([state.get((*cell,tag),0) for cell in cells] for tag in (2,4))
            p,q,floor,loss,matched,tp,tq = probe(a,b)
            if site == -2:
                contrasts = [2*x*y for x,y in zip(a,b)]
                if sorted(t for t in contrasts if t) != [2,2,6]:
                    raise ValueError("shared diagonal calibration lost its sign witness")
            floors.append(floor)
            rows.append((p,q))
            if site == 2 and not ((p,q)==(468,420) and tp>420 >= tq):
                raise ValueError("late-plus twirl control failed")
            print(order,site,p,q,floor,loss,matched,tp-tq)
        if min(floors) != F(211,216) or tuple(map(sum,zip(*rows))) != (1472,1472):
            raise ValueError("sharp calibration floor or early normalization")
