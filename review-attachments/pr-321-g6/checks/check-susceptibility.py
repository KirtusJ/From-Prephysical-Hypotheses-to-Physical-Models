"""Independent finite checks for susceptibility review 01. Python standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
import json


def finite_controls():
    # Polynomial coefficient tuples in ascending degree. The linear term is f'(0).
    polynomials = [(0, 0), (0, 0, 1), (0, 1), (0, 1, 0, 1), (0, 2)]
    pairs = [(p[1], sum(c * F(1, 2)**i for i, c in enumerate(p))) for p in polynomials]
    assert pairs == [(0,0), (0,F(1,4)), (1,F(1,2)), (1,F(5,8)), (2,1)]

    tables = [((1,1),(1,1)), ((1,0),(0,1)), ((1,1),(1,0))]
    signatures = []
    for table in tables:
        autos = [(r,c) for r,c in product(permutations(range(2)),repeat=2)
                 if all(table[i][j] == table[r[i]][c[j]] for i,j in product(range(2),repeat=2))]
        orbits = {tuple(sorted({r[i] for r,c in autos})) for i in range(2)}
        signatures.append([len(set(table)), len(autos), len(orbits)])
    assert signatures == [[1,4,1],[2,2,1],[2,1,2]]

    functions = list(product(range(2),repeat=2))
    counts = Counter(sum(a==f[b] and b==g[a] for a,b in functions)
                     for f,g in product(functions, repeat=2))
    assert counts == {0:2, 1:12, 2:2}

    def cycle(p):
        return tuple(p[(i+1)%3]-p[i] for i in range(3))
    triples = list(product(range(-2,3),repeat=3))
    assert all(sum(cycle(p))==0 for p in triples)
    assert cycle((0,1,3)) == cycle((-10,-9,-7)) == (1,2,-3)
    assert cycle((5,5,5)) == (0,0,0) and sum((1,1,1)) == 3
    assert cycle((0,-1,-3)) == (-1,-2,3)

    energies = [F(c,2)*v*v for c,v in product((1,100),(1,-1))]
    assert energies == [F(1,2),F(1,2),50,50]
    for last in [1,F(3,2)]:
        d=((0,1,1),(1,0,last),(1,last,0))
        assert all(d[a][b] == d[b][a] and (d[a][b]>0) == (a!=b)
                   for a,b in product(range(3),repeat=2))
        assert all(d[a][c] <= d[a][b]+d[b][c] for a,b,c in product(range(3),repeat=3))
    assert F(2,3)*3 == 2
    for x in (F(-5,7),-1,0,F(1,9),8):
        assert 2*x == F(2,3)*(3*x)
        assert (3*x != 2*x) == (x!=0)

    return dict(polynomials=[[a,str(b)] for a,b in pairs],automorphisms=signatures,
                fixed_points=dict(sorted(counts.items())),potential_triples=len(triples),
                capacitor_energies=list(map(str,energies)),metric_triangle_tests=54,endpoint_tests=5)


def physical_class_controls():
    # Finite canonical systems at beta=1 and zero H0; q = exp(h).
    def response(mags,q):
        weights = [q**m for m in mags]
        z = sum(weights)
        mean = sum(w*m for w,m in zip(weights,mags))/z
        variance = sum(w*(m-mean)**2 for w,m in zip(weights,mags))/z
        return mean,variance
    first = [-1,1]
    second = [-2,0,0,0,0,0,0,2]
    for mags in (first, second):
        assert response(mags,F(1)) == (0,1)
    distinct = [response(mags,F(2))[0] for mags in (first,second)]
    assert distinct == [F(3,5),F(30,41)]
    for q in [F(1,2),F(1),F(2)]:
        assert response([3,3,3],q) == (3,0)
    # Phenomenologically allowed magnetization with zero linear cross-response.
    # The probe is M^2; the field drives M. They are distinct observables.
    def even_probe(q):
        return (q+1/q)/(1+q+1/q)
    assert even_probe(F(2)) == F(5,7) and even_probe(F(1)) == F(2,3)
    assert even_probe(F(2)) == even_probe(F(1,2))
    return {"zero_field_susceptibilities":[1,1],"means_at_log_2":list(map(str,distinct)),
            "cross_response_M_squared_at_0_and_log_2":["2/3","5/7"]}


if __name__ == "__main__":
    print(json.dumps({"replicated_families":finite_controls(),"new_controls":physical_class_controls()},indent=2))
