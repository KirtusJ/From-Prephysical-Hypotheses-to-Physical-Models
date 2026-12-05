"""Separate finite-matrix construction for the published Stepped Line packet contract."""
from math import comb
import json
from pathlib import Path
import sys

import numpy as np
from scipy.sparse import coo_matrix


COIN = np.array([[1,1],[1,-1]])/np.sqrt(2)


def band_spinor(k):
    symbol = np.diag([np.exp(-1j*k),np.exp(1j*k)]) @ COIN
    vals, vectors = np.linalg.eig(symbol)
    # The two Hadamard branches lie in disjoint right and left half planes.
    return vectors[:,np.argmax(vals.real)]


def audit(n, curved, size, cutoff, gain_sign=-1, return_laws=False):
    x = np.arange(-size//2,size//2)
    q = x/n
    k = 2*np.pi*np.arange(-size//2,size//2)/size
    basis = np.exp(1j*np.outer(x,k))/np.sqrt(size)
    band = np.array([band_spinor(p) for p in k])
    seed = np.exp(-x*x/(2*n)+0.3j*x)
    fourier = (basis.conj().T @ seed)*band[:,0].conj()
    psi = basis @ (fourier[:,None]*band)
    psi[abs(x)>cutoff] = 0
    psi /= np.linalg.norm(psi)
    init = np.sum(abs(psi)**2,axis=1)
    kernel = np.zeros(2*n+1)
    kernel[::2] = [comb(n,i)/2**n for i in range(n+1)]
    count = np.convolve(init,kernel,mode="same")
    # Open boundaries; amplitude leaving the box is discarded and audited.
    rows,cols,entries=[],[],[]
    for j,position in enumerate(q):
        phase = np.exp(gain_sign*1j*(position+curved*(1-np.cos(position))))
        for out,step in ((0,1),(1,-1)):
            if 0<=j+step<size:
                for incoming in (0,1):
                    rows.append(2*(j+step)+out)
                    cols.append(2*j+incoming)
                    entries.append(phase*COIN[out,incoming])
    walk = coo_matrix((entries,(rows,cols)),shape=(2*size,2*size)).tocsr()
    wave = psi.reshape(-1)
    ray, momentum = 0., 0.3
    for _ in range(n):
        wave = walk @ wave
        momentum -= (1+curved*np.sin(ray))/n
        spin = band_spinor(momentum)
        ray += (abs(spin[0])**2-abs(spin[1])**2)/n
    wave = wave.reshape(size,2)
    square = np.sum(abs(wave)**2,axis=1)
    f = basis.conj().T @ wave
    # Orthogonal spinor overlaps give negative-band population directly.
    outside = np.sum(abs(-band[:,1]*f[:,0]+band[:,0]*f[:,1])**2)
    if max(abs(square.sum()-1),abs(count.sum()-1))>1e-11:
        raise ArithmeticError("open-boundary mass error")
    if return_laws:
        return square,count
    return dict(ray=ray,square_mean=q@square,count_mean=q@count,
                square_rms=np.sqrt(square@(q-ray)**2),count_rms=np.sqrt(count@(q-ray)**2),
                tv=np.sum(abs(count-square))/2,final_band_leakage=outside)


if __name__ == "__main__":
    data=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    for row in data["packets"]:
        for key,curvature in (("linear",0.),("curved",.25)):
            ref=row[key]
            measured=audit(ref["steps"],curvature,ref["grid"],ref["cutoff"])
            errors={k:abs(val-ref[k]) for k,val in measured.items()}
            if max(errors.values())>1e-11:
                raise ArithmeticError(errors)
            print(ref["steps"],key,"max abs deviation",max(errors.values()))
    ref=data["packets"][-1]["curved"]
    reversed_gain=audit(ref["steps"],.25,ref["grid"],ref["cutoff"],gain_sign=1)
    mismatch=abs(reversed_gain["square_mean"]-ref["square_mean"])
    if mismatch<1e-3:
        raise ArithmeticError("gain-sign mutation escaped detection")
    print("gain-sign control, absolute terminal mean discrepancy",mismatch)
