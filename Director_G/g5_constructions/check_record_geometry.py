"""Exact record rank and bounded-depth reversible classical simulation."""
from fractions import Fraction as F
from itertools import product


def move(v, letter):
    x,y,z=v
    c,s=F(3,5),F(4 if letter>0 else -4,5)
    if abs(letter)==1:
        return x,c*y-s*z,s*y+c*z
    return c*x+s*z,y,-s*x+c*z


def execute(v,word):
    for letter in word:
        v=move(v,letter)
    return v


def prob(v):
    return (1+v[2])/2


def determinant(rows):
    if len(rows)==1:
        return rows[0][0]
    return sum((-1)**j*x*determinant([r[:j]+r[j+1:] for r in rows[1:]])
               for j,x in enumerate(rows[0]))


if __name__=='__main__':
    origin=(F(0),F(0),F(1))
    letters=(1,-1,2,-2)
    probes=[(),(1,),(-1,),(2,)]
    H=[[prob(execute(execute(origin,u),tuple(-k for k in reversed(v))))
        for u in probes] for v in probes]
    det=determinant(H)
    if not det:
        raise ValueError("fiducials did not span four dimensions")

    depth=4
    ball={origin}
    for _ in range(depth):
        ball.update({move(v,l) for v in ball for l in letters})
    states=sorted(ball)
    perms={}
    for l in (1,2):
        partial={v:move(v,l) for v in states if move(v,l) in ball}
        unused=sorted(ball-set(partial.values()))
        partial.update(zip(sorted(ball-set(partial)),unused,strict=True))
        if set(partial.values())!=ball:
            raise ValueError("classical transition failed to be bijective")
        perms[l]=partial
        perms[-l]={w:v for v,w in partial.items()}
    checked=0
    for length in range(depth+1):
        for word in product(letters,repeat=length):
            cell=origin
            for l in word:
                cell=perms[l][cell]
            if prob(cell)!=prob(execute(origin,word)):
                raise ValueError((word,cell))
            checked+=1
    # Find the return period of the positive first generator on this source.
    cell=perms[1][origin]
    period=1
    while cell!=origin:
        cell=perms[1][cell]
        period+=1
        if period>len(ball):
            raise ValueError("permutation cycle")
    if prob(execute(origin,(1,)*period))==1:
        raise ValueError("the physical rotation falsely returned")
    table=(F(1),F(3,4),F(0),F(3,4))
    eig=sum((-1)**j*x for j,x in enumerate(table))
    if eig!=F(-1,2):
        raise ValueError("self-dual Gram control")
    print("determinant",det,"states",len(ball),"words",checked,
          "permutation return",period,"adverse eigenvalue",eig)
