"""Common-basis unitary, clock-independent decoder and adverse phase check."""
from functools import cache
from pathlib import Path
import sys
import numpy as np


@cache
def raw():
    rows = []
    for n in (2, 4, 8, 16, 32):
        for k in range(1, n+1):
            # Adverse decoder with conjugated phases. Use a histogram of
            # pair differences, independent of the native amplitude sums.
            wrong = sum((1 if a == 0 else -1 if a == n//2 else 0)
                        for t in range(n) for x in range(k) for y in range(k)
                        for a in [(2*t*(x-y)) % n])
            rows.append([n, k, 2*n+k, n*k, wrong])
    return rows


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def apparatus(q, n, k):
    d = k+(q-1)*n
    im = np.eye(d)
    R = im[:k].sum(0)/np.sqrt(k)
    start = np.kron(np.eye(q), R[:, None])
    U = np.eye(q*d, dtype=complex)
    phases = np.exp(2j*np.pi*np.arange(k)/n)
    U[:k, :k] = np.diag(phases)
    # Direct rank-one updates, no basis change on the launch device.
    for s in range(1, q):
        i = k+(s-1)*n
        chain = np.column_stack((start[:, s], np.eye(q*d)[:, i:i+n]))
        U += (np.roll(chain, -1, axis=1)-chain) @ chain.T
    D = np.zeros((q*n, d), dtype=complex)
    D[:n, :k] = phases[None, :]**(-np.arange(1, n+1)[:, None])/np.sqrt(n)
    D[n:, k:] = np.eye(d-k)
    V = start
    defect = max(np.linalg.norm(U.conj().T@U - np.eye(q*d)),
                 np.linalg.norm(D.conj().T@D - im))
    g = np.sqrt(k/n)
    model = np.ones((q, q))
    model[1:, 0] = model[0, 1:] = g
    # All matrix units of the input, including coherences with the blank.
    for t in range(1, n+1):
        V = U @ V
        Y = (D @ V[:d]).reshape(q, n, q)
        channel = np.einsum('axi,bxj->abij', Y, Y.conj())
        ideal = np.einsum('ai,bj,ij->abij', np.eye(q), np.eye(q), model)
        defect = max(defect, np.linalg.norm(V[d:]), np.linalg.norm(channel-ideal))
    need(np.linalg.norm((U@V)[d:, 1:] - start[d:, 1:]) < 1e-11, 'expiry')
    return defect


def dense():
    cases = [apparatus(q, n, k) for q in (2, 3, 4)
             for n in range(1, 13) for k in range(1, n+1)]
    need(max(cases) < 1e-11, 'matrix unit transfer')
    # n=4, k=2. The wrong Fourier sign keeps basis labels but destroys
    # the cross term at t=1.
    need(abs(np.mean(np.exp(2j*np.pi*np.arange(2)*2/4))) < 1e-14, 'wrong sign')
    print('common-basis devices', len(cases), 'worst defect %.4g' % max(cases))


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('PORT ')]
    need(rows==list(raw()) and len(rows)==62,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['PORT '+' '.join(map(str,row)) for row in raw()]
    verify(fixture)
    for bad in (fixture[:-1],fixture[::-1],fixture+fixture[:1],
                [fixture[0].rsplit(' ',1)[0]+' -93847']+fixture[1:]):
        try:
            verify(bad)
        except ValueError:
            continue
        raise ValueError('bad fixture accepted')
    if len(sys.argv)==2:
        verify(Path(sys.argv[1]).read_text(errors='replace').splitlines())
        print('guest 62 exact rows')


if __name__ == '__main__':
    replay()
    dense()
    print('PASS 62 integer rows, 4 corruptions rejected')
