"""Global certification by first observed departures, with a finite frame period."""
import sys
from pathlib import Path
from math import exp,log,sqrt
sys.path.insert(0,str(Path(__file__).resolve().parent))
from direction import F,PI,ONE,B0,tests,poly,example,require,L,R

LO,HI,G=map(F,('.2709684','.2714827','.60'))
Z=F('.90')
JITTER=F('.00005')
ERR=F('.000005')
TOL=F('.000065')
GUARD=F('.53')
N1,N2=260000000,1000


def flows(b,z,i):
    v=(-b,ONE,b-1)
    w=sum(s*s/p for s,p in zip(v,PI))
    # Source i, requested destination j, alternative k.
    j,k=[(2,1),(0,2)][i]
    a,c=[PI[i]*PI[t]*w-z*v[i]*v[t] for t in (j,k)]
    return a,a+c


def p(b,z,i=0):
    a,d=flows(b,z,i)
    return a/d


def diff(b,z,i,cut):
    a,d=flows(b,z,i)
    return a-d*cut


def positive_ray(fun,start,direction):
    a=fun(start)
    b=(fun(start+direction)-fun(start-direction))/2
    c=fun(start+direction)-b-a
    require(a+2*b+4*c==fun(start+2*direction),"ray interpolation")
    require(min(a,b,c)>0,"ray signs "+str(list(map(float,(a,b,c)))))
    return tuple(map(float,(a,b,c)))


def positive_segment(fun,l,r):
    a,c=fun(l),fun(r)
    b=2*fun((l+r)/2)-(a+c)/2
    require(min(a,b,c)>0,"interval signs")
    return tuple(map(float,(a,b,c)))


def main():
    require(L<LO<B0<HI<R and example(B0)==4,"safe direction")
    for name in tests(B0):
        sign=-1 if 'valley' in name else 1
        require(min(sign*x for x in poly(name,LO,HI))>0,name)
    print("all",len(tests(B0)),"four-change tests strictly positive after orientation")
    target=p(B0,Z)
    print("nominal success probabilities",float(target),float(p(B0,Z,1)))
    print("expected frames per trial",*[float(PI[i]*sum(v*v/r for v,r in zip((-B0,ONE,B0-1),PI))/
        ((1-Z)*flows(B0,Z,i)[1])) for i in (0,1)])
    print("continuous and sampled destination-3 probabilities",float(p(B0,ONE)),float(target))
    for z in [Z-JITTER,Z+JITTER]:
        # Uniform bounds at target
        require(abs(p(B0,z)-target)+ERR<F('.000015'),"target shift")
        require(p(B0,z,1)+ERR<F('.48'),"target guard")
        # Uniform rejection outside the safe interval; all cleared polynomials are affine in z.
        a=positive_ray(lambda b: diff(b,z,0,target+F('.00012')),LO,-ONE)
        b=positive_segment(lambda b: -diff(b,z,0,target-F('.00012')),HI,G)
        c=positive_ray(lambda b: diff(b,z,1,F('.59')),G,ONE)
        print("z",float(z),"polynomial controls",*[f"{v:.9g}" for v in a+b+c])
        print("nominal direction at endpoint",float(p(B0,z)),float(p(B0,z,1)))
    # Alias from the other real root of the cross-multiplied equation.
    for z in (ONE,Z):
        fun=lambda b:diff(b,z,0,p(B0,z))
        lead=(fun(1)+fun(-1))/2-fun(0)
        alias=fun(0)/(B0*lead)
        require(alias>G and p(alias,z)==p(B0,z) and p(alias,z,1)>F('.59'),"alias")
        require(tests(alias)['rates']>0 and alias<1 and example(alias)!=4,"valid alternative")
        print("z",float(z),"alias",float(alias),"guard probability",float(p(alias,z,1)),
              "alternate count",example(alias))
    slack=F('.000050')
    require(target+F('.000120')<F('.08') and TOL-F('.000015')>=slack,"power slack")
    require(F('.000120')-ERR-TOL>=slack and GUARD-F('.48')>=F('.05')
            and F('.59')-ERR-GUARD>=F('.05'),"null slack")
    e1=N1*slack*slack/F('.16')
    e2=2*N2*F('.05')**2
    require(e1>4 and e2>=5,"Chernoff and Hoeffding")
    print("n1,n2",N1,N2,"exponents",float(e1),float(e2))
    print("false certification <=",max(exp(-float(e1)),exp(-float(e2))))
    print("power >=",1-2*exp(-float(e1))-exp(-float(e2)))
    print("PASS")


if __name__=='__main__':
    main()
