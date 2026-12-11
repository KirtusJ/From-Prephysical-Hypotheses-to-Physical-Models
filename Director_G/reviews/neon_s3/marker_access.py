"""Verify two equal-channel taggers and the six-label pure extremal examples."""
from itertools import permutations
import numpy as np


def purified_clock_tags():
    omega = np.exp(2j*np.pi/3)
    # Row j is the pure state of marker plus purifier after tagging branch j.
    tags = np.array([(np.diag([omega if k==j else 1 for k in range(3)])/np.sqrt(3)).ravel()
                     for j in range(3)])
    np.testing.assert_allclose(tags.conj() @ tags.T,np.eye(3),atol=1e-14)
    for t in tags.reshape(3,3,3):
        np.testing.assert_allclose(t@t.conj().T,np.eye(3)/3,atol=1e-14)
    for p in permutations(range(3)):
        frame = np.eye(3)[:,list(p)]
        np.testing.assert_allclose(tags @ np.kron(frame,frame).T,tags[list(p)],atol=1e-14)
    print("Same complete dephasing channel as orthogonal copy; accessible marker I/3.")


def check_pure_examples():
    n = 6
    u = np.ones(n)/np.sqrt(n)
    signs = np.array([1,1,1,-1,-1,-1])/np.sqrt(n)
    for f in (0.,1/6,.37,.5,1.):
        common = np.outer(u,u)
        hi = np.sqrt(n*f)*common+np.sqrt(n*(1-f)/(n-1))*(np.eye(n)-common)
        lo = np.sqrt(n*f)*common+np.sqrt(n*(1-f))*np.outer(signs,signs)
        for tags,spread in ((lo,1),(hi,n-1)):
            gram = tags @ tags.T
            np.testing.assert_allclose(np.diag(gram),np.ones(n))
            np.testing.assert_allclose(u@gram@u/n,f,atol=1e-14)
            sr = np.linalg.svd(tags,compute_uv=False).sum()/n
            expected = (np.sqrt(f)+np.sqrt(spread*(1-f)))**2/n
            np.testing.assert_allclose(sr**2,expected)
            if abs(f-1/n)<1e-13:
                purity = np.trace(gram @ gram)/n**2
                print("At return 1/6:", "guess", round(expected,8),
                      "two-tag antisymmetric probability",round((1-purity)/2,8))


if __name__=="__main__":
    purified_clock_tags()
    check_pure_examples()
