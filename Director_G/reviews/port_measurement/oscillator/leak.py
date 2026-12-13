"""Full nonsignaling table and an adversarial classical implementation with a one-bit branch."""
from evolve import np,check,Path,json,basis
from itertools import product
c=np.load('evolution.npy')[-1]
c=c/np.linalg.norm(c)
q=(np.arange(2048)-1023.5)/64
u=basis(q,len(c)).T
m=np.indices(c.shape).sum(0)%2
meanZ=float((abs(c)**2*(1-2*m)).sum())
p=-np.pi/10
f=lambda k:np.exp(-k*k/200)
mom=(9*f(p)*np.sin(p*q)+f(3*p)*np.sin(3*p*q))/8
pos=(9*f(10)*np.cos(10*q)-f(30)*np.cos(30*q))/8
U,V=[u@(c*(m==j)) for j in range(2)]
W,T=[u@(((-1j)**np.arange(len(c)))[:,None]*c*(m==j)) for j in range(2)]
A=float(mom@(2*(W.conj()*T).real.sum(1))/64)
B=float(pos@(abs(U)**2-abs(V)**2).sum(1)/64)
mb=float(pos@(abs(U)**2+abs(V)**2).sum(1)/64)
def law(i,j,a,b):
    sign=(-1)**(i*j)
    return (1+a*(-1)**i*meanZ/np.sqrt(10)+b*j*mb+a*b*sign*(3*A if not j else B)/np.sqrt(10))/4
t=(3*A+B)/np.sqrt(10)-1
weights=[]
for a,b,c,d in product([-1,1],repeat=4):
    loses=[(i,j) for i,j in product(range(2),repeat=2) if (a,b)[i]*(c,d)[j]!=(-1)**(i*j)]
    if len(loses)!=1:continue
    i,j=loses[0]
    weights.append(([a,b,c,d],float(law(i,j,(a,b)[i],(c,d)[j]))))
check(len(weights)==8 and min(w for _,w in weights)>0 and abs(sum(w for _,w in weights)+t-1)<1.e-12,'probabilities')
err=[]
for i,j in product(range(2),repeat=2):
    for a,b in product([-1,1],repeat=2):
        actual=sum(w for v,w in weights if v[i]==a and v[j+2]==b)
        if a*b==(-1)**(i*j):actual+=t/2
        err.append(abs(actual-law(i,j,a,b)))
check(max(err)<1.e-13,'classical replay')
out=dict(normalized_endpoint=True,A=A,B=B,Z=meanZ,position_mean=mb,
         fraction_one_bit=float(t),local_weights=weights,max_cell_error=float(max(err)))
Path('leak.json').write_text(json.dumps(out,indent=2)+'\n')
print(t,max(err))
