"""Numerical cross-check of the reduced linear focusing spectrum.

Run with NumPy and SciPy. The coefficient rows implement the supplied ground.py
at the parameter values in the rendezvous. Only scalar v in [0.1,0.45] is used.
"""
import numpy as np
from scipy.linalg import eigvalsh, qr
from scipy.special import roots_legendre


def weighted_rows(n, points):
    eps = 0.1
    length = 1-eps
    c = 4*np.pi/(eps**2*10_000)
    node, weight = roots_legendre(points)
    x = (0.55+0.35*node)[:, None]
    volume = (1+eps-x)/2
    modes = np.arange(1,n+1)
    k = np.pi*modes/length
    cosine, sine = np.cos(x*k), np.sin(x*k)
    q = eps*k*sine+cosine-(eps*((-1.)**modes+cosine)-sine/k)/(2*volume)
    p = -2*eps*c*cosine/length-(2*eps*c*sine/(length*k))/(2*volume)
    return np.hstack((q,p))*np.sqrt(0.35*weight[:,None]/(8*volume))


def ground(n, points):
    matrix = weighted_rows(n,points)
    # B=QR, B.T B=R.T R. The upper triangular factor gives the
    # symplectic spectrum directly, including singular limits.
    r = qr(matrix, mode="r", check_finite=False, overwrite_a=True)[0][:2*n]
    left, right = r[:,:n], r[:,n:]
    spectrum = eigvalsh(1j*(left@right.T-right@left.T), check_finite=False)
    return np.sum(np.abs(spectrum))/2


if __name__ == "__main__":
    for n, rounded in ((32,0.975), (64,3.816), (128,15.122),
                       (256,60.252), (512,240.586)):
        a,b = (ground(n,points) for points in (4*n+100,8*n+200))
        if abs(a-b)>1e-7 or abs(b-rounded)>0.00051:
            raise ValueError((n,a,b))
        print(f"N={n}: {a:.10f}, {b:.10f}, min/N^2={b/n**2:.8g}")
