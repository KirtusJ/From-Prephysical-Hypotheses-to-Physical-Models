from fractions import Fraction as R


def bound(t,A,B,r):
    return (r*R(1001,1000))**287*(A/(A+7*t))**164*(B/(B-R(41,10)*t))**70


def last_ge_one(decreasing,hi,scale=10**12):
    a,b = 0,hi*scale
    if not decreasing(0)>=1>decreasing(R(hi)):
        raise ValueError("starting bracket")
    while b-a>1:
        x=(a+b)//2
        if decreasing(R(x,scale))>=1: a=x
        else:b=x
    if not decreasing(R(a,scale))>=1>decreasing(R(b,scale)):
        raise ValueError("bracket")
    return a,b


for label,A,B,r in [('adverse',R('8.57'),R('58.99'),R(7,4)),
                    ('central',R('8.47'),R('59.01'),R(283900,172856))]:
    if not 4*B-A>117:raise ValueError("monotonicity")
    for scale in [R(1),R(11,10)]:
        print(label,"root for",scale,last_ge_one(lambda t:bound(t,A,B,scale*r),5))
    for t0 in [R(34589,9650),R(9467,2200)]:
        t=t0-R(11,30) if label=='adverse' else t0
        p=bound(t,A,B,r)
        print(label,t,"inverse",last_ge_one(lambda x:1/(p*x**287) if x else R(2),2))
