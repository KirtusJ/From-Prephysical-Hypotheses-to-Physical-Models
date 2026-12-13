"""Direct sector-Fourier checks for finite charge readers."""
from itertools import product
from math import comb, cos, pi, sqrt
import numpy as np

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def binomial(n,k):
    return comb(n,k) if 0 <= k <= n else 0


def linked_gates(m):
    size = 2**m
    word = np.arange(size)
    signal_charge = np.array([z.bit_count() for z in range(size)])
    partner = m-signal_charge
    amplitudes = np.eye(size, dtype=np.int64)
    for j in range(m):
        step = np.zeros_like(amplitudes)
        for z in range(size):
            left = z & ~(1 << j)
            right = left | (1 << j)
            assert signal_charge[left]+partner[left] == signal_charge[right]+partner[right] == m
            step[left,z] = 1
            step[right,z] = 1 if z == left else -1
        assert np.array_equal(step.T@step,2*np.eye(size))
        amplitudes = step@amplitudes
    assert np.array_equal(amplitudes.T@amplitudes,size*np.eye(size))
    # Prepare on a sharp vertex, write local signs, then read by the inverse.
    for s in range(size):
        signed = amplitudes[:,0]*np.array([(-1)**((s&z).bit_count()) for z in word.tolist()])
        assert np.array_equal(amplitudes.T@signed,size*(word==s))


def check(m,N):
    size = 2**m
    signs = np.array([[(-1)**((s & z).bit_count()) for z in range(size)] for s in range(size)])
    weights = np.array([z.bit_count() for z in range(size)])
    kernel = np.array([[binomial(2*m,m+i-j) for j in range(N+1)] for i in range(N+1)])
    gram = np.zeros_like(kernel)
    for q in range(m+N+1):
        row = [binomial(m,q-i) for i in range(N+1)]
        gram += np.outer(row,row)
    assert np.array_equal(gram,kernel)
    eig, vectors = np.linalg.eigh(kernel/size**2)
    ref = np.abs(vectors[:,-1])
    correct_word, correct_ghz = np.zeros(size),np.zeros(2)
    for q in range(m+N+1):
        active = np.flatnonzero((q-weights >= 0) & (q-weights <= N))
        read = signs[:,active]
        assert np.array_equal(read.T@read,size*np.eye(len(active)))
        amplitudes = ref[q-weights[active]]
        transitions = (read*amplitudes)@read.T/size
        correct_word += np.diag(transitions)**2
        for s in (0,1):
            ghz = ((active==0).astype(int) + (-1)**s*(active==size-1))*amplitudes/sqrt(2)
            rates = (read@ghz)**2/size
            correct_ghz[s] += rates[weights%2==s].sum()
    assert np.max(abs(correct_word-eig[-1])) < 2e-13
    overlap = sum(ref[n]*ref[n+m] for n in range(N-m+1))
    assert np.max(abs(correct_ghz-(1+overlap)/2)) < 2e-13
    shift = np.zeros_like(kernel)
    for n in range(N-m+1):
        shift[n,n+m] = shift[n+m,n] = 1
    assert abs(np.linalg.eigvalsh(shift/2)[-1]-cos(pi/(N//m+2))) < 2e-13
    assert np.array_equal(signs@signs.T,size*np.eye(size))
    assert (weights[:,None]==weights[None,:]).sum() == comb(2*m,m)


if __name__ == '__main__':
    for m,N in product(range(1,6),range(7)):
        check(m,N)
    for m in range(1,7):
        linked_gates(m)
    assert cos(pi/(2*257))**512 > 0.99048
    assert (1+cos(pi/7))/2 < .96 < (1+cos(pi/8))/2
    print("35 parameter pairs, charge-resolved reads, linked encodings and exchange controls")
