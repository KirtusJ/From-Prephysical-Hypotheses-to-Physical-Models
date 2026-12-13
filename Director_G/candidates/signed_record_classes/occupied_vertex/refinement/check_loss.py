"""Independent LP over ternary response words. Each schedule must attain its own target."""
from itertools import product
from math import cos, pi
import numpy as np
from scipy.optimize import linprog


def test(n):
    f = (1-cos(pi/n))/2
    edges = [(i,i+1) for i in range(n)] + [(0,n)]
    # Global sign symmetry lets us omit reflected copies.
    words = [w for w in product((0,1,-1),repeat=n+1) if next((v for v in w if v),1)==1]
    y = np.array([[bool(w[i] and w[j]) for w in words] for i,j in edges],dtype=int)
    errors = np.array([[w[i]*w[j]==(1 if (i,j)==(0,n) else -1) for w in words]
                       for i,j in edges],dtype=int)
    assert np.min(2*errors.sum(axis=0)+len(edges)-y.sum(axis=0))>=2
    targets = np.array([f]*n+[0])
    eq = np.vstack([np.ones(len(words)),errors-targets[:,None]*y])
    result = linprog([0]*len(words)+[-1], A_eq=np.column_stack([eq,np.zeros(n+2)]),
                     b_eq=[1]+[0]*(n+1), A_ub=np.column_stack([-y,np.ones(n+1)]),
                     b_ub=np.zeros(n+1),bounds=(0,1))
    expected = (n-1)/(n+1-2*n*f)
    assert result.success and abs(-result.fun-expected)<1e-8
    print(n, expected, n/(n+1-n*f), (n-1)/(n*(1-f)))


if __name__=="__main__":
    for n in range(2,7):
        test(n)
