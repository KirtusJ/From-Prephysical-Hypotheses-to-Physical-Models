from fractions import Fraction as F
import random,re
from pathlib import Path
def suite():
    def factors(a3,a1,t):
        for x,k,r in [(a3/(a3+7*t),4,7),(a1/(a1-F(41,10)*t),10,41)]:
            yield (x.numerator,x.denominator,k,r)
    ts=[F(34589,9650),F(9467,2200)]
    cases=[]
    for a3,a1,dt in [(857,5899,-F(11,30)),(847,5901,0),
                     (857,5903,-F(11,30)),(857,5899,-F(5,12)),(857,5899,0),
                     (847,5901,1),(847,5901,2)]:
        for t in ts:
            cases+=list(factors(F(a3,100),F(a1,100),t+dt))
    cases+=[(1,1,4,7),(1,1,10,41),(0,1,50,50),(4,1,40,40),(2,1,2,1),
            (2147483647,2147483647,50,50),(2147483647,1,50,50),
            (1,2147483647,50,1),(1,0,10,41),(1,2**31,4,7),(2**31,1,1,2),
            (3,1,51,41),(1,1,10,51),(1,1,0,3),(2,3,4,0),(5,1,1,1)]
    gen=random.Random(7403)
    for _ in range(83):
        cases.append((gen.randrange(2**31),gen.randrange(1,2**31),gen.randint(1,50),gen.randint(1,50)))
    for p,q,k,r in cases:
        bad=p>=2**31 or not 0<q<2**31 or not 0<k<=50 or not 0<r<=50
        yield p,q,k,r,1 if bad else (2 if p**k>q**k*4**r else 0)
def header():
    return "static const U cases[][5]={\n"+''.join("    {%d,%d,%d,%d,%d},\n"%x for x in suite())+"};\n"
if __name__=="__main__":print(header(),end="")
