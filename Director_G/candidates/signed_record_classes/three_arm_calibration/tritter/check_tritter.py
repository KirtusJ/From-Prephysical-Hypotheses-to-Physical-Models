"""Three-photon occupation check. NumPy and SciPy; no fitted parameters."""
from itertools import permutations, product
from math import sqrt

import numpy as np
from scipy.linalg import eigvalsh


strings = list(product(range(3), repeat=3))
occupations = [tuple(s.count(j) for j in range(3)) for s in strings]
event = np.array([sum(s) % 3 == 0 for s in strings])
valid = (1, 1, 1)
parts = [(0,1,2),(0,0,1),(0,1,0),(0,1,1),(0,0,0)]


def matrices(u):
    v = np.kron(np.kron(u,u),u)
    return v[event].conj().T @ v[event], v.conj().T @ v


def bounds(u):
    hit, total = matrices(u)
    idx = [i for i,n in enumerate(occupations) if n == valid]
    def restricted(matrix, index):
        return matrix[np.ix_(index,index)]
    good = []
    for labels in parts:
        seq = [tuple(labels[q] for q in strings[i]) for i in idx]
        rho = np.array([[x == y for y in seq] for x in seq])/6
        def weight(op):
            return np.trace(restricted(op,idx) @ rho).real
        good.append(weight(hit)/weight(total))
    wrong = {}
    for n in sorted(set(occupations)-{valid}):
        block = [i for i,m in enumerate(occupations) if m == n]
        wrong[n] = eigvalsh(restricted(hit,block), restricted(total,block))[0]
    return good, wrong


def check_ideal():
    w = np.exp(2j*np.pi/3)
    f = w**np.outer(range(3),range(3))/sqrt(3)
    hit, _ = matrices(f)
    shift = np.roll(np.eye(3),1,axis=0)
    cycle = np.kron(np.kron(shift,shift),shift)
    assert np.allclose(hit, (np.eye(27)+cycle+cycle.T)/3)
    good, wrong = bounds(f)
    assert np.allclose(good,[1/3]*4+[1])
    assert np.allclose(list(wrong.values()),1/3)
    # Real trine: internal state on each input, all pair HOM overlaps 1/4.
    vectors = np.array([[1,0],[-.5,sqrt(3)/2],[-.5,-sqrt(3)/2]])
    gram = vectors @ vectors.T
    triad = gram[0,1]*gram[1,2]*gram[2,0]
    assert np.isclose((1+2*triad)/3,.25)
    # Fixed coherent superposition of otherwise excluded wrong occupations.
    coherent = np.zeros(27,complex)
    coherent[[0,13,26]] = np.array([1,w,w*w])/sqrt(3)
    assert abs(coherent.conj() @ hit @ coherent)<1e-13

    # Full Bose input with explicit internal qubit amplitudes, measured after
    # the Fourier transform. Sum over the internal degrees at the output.
    bloch = np.array([[1,1,1],[1,-1,-1],[-1,1,-1]])/sqrt(3)
    internal = []
    for x,y,z in bloch:
        first = sqrt((1+z)/2)
        internal.append(np.array([first,(x+1j*y)/(2*first)]))
    plane = np.kron(np.kron(f,f),f)
    orbit = [sum(s) % 3 == 1 for s in strings]
    predicted = []
    for route in permutations(range(3)):
        psi = np.zeros((27,8),complex)
        for ordering in permutations(range(3)):
            a,b,c = (internal[route[j]] for j in ordering)
            psi[strings.index(ordering)] = np.kron(np.kron(a,b),c)/sqrt(6)
        output = plane @ psi
        assert np.isclose(np.linalg.norm(output),1)
        predicted.append(np.linalg.norm(output[orbit])**2)
    assert np.allclose(sorted(predicted),[2/9]*3+[4/9]*3)
    assert np.allclose(np.array(predicted)[[0,3,4]],predicted[0])


def calibrated():
    mod = np.array([[.5998,.5563,.575],[.5471,.5906,.593],[.584,.585,.563]])
    phase = np.array([[0,0,0],[0,2.135,-2.106],[0,-2.081,2.158]])
    dm = np.array([[.0009,.0009,.001],[.0008,.0009,.001],[.001,.001,.001]])
    dp = .004*(phase != 0)
    u = mod*np.exp(1j*phase)
    sv = np.linalg.svd(u,compute_uv=False)
    for name,matrix in [('published',u),('transposed',u.T)]:
        good, wrong = bounds(matrix)
        bottom = min(min(good),min(wrong.values()))
        print(name, '111 classes:',np.round(good,8),'other occupations minimum:',
              round(min(wrong.values()),8),'enlarged minimum:',round(bottom,8))
        # A deterministic perturbation box, with no assumed confidence coverage.
        for s in (1,2):
            e = np.linalg.norm(s*dm + 2*mod*np.sin(s*dp/2))
            k = e*(3*sv[0]**2+3*sv[0]*e+e**2)/sv[-1]**3
            lower = max(0,sqrt(bottom)*sqrt(1-k*k)-k*sqrt(1-bottom))**2
            print('box x',s,'amplitude ratio',round(k,8),'event floor',round(lower,8))
        print('central floor, fraction at zero event to reach .265:',
              1-.265/bottom,'event/complement acceptance ratio:',
              .265*(1-bottom)/(.735*bottom))
    for vals in [(.769,.808,.463),(.264,.277,.315)]:
        lo=max(0,(sum(vals)-1)/2); hi=min(vals)
        print('pair data',vals,'feasible all-identical probability interval',lo,hi)
    print('S6 event probability:',1-.889+.154)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Use Python with assertions enabled.')
    check_ideal()
    calibrated()
