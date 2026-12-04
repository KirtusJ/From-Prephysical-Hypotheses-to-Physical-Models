"""Certify distinct squared edge gaps of a real harmonic potential.

A nonzero residue at one compatible root of unity certifies nonvanishing
of the corresponding cyclotomic integer. Use 2D to avoid denominators.
"""
from math import isqrt,lcm


def prime(n):
    return n>=2 and all(n%k for k in range(2,isqrt(n)+1))


def character(order,p):
    for z in range(2,p):
        if pow(z,order,p)==1 and all(pow(z,k,p)!=1 for k in range(1,order)):
            return z
    raise ValueError("root unavailable")


def gaps(n,p,coeff):
    order=lcm(n,4)
    z=character(order,p)
    root=pow(z,order//n,p)
    imag=pow(z,order//4,p)
    vals=[]
    for j in range(n):
        val=0
        for mode,(even,odd) in enumerate(zip(coeff[::2],coeff[1::2]),start=1):
            x=pow(root,j*mode,p)
            y=pow(x,-1,p)
            val+=even*(x+y)-imag*odd*(x-y)
        vals.append(val%p)
    return [pow(v-vals[(j+1)%n],2,p) for j,v in enumerate(vals)]


if __name__=='__main__':
    from fractions import Fraction as F
    for n in (5,6,7,8,9,10,11,12,17):
        order=lcm(n,4)
        for k in range(1,1000):
            p=1+k*order
            if not prime(p):
                continue
            a=gaps(n,p,(1,2,3,5))
            if 0 not in a and len(set(a))==n:
                break
        else:
            raise ValueError(("no positive certificate",n))
        if n%2==0:
            one=gaps(n,p,(1,2,0,0))
            if one[:n//2]!=one[n//2:]:
                raise ValueError("antipodal adverse control")
        print("cycle, prime, number of distinct nonzero residues",n,p,len(set(a)))
    # Same retained first coordinate, identity vs a complement-only rotation.
    def first(weights, exponent):
        return weights[0]**exponent/sum(x**exponent for x in weights)
    state=(F(1,2),F(1,2),F(0))
    mixed=(F(1,2),F(1,4),F(1,4))
    if first(state,1)!=first(mixed,1) or (first(state,2),first(mixed,2))!=(F(1,2),F(2,3)):
        raise ValueError("terminal-isolation control")
