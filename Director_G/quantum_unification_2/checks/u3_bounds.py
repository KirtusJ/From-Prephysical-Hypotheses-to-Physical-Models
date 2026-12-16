"""Rational inequalities used in the crossing proof. Standard library only.
The code evaluates extrema of multilinear bounds at endpoints. The first-exit,
comparison and adjoint arguments are set out separately in the note.
"""
from fractions import Fraction as Q
from itertools import product
from math import factorial


def need(ok, message):
    if not ok:
        raise ValueError(message)


def v(*xs):
    if any(isinstance(z, float) for z in xs):
        raise ValueError('use integers or strings')
    return tuple(map(Q,xs))


def span(it):
    xs=list(it)
    return min(xs),max(xs)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def enclosure_exp(x):
    # Positive exponential series, n = 26. Arguments in [0,4].
    need(0 <= x <= 4, x)
    p=sum(x**k/factorial(k) for k in range(27))
    return p,p+x**27/factorial(27)/(1-x/28)


def constants():
    def atan(x):
        lo=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(14))
        return lo,lo+x**29/29
    a,b=atan(Q(1,5))
    c,d=atan(Q(1,239))
    need(PI[0] < 16*a-4*d < 16*b-4*c < PI[1],"Machin")
    x=Q(1000)/Q("91.188")
    need(enclosure_exp(2*PI[1]*L[0])[1] < x < enclosure_exp(2*PI[0]*L[1])[0],"time")


PI=v("3.14159","3.14160")
L=v(".38",".382")
RHO=v(".48",".78")
A0=v("127.8","128.1")
S0=v(".2310",".2315")
G0=v(".116",".120")
# b, B, C, c, d
SM=(v("41/10","-19/6",-7),
    (v("199/50","27/10","44/5"),v("9/10","35/6",12),v("11/10","9/2",-26)),
    v("17/10","3/2",2),v("17/20","9/4",8),Q("9/2"))
SS=(v("33/5",1,-3),
    (v("199/25","27/5","88/5"),v("9/5",25,24),v("11/5",9,14)),
    v("26/5",6,4),v("13/15",3,"16/3"),Q(6))
T=v("2/5",0,1)
CF=v("1/15",0,"4/3")
CG=v(0,2,3)
TT=(tuple(b+t for b,t in zip(SS[0],T)),
    tuple(tuple(SS[1][i][j]+4*T[i]*CF[j]+(2*CG[i]*T[i] if i==j else 0)
                for j in range(3)) for i in range(3)),*SS[2:])
LOW=(v(57,60),v(29,32),v("8.3","11.6"))
HIGH=(v(19,60),v(22,32),v(10,27))


def display(x):
    if isinstance(x,tuple):
        return tuple(display(z) for z in x)
    return round(float(x),9)


def gauge(law,box):
    b,B,C,c,d=law
    rates=[]
    # The negative two-loop contribution is linear in 1/A_j and D=1/(4*pi).
    # Use an INDEPENDENT enclosure of D^2 for the top term to stay multilinear.
    for a,p,r,y in product(product(*box),PI,PI,v(0,1)):
        rates.append(tuple(-b[i]-dot(B[i],(1/z for z in a))/(4*p)+C[i]*y/(16*r*r)
                           for i in range(3)))
    return rates


def gaugebounds():
    sm=gauge(SM,LOW)
    need(all(Q("-4.21")<i<0 and 3<j<Q("3.1") and 7<k<Q("7.26")
             and i-j<Q("-7.2") for i,j,k in sm),"lower velocities")
    for a,s,g in product(A0,S0,G0):
        A=(3*a*(1-s)/5,a*s,1/g)
        for i,(l,u) in enumerate(LOW):
            need(l<A[i]<u and l<A[i]+L[1]*min(row[i] for row in sm)
                 and A[i]+L[1]*max(row[i] for row in sm)<u,"lower tube")
            need(A[i]+L[0 if i else 1]*min(row[i] for row in sm)
                 -Q([0,2,3][i])/(12*PI[0]) > (57,30,10)[i],"high start")
        need(A[0]-A[1]-Q("7.2")*L[0]+1/(6*PI[0]) < 5*Q("5.48"),"X(0)")
    for law in (SS,TT):
        rates=gauge(law,HIGH)
        for i,j,k in rates:
            need(Q("-7.22")<i<Q("-6.5") and Q("-1.30")<j<Q("-.92")
                 and 0<k<Q("3.04"),"high slopes")
            # Test the slope ratio by affine inequalities with fixed sign.
            need(-6<i-j<Q("-5.48") and RHO[1]*(i-j)<j-k<RHO[0]*(i-j)<0,"crossing")
        need(all((57,30,10)[i]+5*min(0,min(row[i] for row in rates))>=l and
                 (60,32,Q("11.6"))[i]+5*max(0,max(row[i] for row in rates))<=u
                 for i,(l,u) in enumerate(HIGH)),"high tube")
    need(57-32>4*6,"earliest root")
    need(all(TT[0][i]>=SS[0][i] and TT[1][i][j]>=SS[1][i][j]
             for i,j in product(range(3),repeat=2)) and T[0]>0 and T[2]>0
             and TT[1][1]==SS[1][1] and T[1]==0,"switch")


def topbounds():
    # Restrict Y_0 to [0,1] and the jump ratio to 26/25.
    lower=sum(c/z[1] for c,z in zip(SM[3],LOW))
    decay=lower-SM[4]/(4*PI[0])
    need(decay>Q(".39") and Q(26,25)/enclosure_exp(decay*L[0])[0]<Q(".90"),"switch top")
    # Z=1/Y solves Z'=q Z-6/(4*pi). Z=+infinity denotes Y=0,
    # which is already an exact solution. Compare against constant q per slab.
    z=Q(10,9)
    limits=[]
    for j in range(10):
        x=Q(j,2)
        upper=v(60-Q("6.5")*x,32-Q(".92")*x,Q("11.6")+Q("3.04")*(x+Q(1,2)))
        q=sum(c/a for c,a in zip(SS[3],upper))
        r=SS[4]/(4*PI[0]*q)
        e=enclosure_exp(q/2)[z<r]
        # Round the new lower bound downward to control denominator growth.
        z=Q(((z-r)*e+r)*10**10//1,10**10)
        need(z>Q(10,9),"top tube")
        limits.append(display(1/z))
    print("Endpoint upper bounds for Y, displayed",limits)


# Backward adjoint. p=F'/X'. First two intervals are offsets from
# the terminal covector (-p,1+p,-1,0). The third component is absolute.
HT=(v("-.02",".02"),v(0,".08"),v("-1.21","-.60"))
LT=(v("-.03",".03"),v(0,".10"),v("-1.25","-.5"))


def adj_bounds(laws,box,wbox,ymax):
    ds=[]; es=[]; drives=[]; rates=[]
    for p,(i,j,k),law,pi in product(RHO,product(*wbox),laws,PI):
        r=(-p+i,1+p+j,k)
        b,B,C,c,d=law
        # w_i' = sum_j B_ji*w_j/(4*pi*A_i^2) + c_i*Y*w4/A_i^2.
        for a in product(*box):
            ds.append(tuple(dot(row,r)/(4*pi*ai*ai) for row,ai in zip(zip(*B),a)))
            es.append(tuple(ci*ymax/(ai*ai) for ai,ci in zip(a,c)))
            q=sum(ci/ai for ci,ai in zip(c,a))
            rates.extend([-q,2*d*ymax/(4*pi)-q])
        drives.append(dot(C,r)/(16*pi*pi))
    return tuple(map(span,zip(*ds))),tuple(map(max,zip(*es))),span(drives),span(rates)


def table(ds,es,dr,er):
    for (l,h),e,(a,b),c in zip(ds,es,dr,er,strict=True):
        need(a <= l <= h <= b and 0 <= e <= c,"table bound")


def adjoint():
    ds,es,force,rate=adj_bounds((SS,TT),HIGH,HT,Q(".9"))
    print("High adjoint",display((ds,es,force,rate)))
    table(ds,es,(v("-.00138",0),v(".00181",".00609"),v("-.00399",".01820")),
          v(".00217",".00558",".048"))
    a,b=force
    n,p=rate
    need(a>Q(".008") and b<Q(".032") and n>Q("-.72") and p<Q(".6"),"high adjoint")
    emin=enclosure_exp(Q(".72")*4)[0]
    emax=enclosure_exp(Q(".60")*5)[1]
    low=Q(".008")/Q(".72")*(1-1/emin)
    high=Q(".032")/Q(".60")*(emax-1)
    integral=Q(".032")/Q(".60")**2*(emax-1-3)
    need(low>Q(".010") and high<Q("1.03") and integral<Q("1.5"),"w4 high")
    need(ds[1][0]>0,"w2 grows high")
    for (lo,hi),(l,h),e,s in zip(HT,ds,es,(0,0,-1)):
        need(lo < s+5*min(l,0) or (lo==0 and l>0),"high lower wall")
        need(s+5*max(h,0)+e*integral < hi,"high upper wall")
    # w4 is multiplied by 26/25 on passing downwards through the switch.
    ds,es,force,rate=adj_bounds((SM,),LOW,LT,Q(1))
    print("Low adjoint",display((ds,es,force,rate)))
    table(ds,es,(v("-.000074",0),v(".00012",".00064"),v(".0155",".056")),
          v(".00027",".00268",".1162"))
    need(force[0]>Q("-.00765") and force[1]<Q(".00384"),"low adjoint forcing")
    need(rate[0]>Q("-1.1") and rate[1]<0,"low adjoint rate")
    qmin=Q(26,25)*Q(".010")/enclosure_exp(Q("1.1")*L[1])[1]-L[1]*Q(".00765")
    qmax=Q(26,25)*Q("1.03")+L[1]*Q(".00384")
    need(qmin>Q(".002") and qmax<Q("1.2"),("w4 low",display((qmin,qmax))))
    need(ds[1][0]>0,"w2 grows low")
    for (lo,hi),(s,t),(l,h),e in zip(LT,HT,ds,es):
        need(lo < s+L[1]*min(l,0) or (lo==0 and s==0 and l>0),"low lower wall")
        need(t+L[1]*(max(h,0)+e*qmax) < hi,"low upper wall")
    for p,s in product(RHO,S0):
        a=s*(1+p)-3*(1-s)*(p+Q(".03"))/5
        need(a>Q(".03"),"electromagnetic derivative")
    print("Input Y partial within",display((qmin,qmax)))


if __name__=="__main__":
    constants()
    gaugebounds()
    topbounds()
    adjoint()
    print("PASS exact inequalities for the comparison and adjoint proof.")
