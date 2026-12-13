"""Two indistinguishable hard-core charges. Exact site and link propagation."""
from collections import defaultdict
from itertools import product

import sympy as sp

C, S = sp.Rational(3,5), sp.Rational(4,5)
I = sp.eye(2)
X = sp.Matrix([[0,1],[1,0]])
Y = sp.Matrix([[0,-sp.I],[sp.I,0]])
Z = sp.diag(1,-1)
W = (3-4*sp.I)/5
START = (1<<0) | (1<<2)


def check_gauss(occupied, links):
    for j in range(4):
        assert ((occupied>>j) ^ (links>>j) ^ (links>>((j-1)%4))) & 1 == 0


def rotate(state, bond):
    right = (bond+1)%4
    out = defaultdict(lambda: sp.S.Zero)
    for (occupied, links), value in state.items():
        left_full, right_full = (occupied>>bond)&1, (occupied>>right)&1
        if left_full == right_full:
            out[occupied,links] += value
            continue
        out[occupied,links] += C*value
        moved = occupied ^ (1<<bond) ^ (1<<right)
        field = links ^ (1<<bond)
        check_gauss(moved,field)
        out[moved,field] += (S if left_full else -S)*value
    return out


def return_block(bonds, after, phase, matter):
    ret = sp.zeros(2)
    for e in (0,1):
        initial_links = 3 ^ (15*e)
        check_gauss(START,initial_links)
        state = {(START,initial_links): sp.S.One}
        for k,bond in enumerate(bonds,1):
            state = rotate(state,bond)
            if k == after:
                state = {(occ,f): v*phase**f.bit_count()*matter**((occ>>1)&1)
                         for (occ,f),v in state.items()}
        for (occ,links), v in state.items():
            if occ == START:
                bit = links>>3
                assert links == 3 ^ (15*bit)
                ret[bit,e] += v
    return ret


def same(a,b):
    return (a-b).applyfunc(sp.simplify) == sp.zeros(*a.shape)


def paired_return(contact):
    """Propagate both rings before and after the neutral density contact."""
    gram = sp.zeros(4)
    for e,f in product((0,1),repeat=2):
        initial = [(START,3 ^ (15*bit)) for bit in (e,f)]
        split = [rotate({key:sp.S.One},0) for key in initial]
        paired = defaultdict(lambda:sp.S.Zero)
        for (ka,va),(kb,vb) in product(split[0].items(),split[1].items()):
            sign = -1 if contact and (ka[0]&kb[0]&2) else 1
            weighted = sign*va*vb*W**(ka[1].bit_count()+kb[1].bit_count())
            for (la,aa),(lb,bb) in product(rotate({ka:1},0).items(),rotate({kb:1},0).items()):
                paired[la,lb] += weighted*aa*bb
        assert sp.simplify(sum(v*sp.conjugate(v) for v in paired.values()))==1
        assert all((ka,kb)==tuple(initial) for ka,kb in paired if ka[0]==kb[0]==START)
        v = paired[tuple(initial)]
        gram[2*e+f,2*e+f] = sp.simplify(v*sp.conjugate(v))
    return gram


def main():
    w = sp.Symbol("w",nonzero=True)
    a = C**8+S**8
    b = 2*C**4*S**4
    for phase in (1,w):
        block = return_block((0,2,1,3),1,phase,1)
        expected = C**4*phase**2*I + S**4*X*sp.diag(phase,phase**3)
        assert same(block,expected)
        gram = block.T.subs(w,1/w)*block
        co = (phase+1/phase)/2 if phase != 1 else 1
        si = (phase-1/phase)/(2*sp.I) if phase != 1 else 0
        assert same(gram,a*I+b*(co*X-si*Y))
    short = return_block((0,0),1,w,w)
    assert same(short,sp.diag(C**2*w**2-S**2*w**2,C**2*w**2-S**2*w**4))
    gram = (short.T.subs(w,1/w)*short).subs(w,W).applyfunc(sp.simplify)
    assert gram == sp.diag(sp.Rational(49,625),sp.Rational(10441,15625))
    test = sp.Matrix([[sp.Rational(4,5), (1+2*sp.I)/10],
                      [(1-2*sp.I)/10, sp.Rational(1,5)]])
    assert test.is_positive_semidefinite
    p = []
    for block in (return_block((0,2,1,3),1,1,1),return_block((0,2,1,3),1,W,1),short.subs(w,W)):
        p.append(sp.simplify((test*block.H*block).trace()))
    x = (p[0]-a)/b
    y = (sp.re(W)*x-(p[1]-a)/b)/sp.im(W)
    z = (2*p[2]-gram.trace())/(gram[0,0]-gram[1,1])
    assert same((I+x*X+y*Y+z*Z)/2,test)
    pair = paired_return(True)
    a_pair = sp.Rational(174049,390625)
    b_pair = sp.Rational(1327104,9765625)
    assert pair == a_pair*sp.eye(4) + b_pair*sp.kronecker_product(Z,Z)
    no_contact = paired_return(False)
    assert no_contact == no_contact[0,0]*sp.eye(4)
    joint = sp.simplify((sp.kronecker_product(test,test)*pair).trace())
    assert sp.simplify((joint-a_pair)/b_pair-z**2)==0
    assert (pair[0,0]+pair[3,3])/2 == pair[0,0] != pair.trace()/4
    # No common final occupation/link cell from the two columns through three addressed hops.
    for n in range(4):
        for word in product(range(4),repeat=n):
            columns = [{(START,field):sp.S.One} for field in (3,12)]
            for bond in word:
                columns = [rotate(col,bond) for col in columns]
            assert not set(columns[0]).intersection(columns[1])
    print("Two hard-core exchange reads and the two-hop reference read reconstruct all three axes.")
    print("Sharp zero, sharp one and mixed reference rates:", gram[0,0],gram[1,1],gram.trace()/2)


if __name__ == "__main__":
    main()
