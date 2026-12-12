"""Exact sixth-root witness; words rotate the read axis, so measure with the inverse."""
from fractions import Fraction as Q


def rotate(word):
    # Physical Bloch vector (x, sqrt(3)*y, z); all stored coordinates are rational.
    x,y,z = Q(0),Q(0),Q(1)
    for gate in word:
        if gate == 'H':
            x,y,z = z,-y,x
        elif gate in ('D','d'):
            s = 1 if gate == 'D' else -1
            x,y = (x-3*s*y)/2,(s*x+y)/2
        else:
            raise ValueError(gate)
    assert x*x+3*y*y+z*z == 1
    return x,y,z


def contributions_for(alice, charlie):
    # H is Hadamard and D is diag(1,exp(i*pi/3)); d denotes the inverse phase.
    # Independent Bell sources, Bell read. The four Bell signs are orthogonal
    # as functions of b, leaving only the like-axis products in the E3 score.
    axes = [2,0,1]
    contributions = []
    for i,j in ((0,1),(0,2),(1,2)):
        for sign in (1,-1):
            c = charlie[len(contributions)]
            def like_axis(k):
                n = axes[k]
                return alice[k][n]*c[n]*(3 if n==1 else 1)
            contributions.append(like_axis(i)+sign*like_axis(j))
    return contributions


def main():
    alice = [rotate(word) for word in ('','H','HdHDHdHd')]
    charlie = [rotate(word) for word in
               ('HDHDHd','HDHDHDD','HDHDHD','HdHdHd','HdHdHdH','HDHDHDH')]
    contributions = contributions_for(alice,charlie)
    assert sum(contributions) == Q(265,32)
    print('Six settings:',contributions,'total:',sum(contributions))

    # Printed matrix products: U† Z U, with HP the quoted Alice Y proxy.
    # P = diag(1, exp(2 pi i/3)). Each conjugation by P† rotates by -120°.
    def printed(word):
        return rotate(''.join({'H':'H','P':'dd','p':'DD'}[g] for g in word))
    alice = [printed(w) for w in ('','H','HP')]
    charlie = [printed(w) for w in ('HPHPHP','HPHpHP','HPHPHp','HPHpHp','Hp','HP')]
    literal = contributions_for(alice,charlie)
    fixed = [polarity*t for polarity,t in zip([1,-1,1,-1,-1,-1],literal)]
    assert sum(literal)==Q(-5,2) and sum(fixed)==Q(63,8)
    print('Neon printed labels:',literal,'total:',sum(literal),'relabeled:',sum(fixed))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Use Python with assertions enabled.')
    main()
