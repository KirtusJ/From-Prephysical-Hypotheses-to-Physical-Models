"""Exact inertia of cos(tau) using unnormalised integer walk matrices over Z[sqrt(3)]."""
# Represent a+b sqrt(3) by its two integer coefficients.
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def mul(x,y):return (x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def div(x,y):
    a,b=mul(x,(y[0],-y[1]))
    d=y[0]**2-3*y[1]**2
    assert d and a%d==0 and b%d==0
    return (a//d,b//d)
def sign(x):
    a,b=x
    if a*b>=0: return (a+b>0)-(a+b<0)
    return ((a>0)-(a<0))*((a*a>3*b*b)-(a*a<3*b*b))
def rot(v,c,z):
    a,b=v
    return (sub(mul(c,a),mul(z,b)),add(mul(z,a),mul(c,b)))
unit=(1,0)
zero=(0,0)
root=(0,1)
def column(i,n):
    v=[(unit if 2*j==i else zero,unit if 2*j+1==i else zero) for j in range(n)]
    v=[rot(w,unit,root) for w in v]
    v=[(v[j-1][0],v[j][1]) for j in range(n)]
    v=[rot(w,unit,(0,-1)) for w in v]
    v=[(v[j][0],v[(j+1)%n][1]) for j in range(n)]
    v=[rot(w,root,(1 if j<n//2 else -1,0)) for j,w in enumerate(v)]
    return [a for w in v for a in w]
def gram_inertia(n,p,q):
    w=[column(i,n) for i in range(2*n)] # columns of 8 W
    size=len(w)
    for i in range(size):
        for j in range(i+1):
            entry=zero
            for x,y in zip(w[i],w[j]):entry=add(entry,mul(x,y))
            assert entry==((64 if i==j else 0),0)
    A=[[sub(mul((q,0),add(w[i][j],w[j][i])),(16*p if i==j else 0,0))
        for j in range(size)] for i in range(size)]
    prev=unit
    signs=[]
    for k in range(size):
        pivot=A[k][k]
        assert sign(pivot)!=0
        signs.append(sign(pivot)*sign(prev))
        for i in range(k+1,size):
            for j in range(i,size):
                A[i][j]=A[j][i]=div(sub(mul(pivot,A[i][j]),mul(A[i][k],A[k][j])),prev)
        prev=pivot
    return signs
if __name__=="__main__":
    for p,q in ((7,8),(9999999,10000000)):
        signs=gram_inertia(20,p,q)
        print(p,q,signs.count(1),signs.count(-1))
        assert signs.count(1)==2
    for n in (8,12,16,24,32,40):
        assert gram_inertia(n,7,8).count(1)==2
    print("Exactly two modes above 7/8 for each of the seven tested widths.")
