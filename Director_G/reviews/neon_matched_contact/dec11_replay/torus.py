"""Independent finite Z3 gauge calculation, using dual plaquette heights.
Run with NumPy and SciPy. --exact checks the complete 243-column period.
"""
import argparse
from fractions import Fraction
from itertools import product
import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh


def torus(nx, ny):
    sites = nx*ny
    heights = np.array(list(product(range(3), repeat=sites-1)))
    heights = np.column_stack((heights, np.zeros(len(heights), dtype=int)))
    weights = 3**np.arange(sites-2, -1, -1)
    index = lambda h: ((h[:, :-1]-h[:, -1:]) % 3) @ weights
    shifts = []
    for axis in range(sites):
        h = heights.copy()
        h[:, axis] += 1
        shifts.append(index(h))
    # Oriented horizontal edge receives bottom of p(x,y) minus top of p(x,y-1).
    h = heights.reshape(-1, ny, nx)
    ex = h - np.roll(h, 1, axis=1)
    ey = np.roll(h, 1, axis=2) - h
    def electric(wx=0, wy=0):
        x, y = ex.copy(), ey.copy()
        x[:, 0, :] += wx
        y[:, :, 0] += wy
        return np.count_nonzero(x % 3, axis=(1, 2)) + np.count_nonzero(y % 3, axis=(1, 2))
    return shifts, electric


def hamiltonian(nx, ny, couplings):
    shifts, electric = torus(nx, ny)
    n = len(shifts[0])
    eye = np.arange(n)
    rows = np.concatenate(shifts)
    cols = np.tile(eye, len(shifts))
    hops = coo_matrix((np.ones(len(rows)), (rows, cols)), shape=(n,n)).tocsr()
    hops += hops.T
    for g2 in couplings:
        H = (g2/2)*diags(electric(), dtype=float) - hops/g2
        energies, states = eigsh(H, k=2, which="SA", tol=1e-12, v0=1+np.sin(np.arange(n)))
        gs = states[:, 0]
        w1 = gs @ gs[shifts[0]]
        w2 = gs @ gs[shifts[0][shifts[1]]]
        gaps = []
        for flux in ((1,0), (0,1)):
            sector = H+(g2/2)*diags(electric(*flux)-electric(), dtype=float)
            gaps.append(eigsh(sector,k=1,which="SA",return_eigenvectors=False,
                              tol=1e-12,v0=1+np.cos(np.arange(n)))[0]-energies[0])
        print(f"{nx}x{ny} g2={g2:g} gap={np.diff(energies)[0]:.8f} "
              f"flux_x={gaps[0]:.8f} flux_y={gaps[1]:.8f} W1={w1:.8f} W2={w2:.8f} "
              f"log ratio={np.log(w2)/np.log(w1):.8f}")


def spectrum(eigenvalues):
    angles = np.sort(np.angle(eigenvalues) % (2*np.pi))
    gaps = np.diff(np.r_[angles, angles[0]+2*np.pi])
    return [(eps, int(np.sum(gaps>eps))) for eps in (1e-9,1e-8,1e-7)]


def floquet():
    shifts, electric = torus(3, 2)
    n = len(shifts[0])
    omega = np.exp(2j*np.pi/3)
    inverse = [np.argsort(p) for p in shifts]
    i0 = shifts[0][0]
    for phi in (2*np.pi/9, np.pi/3):
        W = np.diag(omega**(-electric()))
        for forward, back in zip(shifts,inverse):
            W = W + np.expm1(3j*phi)*(W+W[forward]+W[back])/3
        W *= np.exp(-6j*phi)
        eig = np.linalg.eigvals(W)
        print(f"phi/pi={phi/np.pi:.6f}: circular counts {spectrum(eig)}; "
              f"phase-round count {len(set(np.round(np.angle(eig),6)))}")
        psi = np.eye(n, dtype=complex)[:, i0]
        echo = []
        for t in range(1, 2049):
            psi = W @ psi
            echo.append(abs(psi[i0])**2)
        later = next(((t,p) for t,p in enumerate(echo[24:],25) if p>0.0822), None)
        print("echo ticks 6,12,18:", [round(echo[t-1],10) for t in (6,12,18)],
              "max(1..24):", max(echo[:24]), "first above 0.0822 after 24:", later)
        print("max(25..2048):", max(echo[24:]), "at tick", 25+int(np.argmax(echo[24:])))
        yield spectrum(eig), echo


def exact_period():
    # Numerators in Z[ω], with one common denominator. Multiplication by
    # (ω−1) maps (a,b) to (−a−b,a−2b). Projector (I+X+X²)/3.
    shifts, electric = torus(3, 2)
    inverse = [np.argsort(p) for p in shifts]
    n = len(shifts[0])
    eye = np.eye(n,dtype=int).astype(object)
    energy = electric()[:,None] % 3
    a, b, denominator = eye.copy(), np.zeros_like(eye), 1
    i0 = shifts[0][0]
    returns = []
    traces = [(Fraction(n), Fraction(0))]
    for t in range(1,19):
        a,b = (np.where(energy==0,a,np.where(energy==1,b-a,-b)),
               np.where(energy==0,b,np.where(energy==1,-a,a-b)))
        for forward, back in zip(shifts, inverse):
            x,y = a+a[forward]+a[back], b+b[forward]+b[back]
            a,b=3*a-x-y,3*b+x-2*y
            denominator *= 3
        # Six e^(−i 2π/9) phases contribute one ω.
        a,b=-b,a-b
        traces.append((Fraction(a.trace(),denominator), Fraction(b.trace(),denominator)))
        if np.array_equal(a,denominator*eye) and not b.any():
            returns.append(t)
        if t in (6,12,18):
            x,y=a[i0,i0],b[i0,i0]
            probability = Fraction(x*x-x*y+y*y,denominator**2)
            assert probability == (1 if t==18 else Fraction(1,3))
            print("exact echo",t,probability)
    assert returns==[18], returns
    print("Exact full-operator first identity on the zero-winding sector:", returns[0])
    # Fourier-project the exact traces with z = exp(2 pi i/18), omega = z^6.
    import sympy as sp
    z = sp.Symbol("z")
    modulus = sp.cyclotomic_poly(18,z)
    multiplicities = []
    for k in range(18):
        total = sum((x+y*z**6)*z**((-k*t)%18) for t,(x,y) in enumerate(traces[:18]))
        count = sp.rem(total,modulus,z)/18
        assert count.is_Integer and count >= 0
        multiplicities.append(int(count))
    assert sum(multiplicities)==243 and sum(m>0 for m in multiplicities)==12
    print("Exact multiplicities in order exp(2 pi i k/18):",multiplicities)


def exact_nonclifford_echo():
    shifts, electric = torus(3,2)
    back = [np.argsort(p) for p in shifts]
    idx = shifts[0][0]
    a = np.zeros(243,dtype=object)
    a[idx] = 1
    b,d = np.zeros_like(a),1
    en = electric()%3
    above = []
    for tick in range(1,49):
        a,b = (np.where(en==0,a,np.where(en==1,b-a,-b)),
               np.where(en==0,b,np.where(en==1,-a,a-b)))
        for p,inv in zip(shifts,back):
            a,b = a-2*(a[p]+a[inv]), b-2*(b[p]+b[inv])
            d *= 3
        x,y = a[idx], b[idx]
        prob = Fraction(x*x-x*y+y*y,d*d)
        if prob > Fraction(822,10000):
            above.append(tick)
    assert above==[48]
    print("Exact first non-Clifford return above 0.0822:", above[0], float(prob))


def pauli_test():
    # In dual Fourier coordinates, b6 = -sum(b1..b5). Shifting the first
    # coordinate changes two independent loop arguments with opposite signs.
    y = np.indices((3,)*5)
    six = np.concatenate((y, (-y.sum(axis=0)%3)[None,...]))
    for relative, numerator in ((np.exp(2j*np.pi/3),[81]), (-1,[1]+[4]*4+[16]*4)):
        phase = relative**np.count_nonzero(six==0, axis=0)
        derivative = np.roll(phase,-1,axis=0)*phase.conj()
        weights = abs(np.fft.fftn(derivative)/243)**2
        weights = np.sort(weights[weights>1e-10])
        assert np.allclose(weights,np.array(numerator)/81,rtol=0,atol=1e-13)
        print("Magnetic conjugation of a dual shift: squared Pauli coefficients x81", numerator)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exact",action="store_true")
    args=parser.parse_args()
    hamiltonian(2,2,(1.,3.))
    hamiltonian(3,2,(.4,1.,1.6,1.8,3.,4.5))
    hamiltonian(3,3,(.4,4.5))
    results=list(floquet())
    pauli_test()
    if args.exact:
        exact_period()
        exact_nonclifford_echo()
