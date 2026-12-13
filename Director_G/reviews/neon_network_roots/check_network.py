"""Exact five-qubit reproduction of the two-tick analyzer and Renou score."""
from collections import deque
from itertools import product
from math import sqrt

from sympy import I, Matrix, Rational, diag, eye, kronecker_product as kron, zeros


def require(condition, description):
    if not condition:
        raise ValueError(description)


def norm2(column):
    return (column.H * column)[0].expand()


def conjugate_read(gate, observable):
    return (gate.H * observable * gate).applyfunc(lambda q: q.expand())


def clifford_frames(axes):
    """Keep unnormalized Gaussian integer matrices and their squared scale."""
    queue = deque([(eye(2), 1, '')])
    frames = {}
    while queue:
        gate, scale, word = queue.popleft()
        action = tuple(tuple(conjugate_read(gate, a)/scale) for a in axes)
        if action in frames:
            continue
        frames[action] = (gate, scale, word)
        for next_gate, factor, name in [(H, 2, 'H'), (S, 1, 'S')]:
            queue.append(((next_gate * gate).applyfunc(lambda q: q.expand()),
                          scale*factor, word+name))
    require(len(frames) == 24, 'Clifford action order')
    return list(frames.values())


H = Matrix([[1, 1], [1, -1]])
S = diag(1, I)
X = Matrix([[0, 1], [1, 0]])
Y = Matrix([[0, -I], [I, 0]])
Z = diag(1, -1)
axes = [Z, X, Y]  # Alice and scoring order
cnot = Matrix([[1,0,0,0], [0,1,0,0], [0,0,0,1], [0,0,1,0]])
A = Matrix([[1,1,1,0],[1,-1,0,1],[1,0,-1,-1],[0,1,-1,1]])
B = A * diag(1, I, -I, -1)
settings = [(j,k,s) for j,k in [(0,1),(0,2),(1,2)] for s in (1,-1)]


def local_check():
    zero = zeros(4)
    clock = Matrix.vstack(Matrix.hstack(zero,zero,A), Matrix.hstack(A,zero,zero),
                          Matrix.hstack(zero,B,zero))
    require(clock.H*clock == clock*clock.H == 3*eye(12), 'clock unitarity')
    for row in list(clock.tolist()) + list(clock.T.tolist()):
        require(sum(z != 0 for z in row) == 3 and set(row) <= {0,1,-1,I,-I},
                'support degree and gain alphabet')
    two_ticks = (clock**2)[8:12,0:4]
    require(two_ticks == B*A, 'clock winding')
    embedding = eye(4)[:,[0,2]]
    read = conjugate_read(two_ticks*embedding,kron(Z,eye(2)))/9
    require(read == (2*X-2*Y-Z)/3 and read**2 == eye(2), 'compressed read')
    return two_ticks, read


def network_check():
    two_ticks, read = local_check()
    frames = clifford_frames(axes)
    bell = cnot*kron(H,eye(2))
    source = kron(bell[:,0],bell[:,0],Matrix([1,0]))
    require(norm2(source) == 4, 'two separate Bell preparations')
    alice = [next((g,n) for g,n,_ in frames if conjugate_read(g,Z)==a*n) for a in axes]
    charlie = []
    for j,k,sign in settings:
        for gate,n,word in frames:
            effective = conjugate_read(gate,read)/n
            v = [((a*effective).trace()/2).expand() for a in axes]
            if v[j] == Rational(2,3) and v[k] == sign*Rational(2,3):
                charlie.append((two_ticks*kron(gate,eye(2)),9*n,v,word))
                break
    require(len(charlie)==6, 'all six analyzer settings')
    contributions = [0]*4
    entries = 0
    for x,(ga,na) in enumerate(alice):
        for (j,k,s),(gc,nc,v,word) in zip(settings,charlie):
            state = kron(ga,bell.H,gc)*source
            scale = 4*na*2*nc
            require(norm2(state)==scale, 'normalization')
            for a,b1,b2,c in product(range(2),repeat=4):
                bell_sign = [(-1)**b2,(-1)**b1,-(-1)**(b1+b2)][x]
                idx = 2*((a<<3)+(b1<<2)+(b2<<1)+c)
                prob = norm2(state[idx:idx+2,:])/scale
                expected = (1+(-1)**(a+c)*bell_sign*v[x])/16
                require(prob == expected, 'five-qubit probability versus Bell identity')
                coef = int(x==j) + s*int(x==k)
                contributions[2*b1+b2] += coef*bell_sign*(-1)**(a+c)*prob
                entries += 1
    require(entries==288 and contributions == [2]*4, 'unconditional network score')
    print('Charlie chronological Clifford words:', [row[-1] or 'I' for row in charlie])
    print('Probability entries:', entries, 'Bell contributions:', contributions,
          'score:', sum(contributions))
    print('Equal isotropic link visibility exceeding the published SDP value:',
          sqrt(7.6605/8), 'and for the ideal bisectors:', sqrt(7.6605/(6*sqrt(2))))


if __name__ == '__main__':
    network_check()
