"""Endpoint constructions, robust costs and random finite-array challenges."""
import math as m
import numpy as np


def require(test, message):
    if not test:
        raise ArithmeticError(message)


def capacity(p,e=0.):
    return (1+max(p+e,m.sqrt(max(0,1-(p-e)**2))))/2


def bound(f,k):
    if f<=k:
        return 0.
    return max(0.,m.sqrt(f-k)-m.sqrt((1-f)*k/f))**2


def main():
    rng=np.random.default_rng(135)
    for p in np.linspace(0,1,1001):
        theta=m.acos(p)
        a=theta/2 if theta<=m.pi/4 else (m.pi/2-theta)/2
        x,y=m.cos(a),m.sin(a)
        first=np.array([x,y])
        second=np.array([x,-y] if theta<=m.pi/4 else [y,x])
        require(abs(first@second-p)<1e-13 and abs(x*x-capacity(p))<1e-13,'construction')
    print('target, absolute tolerance, perfect limit, 99% guarantee')
    for p,e in [(.5,0.),(m.sqrt(.5),0.),(.5,.05),(m.sqrt(.5-.05**2),.05)]:
        k=capacity(p,e)
        print(p,e,1-k,bound(.99,k))
    for e in np.linspace(0,.5,101):
        best=capacity(m.sqrt(.5-e*e),e)
        require(all(capacity(x,e)>=best-1e-13 for x in np.linspace(e,1-e,201)),'balanced')
    # Construct pairs with a controlled temporal fraction f. Do NOT constrain
    # the maximizing label indices to agree from one time to the next.
    cases=changes=0
    for labels in [2,3,8]:
        for f in [.75,.8,.9,.95,.97,.99,.999,1.]:
            for _ in range(150):
                p=rng.uniform()
                frame,_=np.linalg.qr(rng.normal(size=(labels,2)))
                c,e=frame.T
                d=p*c+m.sqrt(1-p*p)*e
                h=rng.normal(size=6)
                h=h/np.linalg.norm(h)
                tail=rng.normal(size=(6,2*labels))
                tail-=np.outer(h,h@tail)
                pair,_=np.linalg.qr(tail.reshape(-1,2))
                u=pair[:,0].reshape(6,labels)
                v=pair[:,1].reshape(6,labels)
                # Interleaving columns retains zero projection on h at every label.
                a=m.sqrt(f)*np.outer(h,c)+m.sqrt(1-f)*u
                b=m.sqrt(f)*np.outer(h,d)+m.sqrt(1-f)*(p*u+m.sqrt(1-p*p)*v)
                w=(np.linalg.norm(h@a)**2+np.linalg.norm(h@b)**2)/2
                loss=1-((a*a).max(axis=1).sum()+(b*b).max(axis=1).sum())/2
                require(abs((a*b).sum()-p)<1e-12 and abs(w-f)<1e-12,'Gram')
                require(loss>=bound(f,capacity(p))-1e-12,'projection bound')
                # All-range proof with the exact overlap displacement.
                require(loss>=max(0,(f-.75-abs(p-.5)/2)/2)**2-1e-12,'truncation bound')
                changes+=int(len(set(np.abs(a).argmax(axis=1)))>1)
                cases+=1
    require(changes>0,'no switching')
    print('array comparisons, varying leading label in arm A',cases,changes)


if __name__=='__main__':
    main()
