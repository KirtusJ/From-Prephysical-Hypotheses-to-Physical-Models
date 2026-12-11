"""Compare pooled arm means and original photodiode samples from Zenodo 5497283."""
from pathlib import Path
import sys

import h5py
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from read_waveguide import BITS, PAIRS, SOURCES, contrasts, differences, read_cycles


def required_g(d):
    if not 0 <= d <= 3:
        raise ValueError("Outside the range of three equal-mean arms")
    if d >= 1/3:
        return 1.
    # Invert d=(2-t)^2/(2+t^2) on 1<=t<=2.
    t = (2-np.sqrt(2*d*(3-d)))/(1-d)
    return 3*(2+t**4)/(2+t*t)**2


def matrix_power(c, exponent):
    values, vectors = np.linalg.eigh(c)
    if min(values) <= 0:
        raise ValueError("Expected a positive-definite Gram matrix")
    return (vectors * values**exponent) @ vectors.T


def signed_ensemble(c, singles, observed_open):
    # Signs (+,-,-) convert the earlier BC-CA-AB facet to all-plus.
    orientation = np.array([1.,-1.,-1.])
    canonical = c * np.outer(orientation, orientation)
    gap = -1 - sum(canonical[i,j] for i,j in PAIRS)
    probs = np.array([(1+canonical[i,j]+gap/3)/2 for i,j in PAIRS])
    assert min(probs)>0 and abs(probs.sum()-1) < 1e-13
    A = np.ones((3,3))-2*np.eye(3)
    c0 = (A*probs) @ A.T
    root = matrix_power(c0,.5)
    inv = matrix_power(c0,-.5)
    change = inv @ matrix_power(root @ canonical @ root,.5) @ inv
    signed = (change @ A)*orientation[:,None]
    assert np.max(np.abs((signed*probs) @ signed.T-c)) < 1e-12
    predicted = probs @ ((np.sqrt(singles) @ signed)**2)
    return np.mean((signed**4) @ probs), predicted - observed_open


def audit(path, meta):
    temp, digest, excluded = meta
    raw = read_cycles(path, digest)
    with h5py.File(path) as h:
        signal = np.asarray(h["PD signal"][:,:,0])
        settings = np.asarray(h["shuttercombination"][:,0,0],dtype=int)
    blocks = signal.reshape(len(raw),8,-1)
    order = np.argsort(settings.reshape(-1,8),axis=1)
    arranged = np.take_along_axis(blocks,order[:,:,None],axis=1)
    assert np.allclose(arranged.mean(axis=2), raw)
    net = arranged-arranged[:,0:1,:].mean(axis=2, keepdims=True)
    for name, keep in [("all", np.ones(len(raw),dtype=bool)),
                       ("retained", np.array([i+1 not in excluded for i in range(len(raw))]))]:
        selected = net[keep]
        means = selected.mean(axis=(0,2))
        singles, cross = differences(means)
        cs = contrasts(singles,cross)
        d = 1 + (2/3)*(cs[0]-cs[1]-cs[2])
        g = np.mean((selected[:,BITS,:]**2).mean(axis=(0,2))/singles**2)
        c = cross/np.sqrt(np.outer(singles,singles)) + np.eye(3)
        counterpart, residual = signed_ensemble(c,singles,means[7])
        print(temp,name,len(selected),"d/G needed/frame G/signed G/all-open residual (V)",
              *(f"{x:.12f}" for x in (d,required_g(d),g,counterpart,residual)))


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit("Run without -O, with paths to the 23 and 30 degree HDF5 files")
    for source, info in zip(sys.argv[1:], SOURCES):
        audit(Path(source), info)
