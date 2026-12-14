"""Q6. Exact controls on six circles, first-mode estimates and label errors.
Only the standard library. Run from the study directory with -IBO.
"""
from fractions import Fraction as F
from math import factorial as fact
from pathlib import Path
import sys,json,argparse
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
import diamonds as d

nodes=[11142330,59446605,149636816,288757178,491873371,799143699]
weights=[45896467394996,41700083077212,11337338207404,
         1039919745315,26101720281,89854791]
t=[F(x,10**8) for x in nodes]
w=[F(x,10**14) for x in weights]
q0=F(707,1000)
J=10
def need(ok,msg):
    if not ok:raise ArithmeticError(msg)
def moment(j):
    return sum(v*x**j for x,v in zip(t,w))
def rz(j):return moment(j)/fact(j)
def shift(j):return moment(j)/moment(j-1) if j else F()
def vv(j):
    # Squared norm before dividing by Z.
    return sum(v*x**(j-1)*(x-shift(j))**2 for x,v in zip(t,w))/fact(j)
def ratio(j):return vv(j)/rz(j)
def fraction(j,ell):
    # Fraction of the vacuum sector at harmonic ell detected in row j.
    # Use the original monomials and their exact Gram product.
    need((j+ell)%2==1,'real powers')
    u=sum(v*x**((ell+j-1)//2)*(x-shift(j)) for x,v in zip(t,w))
    return q0**2*rz(j)*u**2/(fact(ell)*fact(j)*rz(ell)*vv(j)**2)
def expo(x):
    need(0<x<=8,'domain')
    a=sum(x**k/fact(k) for k in range(80))
    return d.fixed(a,40),d.up(a+x**80/fact(80)/(1-x/81),40)
def zmasses():
    return [[v*expo(x)[i] for x,v in zip(t,w)] for i in (0,1)]
Z0,Z1=map(sum,zmasses())
def pretty(pair,k=11):return d.display(pair,k)
def mode(h):
    # Upper bound on ||G||, slightly before the first crossing.
    # No square roots or rounding needed in a rational congruence.
    lo,hi=d.interval(8,h)
    L=8
    for i,x in enumerate((lo,hi)):d.certify(h,L,x,i)
    below=lo-F(1,1000)
    length=24
    tail=d.remainder(h,L,below,length)
    need(tail<F(1,10**9),'discarded trace')
    target=F(996,1000)-tail
    m,den,D,diag=d.coefficients(h,L,below,length)
    # Multiply row i and column i by D^i sqrt(d_i).
    c=target.numerator*den*D**(2*h)
    vec=[c*a*D**(2*i) for i,a in enumerate(diag)]
    pencil=[[(vec[i] if j==i else 0)-x*target.denominator for j,x in enumerate(row)]
            for i,row in enumerate(m)]
    need(d.neg_index(pencil)==0,'early crossing')
    pl,pu=d.pi_box()
    r=16*pu*(hi-below)
    need(r<1 and r+r*r/2/(1-r/3)<F(52,1000),'secant')
    # delta=1-tanh(pi K), K=8 a.
    f=lambda x:2*x/(1+x)
    pair=f(d.expminus(16*pu*hi)[0]),f(d.expminus(16*pl*lo)[1])
    need(F(1,10**28)<pair[0] and pair[1]<F(2,10**13),'delta')
    return pair

def signal():
    need(len(t)==6 and sorted(set(t))==t and min(w)>0,'table')
    need(Z0>0,'normalization')
    mu=zmasses()
    Nlo=sum(x*r for x,r in zip(t,mu[0]))/Z1
    Nhi=sum(x*r for x,r in zip(t,mu[1]))/Z0
    need(Nhi<1,'expenditure')
    ratios=[ratio(j) for j in range(J+1)]
    need(min(ratios)>q0**2,'contraction')
    result={'raw_cost':pretty((Nlo,Nhi)),
            'gain_interval':pretty((min(ratios),max(ratios)),8)}
    # Every uncorrected high-harmonic contribution is nonnegative.
    bad={}
    for M in range(44,65,2):
        activations=[]
        for j in range(J+1):
            need(fraction(j,j-1)==0 if j else True,'orthogonal')
            for n in [1,2]:
                b=j-1+M*n
                f=fraction(j,b)
                need(0<f<1,'alias coefficient')
                activations.append(f*rz(b))
        l=sum(activations)
        u=l+rz(3*M-1)/(1-F(8,3*M))
        bad[str(M)]=pretty((l/Z1,u/Z0))
    result['false_excitation_by_angles']=bad
    need(F(bad['48'][0])>F(6,10**28) and F(bad['50'][1])<F(16,10**30),'threshold')
    need(all(F(bad[str(m)][0])>F(bad[str(m+2)][1]) for m in range(44,64,2)),'scan')
    need(F(bad['44'][1])<F(1,10**24),'false rate')
    # For M=64 drop vacuum field indices >=63 and one-input indices >=64.
    # Their squared norms are independently bounded by v0,v1.
    v0=rz(63)/Z0/(1-F(8,64))
    v1=(2*64*rz(63)+2*65*rz(65))/Z0/(1-F(1,7))
    need(v0<F(2,10**37) and v1<F(3,10**35),'high harmonics')
    # The following larger errors work throughout the even scan.
    v0=rz(43)/Z0/(1-F(8,44))
    v1=(2*44*rz(43)+2*45*rz(45))/Z0/(1-F(1,5))
    need(v0<F(6,10**21) and v1<F(6,10**19),'whole range')
    u=sum(rz(j) for j in range(J+1))
    need(v0*v1<F(1,10**38),'coherence')
    s=(q0*u/Z1-F(1,10**19),q0*u/Z0+F(1,10**19))
    b=(q0**2*u/Z1,q0**2*u/Z0+v1)
    need(F('0.70665')<s[0]<=s[1]<F('0.70667'),'transition')
    need(F('0.49960')<b[0]<=b[1]<F('0.49962'),'excitation')
    result.update(transition=pretty(s),excitation=pretty(b))
    # Complete erasure of register coherences. Only the diagonal of the
    # projector testing an excited output is relevant to this control.
    diag=[sum(q0**2*rz(j)*v*x**(j-1)*(x-shift(j))**2/(fact(j)*vv(j)**2)
              for j in range(J+1))/64 for x,v in zip(t,w)]
    need(all(0<=a<=1 for a in diag),'effect diagonal')
    q=sum(a*r for a,r in zip(diag,mu[0]))/Z1,sum(a*r for a,r in zip(diag,mu[1]))/Z0
    need(F('0.02374')<q[0]<=q[1]<F('0.02375'),'dephased')
    result.update(dephased=pretty(q))
    return result

def bounds(f):
    # Independent rational checks on the coefficients used in the pair proof.
    dcap=F('2e-13')
    root=F('4.48e-7')
    need(root**2>=dcap,'sqrt bound')
    m=F('6.5')
    t2=4*3*m**2
    t3=8*15*m**3/6
    need(t2==507 and 4*t3<150**2,'Wick factorials')
    need(12*(6**2+m**2+6**2)<39**2 and t2*root<39,'coherences')
    fa=F(f['false_excitation_by_angles']['44'][1])
    f64=F(f['false_excitation_by_angles']['64'][1])
    need(150*root+507*dcap+25*fa<F('.0001') and
         (150+39)*root<F('.0001'),'two-qubit errors')
    need(6*dcap+fa<F('.00001'),'marginal')
    need(F('.4955')-2*10**28*f64>F('.495'),'uncorrected at 64')
    need(F('.9999')*F('.495')-2*F('10.4')*F('.02376')>0 and
         F('.501')-2*F('10.6')*F('.02374')<0,'dephasing bracket')

def run():
    record=signal()
    bounds(record)
    vals={}
    for h in [1,2,3]:
        lo,hi=mode(h)
        vals[str(h)]=dict(delta=pretty((lo,hi)),
            bell_excess=pretty((F('0.495')*lo,F('0.501')*hi),4),
            p_dephasing=pretty((F('10.4')*lo,F('10.6')*hi),4))
    b=record['false_excitation_by_angles']
    ag={}
    for h,dd in vals.items():
        lo,hi=map(F,dd['delta'])
        for a,(x,y) in b.items():
            if F(x)>hi: label='PPT'
            elif F(y)<lo/5: label='NPT'
            else: raise ArithmeticError('angle ambiguity')
            need(label==('PPT' if h=='3' and int(a)<50 else 'NPT'),'transition')
            ag.setdefault(h,[]).append(label)
    record['PPT_by_weight_angles_44_to_64']=ag
    record['weight_at_d=65/8']=vals
    return record

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--save',type=Path)
    args=cli.parse_args()
    record=run()
    if args.save:args.save.write_text(json.dumps(record,indent=2)+'\n',encoding='utf8',newline='\n')
    print('PASS Q6 local calibration, 11 alias checks and 3 Gram slopes',record['dephased'])
