"""Fixed-seed search for violations of positive_side.md. Requires NumPy."""
import numpy as np

rng = np.random.default_rng(688410)
def stress(count=12000):
    # Include all temporal modes by taking the largest eigenvalue. Each
    # row of each arm carries one label, with random signs and amplitudes.
    tested = switches = 0
    least = float('inf')
    for _ in range(count):
        n,k = int(rng.integers(2,11)),int(rng.integers(1,5))
        a,b = np.zeros((2,n,k))
        i,j = rng.integers(k,size=(2,n))
        a[np.arange(n),i] = rng.normal(size=n)
        b[np.arange(n),j] = rng.normal(size=n)
        a /= np.linalg.norm(a)
        b /= np.linalg.norm(b)
        if (a*b).sum()>0:
            b *= -1
        r = -(a*b).sum()
        d = 1-2*r
        if not 1e-7<d<1-1e-7:
            continue
        if abs(np.square(a+b).sum()-1-d)>1e-12:
            raise ArithmeticError('normalization')
        score = np.linalg.eigvalsh(a@a.T+b@b.T)[-1]
        gap = (2-r-score)*(2+d**.5)**2/(r*d)
        if not gap >= 1-1e-7:
            raise ArithmeticError((a,b,score,d))
        least=min(least,gap)
        tested+=1
        switches+=int(len(set(i))>1 or len(set(j))>1)
    if switches<2000:
        raise ArithmeticError('too few switching cases')
    print('eligible',tested,'switching',switches,'smallest actual to proved slack ratio',round(least,5))
if __name__=='__main__':
    stress()
