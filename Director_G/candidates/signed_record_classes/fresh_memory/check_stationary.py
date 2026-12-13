"""Native stationary coherent memory that passes every fresh plus/X sign calibration."""
from fractions import Fraction as F
from itertools import product
from check_native import compile_matrix, native


def paley(i,j):
    if i==j:
        return 0
    if i==7 or j==7:
        return 1 if i==7 else -1
    return 1 if (i-j)%7 in (1,2,4) else -1


def matvec(matrix,col):
    return tuple(sum(a*b for a,b in zip(row,col)) for row in matrix)


def rotations():
    J=[[paley(i,j) for j in range(8)] for i in range(8)]
    for i,j in product(range(8),repeat=2):
        assert J[i][j]==-J[j][i]
        assert sum(J[i][k]*J[k][j] for k in range(8))==-7*(i==j)
    return tuple([[F(3*(i==j)+s*J[i][j],4) for j in range(8)] for i in range(8)] for s in (1,-1))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def check_rival():
    plus,minus=rotations()
    block=[[0 if (i//8)!=(j//8) else (plus,minus)[i//8][i%8][j%8] for j in range(16)] for i in range(16)]
    gates=compile_matrix(block)
    for j in range(16):
        z=[int(i==j) for i in range(16)]
        for gate in gates:
            z=native(z,gate)
        assert z==[row[j] for row in block]
    start=(1,0,0,0,0,0,0,0)
    states={0:start}
    for t in range(1,9):
        fresh={}
        for w,memory in states.items():
            a,b=matvec(plus,memory),matvec(minus,memory)
            fresh[w]=tuple((x+y)/2 for x,y in zip(a,b))
            fresh[w | (1<<(t-1))]=tuple((x-y)/2 for x,y in zip(a,b))
        assert all(dot(v,v)==F(9,16)**(t-w.bit_count())*F(7,16)**w.bit_count() for w,v in fresh.items())
        # For this pure bipartite state the bath and outputs have equal purity.
        bath = [[sum(v[i]*v[j] for v in fresh.values()) for j in range(8)] for i in range(8)]
        assert sum(x*x for row in bath for x in row) == (1 + F(1,8)**(2*t))/2
        if t == 2:
            # Antisymmetric output in the X basis. Order 01 and order 10
            # give identical bath vectors because the two updates commute.
            diff = tuple(x-y for x,y in zip(fresh[1],fresh[2]))
            assert dot(diff,diff)/2 == 0
            assert F(9,16)*F(7,16) == F(63,256)
        states=fresh
    a,b=matvec(plus,start),matvec(minus,start)
    assert dot(a,b)==F(1,8)
    assert dot(matvec(plus,a),matvec(minus,b))==-F(31,32)
    assert matvec(plus,b)==matvec(minus,a)==start
    print("Native 16x16 control:",len(gates),"pairs of layers; all eight-slot X words match exactly.")
    print("Repeated coherent probe X mean: -31/32 versus 1/64; echoed mean: 1 versus 1/64.")
    print("Two stored outputs, antisymmetric event: zero versus 63/256 fresh.")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check_rival()
