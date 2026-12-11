"""A minimal panel of signed-word character expectations for three-loop populations."""
from itertools import product
from sympy import Matrix, Rational
from loop_orientation import G, char, identity, inverse, mul, orbit

# The empty word encodes normalization. Capitals traverse inverse holonomies.
PANEL = [""] + """
a b c aa ab aB ac aC bb bc bC cc aab aac abb abc abC aBc aBC acb acB acc
aCb bbc bcc aabb aabc aabC aacc abab abac abAc abbc abbC abcb abcB abcc
aBcc acac acbc acbC bbcc bcbc aabbc aabcc ababc abbcc aabbcc
""".split()


def evaluate(word, labels):
    value = identity
    for letter in word:
        link = labels["abc".index(letter.lower())]
        value = mul(value, inverse(link) if letter.isupper() else link)
    return char(value)


def reconstruct(bright_probabilities, response):
    """Balanced port at analyzer phase zero: P=1/2+χ/4."""
    expectations = Matrix([2] + [4*p-2 for p in bright_probabilities])
    return response.inv() * expectations


if __name__ == "__main__":
    reps = sorted({min(orbit(t)) for t in product(G, repeat=3)})
    response = Matrix([[evaluate(w,t) for t in reps] for w in PANEL])
    assert response.shape == (49,49)
    determinant = response.det(method="domain-ge")
    assert determinant
    # Positive nonuniform rational distribution over all gauge orbits.
    weights = Matrix([Rational(n,1225) for n in range(1,50)])
    probabilities = [Rational(1,2)+x/4 for x in (response*weights)[1:]]
    assert reconstruct(probabilities,response) == weights
    # Scale from bright-rate error to population error; normalization is exact.
    sensitivity = max(4*sum(abs(value) for value in row[1:])
                      for row in response.inv().tolist())
    # Circulating all 216 labeled triples is a second way to evaluate the parity test.
    sums = [0,0]
    for t in product(G,repeat=3):
        parity = sum(char(g)==0 for g in t)%2
        sums[parity] += evaluate("aabbcc",t)
    assert sums == [0,54]
    print("Exact panel determinant:", determinant)
    print("Worst per-orbit error for unit bounded bright-rate error:", sensitivity)
    print("Recovered all 49 populations; parity-conditioned bright rates: 1/2, 5/8")
