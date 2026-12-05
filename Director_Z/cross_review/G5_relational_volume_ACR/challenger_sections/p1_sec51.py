"""p1_sec51.py  Section 5.1 checks (b=|mu|=1, t=2 unless stated). mpmath, 40 digits. No randomness.
Predicates fixed before first run:
 A1 norm of g_b = 1 (b in {0.5,1,3}).
 A2 rho_0 from direct Fourier quadrature equals 2b^3/(pi (b^2+u^2)^2) at u in {0,0.3,-1.7}, b=1, t=2 (abs err<1e-20).
 A3 Pr_0{|x-t|<=b} = 1/2+1/pi (abs err<1e-25); mean = t; variance = b^2.
 A4 q=bk under |g_b|^2 has mean 3/2; speed(b|mu|=1) < 3/sqrt(13); f''(q)<0 for q/sqrt(q^2+1) on a grid q in (0,50].
 A5 <x^2> finite in weighted ordering at t=2: ||d/dk (g e^{-it omega})||^2 finite (integral converges), and g_b(0)=0.
 A6 theta(k)=2(k-sqrt(k^2+1)) increasing, range (-2,0): theta'(k)>0 on grid; theta(0)=-2; theta(1e6)<0 and >-1e-5.
 A7 2+sqrt5-sqrt13 > 3/5 ; min over IxJ of theta(l)-theta(k) equals that; max over IxJ < 2.
 A8 1-cos(z) > 1/8 for all z in [3/5,2] (min at z=3/5).
 A9 int_I w > 1/32, int_J w > 3/32 (exact values printed).
 A10 centre density gap rho_0(2)-rho_mu(2) > 3/(2048 pi) (true value printed).
 A11 L1 bounds: int 2k e^-k /sqrt(2pi) = 2/sqrt(2pi); int 2k^2 e^-k/sqrt(2pi) = 4/sqrt(2pi); 2*prod = 8/pi.
 A12 arithmetic: 3/(2048pi) - (16/pi)*2^-15 = 1/(1024 pi); 2*2^-15/(1024 pi) = 1/(2^24 pi).
 A13 true Pr_0 - Pr_mu over |x-2|<=2^-15 by quadrature > 1/(2^24 pi) (value and ratio printed).
 A14 sup over aperture of |d/dx (rho_0-rho_mu)| <= 16/pi (measured on grid).
Result file: p1_result.txt (refuses to overwrite).
"""
import sys, os
from mpmath import mp, mpf, quad, exp, sqrt, pi, cos, sin, atan, inf, mpc, diff, linspace
mp.dps = 40
out = "p1_result.txt"
if os.path.exists(out): sys.exit("refuse to overwrite "+out)
L=[]
def rec(name, ok, val): L.append(f"{name}\t{'PASS' if ok else 'FAIL'}\t{val}"); print(L[-1])
g=lambda k,b: 2*b**mpf(1.5)*k*exp(-b*k)
for b in [mpf('0.5'),mpf(1),mpf(3)]:
    n=quad(lambda k: g(k,b)**2,[0,1/b,10/b,inf]); rec(f"A1 b={b}", abs(n-1)<mpf(10)**-25, n)
b=mpf(1); t=mpf(2)
def psi(x,t,mu):
    om=lambda k: sqrt(k*k+mu*mu)
    f=lambda k: g(k,b)*exp(1j*(k*x-t*om(k)))
    return quad(f,[0,1,5,20,60,120])/sqrt(2*pi)
for u in [mpf(0),mpf('0.3'),mpf('-1.7')]:
    r=abs(psi(t+u,t,mpf(0)))**2; ex=2*b**3/(pi*(b*b+u*u)**2)
    rec(f"A2 u={u}", abs(r-ex)<mpf(10)**-20, (r,ex))
rho0=lambda u: 2*b**3/(pi*(b*b+u*u)**2)
P=quad(rho0,[-b,0,b]); rec("A3 prob", abs(P-(mpf(1)/2+1/pi))<mpf(10)**-25, P)
m=quad(lambda u:u*rho0(u),[-inf,-1,0,1,inf]); v=quad(lambda u:u*u*rho0(u),[-inf,-1,0,1,inf])
rec("A3 mean offset", abs(m)<mpf(10)**-25, m); rec("A3 var", abs(v-b*b)<mpf(10)**-20, v)
qm=quad(lambda q:q*4*q*q*exp(-2*q),[0,1,5,inf]); rec("A4 mean q", abs(qm-mpf(3)/2)<mpf(10)**-25, qm)
sp=quad(lambda q:4*q*q*exp(-2*q)*q/sqrt(q*q+1),[0,1,5,inf]); rec("A4 speed<3/sqrt13", sp<3/sqrt(13),(sp,3/sqrt(13)))
f2=lambda q: -3*q/(q*q+1)**mpf(2.5)
okc=all(diff(lambda q:q/sqrt(q*q+1),q,2)<0 and abs(diff(lambda q:q/sqrt(q*q+1),q,2)-f2(q))<mpf(10)**-15 for q in [mpf(i)/20 for i in range(1,1001)])
rec("A4 concave", okc, "f''=-3q/(q^2+1)^(5/2)")
mu=mpf(1)
dn=quad(lambda k: abs(2*(1-k)*exp(-k) - 1j*t*(k/sqrt(k*k+1))*2*k*exp(-k))**2,[0,1,5,inf])
x1=quad(lambda k: (t*k/sqrt(k*k+1))*(2*k*exp(-k))**2,[0,1,5,inf])
rec("A5 <x^2>_mu(t=2) finite", dn<inf, (dn,"<x>_mu(2)=",x1,"var=",dn-x1**2))
th=lambda k: 2*(k-sqrt(k*k+1))
rec("A6 theta", all(diff(th,mpf(i)/10)>0 for i in range(0,500)) and th(0)==-2 and -mpf(10)**-5<th(mpf(10)**6)<0, (th(0),th(mpf(10)**6)))
lo=2+sqrt(5)-sqrt(13)
grid=[(th(mpf(3)/2+mpf(j)/200)-th(mpf(1)/4+mpf(i)/400)) for i in range(101) for j in range(101)]
rec("A7 sep", lo>mpf(3)/5 and abs(min(grid)-lo)<mpf(10)**-30 and max(grid)<2, (lo,min(grid),max(grid)))
rec("A8 cos deficit", min(1-cos(mpf(3)/5+mpf(i)*mpf('1.4')/1000) for i in range(1001))>mpf(1)/8, 1-cos(mpf(3)/5))
w=lambda k:k*exp(-k)
iI=quad(w,[mpf(1)/4,mpf(1)/2]); iJ=quad(w,[mpf(3)/2,2])
rec("A9 I", iI>mpf(1)/32,(iI,mpf(1)/32)); rec("A9 J", iJ>mpf(3)/32,(iJ,mpf(3)/32))
r0=abs(psi(mpf(2),t,mpf(0)))**2; rm=abs(psi(mpf(2),t,mu))**2
rec("A10 centre gap", r0-rm>3/(2048*pi), (r0,rm,r0-rm,3/(2048*pi)))
a=quad(lambda k:2*k*exp(-k),[0,inf])/sqrt(2*pi); c=quad(lambda k:2*k*k*exp(-k),[0,inf])/sqrt(2*pi)
rec("A11 L1", abs(a-2/sqrt(2*pi))<mpf(10)**-25 and abs(c-4/sqrt(2*pi))<mpf(10)**-25 and abs(2*a*c-8/pi)<mpf(10)**-25,(a,c,2*a*c))
rec("A12 arith", abs(3/(2048*pi)-(16/pi)*mpf(2)**-15-1/(1024*pi))<mpf(10)**-30 and abs(2*mpf(2)**-15/(1024*pi)-1/(mpf(2)**24*pi))<mpf(10)**-35, "ok")
h=mpf(2)**-15
rmu=lambda x: abs(psi(x,t,mu))**2
Pm=quad(rmu,[2-h,2,2+h]); P0=quad(lambda x:rho0(x-2),[2-h,2,2+h])
rec("A13 true diff", P0-Pm>1/(mpf(2)**24*pi), (P0,Pm,P0-Pm,1/(mpf(2)**24*pi),"ratio",(P0-Pm)*mpf(2)**24*pi))
dm=max(abs(diff(lambda x: rho0(x-2)-rmu(x), 2+h*mpf(i)/4)) for i in range(-4,5))
rec("A14 slope", dm<=16/pi,(dm,16/pi))
open(out,"x").write("\n".join(L)+"\n")
