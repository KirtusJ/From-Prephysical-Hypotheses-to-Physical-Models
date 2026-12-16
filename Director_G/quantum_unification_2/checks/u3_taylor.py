"""Analytic Taylor enclosure in Arb. No binary floating point inputs.
Three gauge couplings and a single running Yukawa squared, no flavor mixing.
"""
from flint import arb as R, ctx
ctx.prec = 128
ctx.threads = 1
P = R.pi()
ONE = R(1)
D = ONE / (4*P)
LO = (R(1000)/R("91.188")).log()/(2*P)
ZERO=R(0)


def need(ok, msg):
    if not ok:
        raise ArithmeticError(str(msg))


def q(s):
    if isinstance(s,R):
        return s
    if isinstance(s,float):
        raise TypeError("no binary floats")
    if "/" in str(s):
        i,j=str(s).split("/")
        return R(i)/R(j)
    return R(s)


def v(*xs):
    return tuple(q(x) for x in xs)


def vector(a,b,c,y):
    a,b,c,y=v(a,b,c,y)
    return 3*a*(1-b)/5, a*b, 1/c, y


# Each block stores: b, B, C(top), c(top), d(top).
SM = (v("41/10","-19/6",-7),
      (v("199/50","27/10","44/5"),v("9/10","35/6",12),v("11/10","9/2",-26)),
      v("17/10","3/2",2),v("17/20","9/4",8),q("9/2"))
SS = (v("33/5",1,-3),
      (v("199/25","27/5","88/5"),v("9/5",25,24),v("11/5",9,14)),
      v("26/5",6,4),v("13/15",3,"16/3"),q(6))
# Newly active vectorlike color triplet pair. No extra Yukawa interactions.
TT = (v(7,1,-2),
      (v("121/15","27/5","296/15"),v("9/5",25,24),v("37/15",9,"76/3")),
      *SS[2:])


def jet(state,law,n):
    """Taylor coefficients through n at a point or every point of a box."""
    b,B,C,c,d=law
    a=[[z] for z in state]
    inv=[[1/state[j]] for j in range(3)]
    g=[]
    for k in range(n):
        if k:
            for j in range(3):
                r=inv[j]
                r.append(-r[0]*sum(a[j][p]*r[k-p] for p in range(1,k+1)))
        for j in range(3):
            z=(-b[j] if k==0 else ZERO)
            z+=D*(D*C[j]*a[3][k]-sum(B[j][i]*inv[i][k] for i in range(3)))
            a[j].append(z/(k+1))
        g.append(D*d*a[3][k]-sum(c[i]*inv[i][k] for i in range(3)))
        a[3].append(sum(a[3][p]*g[k-p] for p in range(k+1))/(k+1))
    return a


def advance(state,h,law,n=14):
    # A first exit from the enlarged tube is impossible if each velocity
    # multiplied by the step length is smaller than the strict padding.
    need(h > 0,"strictly positive step")
    tube=tuple(z+R(0,(h*9).upper()) for z in state)
    need(all(z>0 for z in tube[:3]),"pole")
    j=jet(tube,law,n+1)
    need(all(abs(a[1])<9 for a in j),"slope")
    a=jet(state,law,n)
    out=[]
    for i in range(4):
        z=j[i][-1]
        for k in range(n,-1,-1):
            z=z*h+a[i][k]
        out.append(z)
    return tuple(out)


def flow(state,time,law,steps,n=14):
    h=time/steps
    for _ in range(steps):
        state=advance(state,h,law,n)
    return state


def low(inp,y0=0,jump=1,t=5,steps=12,n=14):
    a,b,c,yy=flow(vector(*inp,y0),LO,SM,steps,n)
    return a,b-jump/(6*P),c-jump/(4*P),yy*(1+1/q(t)**2)


def XF(state):
    a,b,c,_=state
    return a-b,b-c


def residual(initial,x,eps="1e-12",steps=120,n=14,switch=None):
    # x is a suggested center. Prove opposite signs and enclose the value
    # inside via all states on the narrow crossing tube.
    delta=q(eps)
    left=q(x)-delta
    args=(initial,left,SS,steps,n)
    law=SS
    if switch is not None:
        if q(switch) != 0:
            initial=flow(initial,q(switch),SS,steps,n)
        args=(initial,left-q(switch),TT,steps,n)
        law=TT
    at=flow(*args)
    end=advance(at,2*delta,law,n)
    xl=XF(at)[0]
    xr=XF(end)[0]
    need(xl>0 and xr<0,("cross",x,xl,xr))
    # advance proves that 9*2*delta bounds each coordinate change.
    # This alternative enclosure avoids assumptions on the sign of F'.
    return XF(at)[1]+R(0,(36*delta).upper()),at,end


REF=("127.93",".23122",".118")
UP=("128.1",".2315",".120")
DOWN=("127.8",".2310",".116")


# Decimal centers only suggest brackets. The signs, inclusions and
# inequalities below use enclosing balls throughout.
TESTS=[
    (REF,0,0,"4.825823974123011","-.21776994"),
    (UP,0,0,"4.822660548404652",".00846363"),
    (DOWN,0,0,"4.828379571905259","-.42921969"),
    (REF,0,1,"4.835629861271767","-.23280640"),
    (UP,0,1,"4.832468226070652","-.00659838"),
    (DOWN,0,1,"4.838183459113388","-.44422862"),
    (REF,1,1,"4.833039862153028","-.18748228"),
    (UP,1,1,"4.829934222979499",".03774004"),
    (DOWN,1,1,"4.835534288203823","-.39786117")]
FITS=[
    (REF,0,"4.648725605","4.822828047472659","4.822828048842696","4.84420576"),
    (REF,1,"4.682450812","4.822729782671708","4.822729784041133","5.98756625"),
    (DOWN,0,"4.481585320","4.813758529598115","4.813758530968290","1.69487657"),
    (DOWN,1,"4.515997074","4.813657445732547","4.813657447102089","2.10396855"),
    (UP,0,"4.827170078","4.832105342249458","4.832105343619311","14.86460663")]


def checks(steps=120,n=14):
    def crossing(a,y,j,x,switch=None):
        f,_,_=residual(low(a,y,j,n=n,steps=steps//10),x,steps=steps,n=n,switch=switch)
        need(f.is_finite() and f.rad()<q('4e-11'),("uncertainty",f))
        return f
    for a,y,j,x,f in TESTS:
        res=crossing(a,y,j,x)
        need(abs(res-q(f))<q('5e-9'),(res,f))
        print('no triplet',a,y,j,x,res)
    for yt,x,sign in [(".51648891","4.832089223710197",-1),
                      (".51648893","4.832089223676683",1)]:
        f=crossing(UP,q(yt)**2,1,x)
        need(sign*f>q("2e-10"),"critical top")
        print('top boundary',yt,x,f)
    for g,x,sign in [(".1194358577","4.829845839502901",-1),
                     (".1194358579","4.829845839534328",1)]:
        f=crossing((*UP[:2],g),1,1,x)
        need(sign*f>q("6e-9"),"critical strong")
        print('strong boundary',g,x,f)
    f=crossing(DOWN,0,1,"4.506149682352153",0)
    need(f>q("5.66"),"active from start")
    print('minimum full interval',f)
    for a,y,u,x1,x2,expected in FITS:
        t=q(u)
        e=q('1e-8')
        older=crossing(a,y,1,x1,t-e)
        later=crossing(a,y,1,x2,t+e)
        need(older>e and later < -e,"switch times")
        mass=((t+R(0,e.upper()))*2*P).exp()/10**12
        need(abs(mass-q(expected))<q("1.1e-6"),"mass")
        print("fit",a,y,u,"residuals",older,later,"mass/1e15",mass)
    print("PASS all crossing brackets at",steps,n)


if __name__=="__main__":
    checks()
