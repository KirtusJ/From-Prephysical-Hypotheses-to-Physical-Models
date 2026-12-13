"""Replay the third-root network with integer matrices; all 81 terminal states count."""
import json
from fractions import Fraction
from itertools import product
from pathlib import Path

import numpy as np


# An Eisenstein amplitude a+b*w is the column (a,b). W is multiplication by w.
I = np.eye(2,dtype=object)
W = np.array([[0,-1],[1,-1]],dtype=object)
W2 = W @ W
zero = 0*I
identity = np.eye(6,dtype=object)


def permutation(images):
    return np.kron(np.eye(3,dtype=object)[:,images],I)


def fourier(sign):
    roots = [I,W,W2]
    return np.block([[roots[sign*i*j % 3] for j in range(3)] for i in range(3)])


def diagonal(mats):
    return np.block([[mats[i] if i==j else zero for j in range(3)] for i in range(3)])


F, Fi = fourier(1), fourier(-1)  # each carries an implicit 1/sqrt(3)
gates = {'F':F, 'f':Fi, 'L':permutation([1,0,2]), 'K':permutation([0,2,1]),
         'X':permutation([1,2,0]), 'Q':diagonal([I,I,W]), 'q':diagonal([I,I,W2]),
         'R':diagonal([I,I,-I])}
inverse = {'F':'f','f':'F','K':'K','L':'L','X':'XX','Q':'q','q':'Q','R':'R'}


def compile_word(word):
    m = identity
    for symbol in word:
        m = gates[symbol] @ m
    return m, sum(ch in 'Ff' for ch in word)


def undo(word):
    return ''.join(inverse[s] for s in reversed(word))


def check_native_gates():
    assert np.array_equal(Fi @ F,3*identity)
    assert np.array_equal(W2+W+I,zero)
    # Prepare Fi|1> on a private ancilla. Its cyclic increment kicks back w.
    flag = Fi[:,2]
    assert np.array_equal(gates['X'] @ flag,np.kron(np.eye(3,dtype=object),W) @ flag)
    # R is synthesized without a minus-sign gain. Control D,D^-1 on data=2;
    # a classical modular increment on the flag implements their phases.
    # With inactive data each Fi F cancels. The active block squared is -swap,
    # so a final controlled swap returns the work qutrit in both branches.
    d = diagonal([I,W,W])
    di = diagonal([I,W2,W2])
    block = Fi @ di @ F @ d
    assert np.array_equal(block @ block,-9*gates['K'])
    assert np.array_equal(gates['K'] @ gates['K'],identity)


def apply(state, matrix, wire):
    moved = np.moveaxis(state,wire,-2)
    result = moved.reshape(-1,6) @ matrix.T
    return np.moveaxis(result.reshape(moved.shape),-2,wire)


def encoded_cnot(state, control, target):
    result = np.zeros_like(state)
    for src in product(range(3),repeat=4):
        dst = list(src)
        if src[control]==1 and src[target]<2:
            dst[target] = 1-src[target]
        result[tuple(dst)] = state[src]
    return result


def score_words(words, real_source=False):
    forward,source_factors = compile_word(words[1])
    if real_source:
        assert source_factors == 18
        assert list(forward[:,0]) == [13870,0,13870,0,-1633,0]
    state = np.zeros((3,3,3,3,2),dtype=object)
    state[0,0,0,0,0] = 1
    for control,target in ((0,1),(2,3)):
        state = encoded_cnot(apply(state,forward,control),control,target)
    inverse_gates = [compile_word(undo(w)) for w in words]
    bob,nb = inverse_gates[1]
    state = apply(encoded_cnot(state,1,2),bob,1)
    coefficients = ((1,1,1,1,0,0),(1,-1,0,0,1,1),(0,0,1,-1,1,-1))
    score = Fraction()
    for x,(alice,na) in enumerate(inverse_gates[:3]):
        for z,(charlie,nc) in enumerate(inverse_gates[3:]):
            final = apply(apply(state,alice,0),charlie,3)
            a,b = final[...,0],final[...,1]
            mass = a*a - a*b + b*b
            denominator = 3**(2*source_factors+nb+na+nc)
            assert mass.sum() == denominator
            for idx in np.ndindex(mass.shape):
                a,b1,b2,c = [1 if level==0 else -1 for level in idx]
                sign = [b2,b1,-b1*b2][x]
                score += Fraction(coefficients[x][z]*a*c*sign*mass[idx],denominator)
    print('18 settings, 81 terminal states each. T =',score,'~',float(score))
    return score


def main():
    check_native_gates()
    words = json.loads(Path(__file__).with_name('third_root_words.json').read_text())
    assert score_words(words) == Fraction(2271222909070,282429536481)
    words[1] = 'XX' + 'fXXRXFR'*9
    assert score_words(words, real_source=True) == Fraction(
        14898172626350356736123359663450678346,1824800363140073127359051977856583921)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Use Python with assertions enabled.')
    main()
