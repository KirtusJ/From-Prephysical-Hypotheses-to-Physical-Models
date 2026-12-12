"""Exact forward light-cone recursion, with the common i^n2 phase removed at pi flux."""
def returns(steps,pi_flux=True):
    zero=(0,0,0)
    state={(0,0):(1,0,0)}
    results=[]
    for t in range(steps):
        nxt={}
        for (na,nb),amps in state.items():
            nc=t-na-nb
            sign=-1 if pi_flux and (na-nc)%2 else 1
            twice=2*sum(amps)
            for rail,(x,y,phase) in enumerate(((na+1,nb,1),(na,nb+1,sign),(na,nb,sign))):
                value=phase*(twice-3*amps[rail])
                if value:
                    nxt.setdefault((x,y),[0,0,0])[rail]=value
        state=nxt
        n=t+1
        if n%3==0:
            numer=sum(v*v for v in state.get((n//3,n//3),zero))
            denom=9**n
            assert sum(sum(a*a for a in v) for v in state.values())==denom
            results.append((n,numer,denom))
    return results
if __name__=='__main__':
    for n,a,d in returns(120):
        print(n,repr(a/d))
