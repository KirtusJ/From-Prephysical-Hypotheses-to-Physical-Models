"""Character multiplicities of one static source on a closed-flux connected graph."""
from gauss import CHAR, GROUP, MUL

# Quaternion group in the order 1, -1, ±i, ±j, ±k (in adjacent sign pairs).
# i²=j²=k²=-1 and ij=k, jk=i, ki=j.
def quaternion(a, b):
    u, neg_u = divmod(a, 2)
    v, neg_v = divmod(b, 2)
    negative = neg_u ^ neg_v
    if u == 0 or v == 0:
        unit = u or v
    elif u == v:
        unit = 0
        negative ^= 1
    else:
        unit = 6 - u - v
        negative ^= int((u, v) not in ((1,2), (2,3), (3,1)))
    return 2*unit + negative


def counts(prod_table, character, max_cycles=4):
    size = len(prod_table)
    centralizers = [sum(prod_table[g][h] == prod_table[h][g] for h in range(size))
                    for g in range(size)]
    result = []
    for cycles in range(max_cycles+1):
        total = sum(c**cycles * chi for c, chi in zip(centralizers, character))
        assert total % size == 0
        result.append(total//size)
    return result


def main():
    sign_s3 = [(-1)**sum(p[i] > p[j] for i in range(3) for j in range(i+1,3)) for p in GROUP]
    assert counts(MUL, CHAR)[:3] == [0,1,9]
    assert counts(MUL, sign_s3)[:3] == [0,1,7]
    q8 = [[quaternion(a,b) for b in range(8)] for a in range(8)]
    assert all(q8[q8[a][b]][c] == q8[a][q8[b][c]] for a in range(8) for b in range(8) for c in range(8))
    doublet = [2,-2,0,0,0,0,0,0]
    assert counts(q8, doublet) == [0]*5
    # The linear character is +1 on ±1,±i, and -1 on ±j,±k.
    sign = [1,1,1,1,-1,-1,-1,-1]
    assert counts(q8, sign)[1] > 0
    for name, table, chi in (("S3 standard",MUL,CHAR), ("S3 sign",MUL,sign_s3),
                              ("Q8 doublet",q8,doublet), ("Q8 linear",q8,sign)):
        print(name, counts(table,chi))


if __name__ == "__main__":
    main()
