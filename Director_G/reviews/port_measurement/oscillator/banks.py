"""Balanced vacuum multiport with independent false clicks. Arbitrary binary processing."""
from reference_bound import source,test,exclude,Path,json,check,arb
from math import comb
def thin(w):
    return [sum(w[n]*comb(n,k)*4**k/arb(5)**n for n in range(k,len(w))) for k in range(len(w))]
def counts(M,w):
    # Start with all independent dark flags, then add one transmitted excitation at a time.
    p=[arb(comb(M,j))*99**(M-j)/arb(100)**M for j in range(M+1)]
    out=[arb(0)]*(M+1)
    for v in w:
        out=[x+v*t for x,t in zip(out,p)]
        p=[(j*p[j]+((M-j+1)*p[j-1] if j else 0))/M for j in range(M+1)]
    check((sum(out)-sum(w)).contains(0),'signed mass')
    return out
def run():
    X,Y,B,cost,m=source()
    w=thin(m)
    tail=48
    f=arb(99)/100
    cap=sum(abs(v) for v in w)
    # For 48 or more arms the zero/one photon hypotheses alone overlap enough.
    check(w[0]>0 and w[1]<0 and -w[1]>w[0]*tail/100,'dominance at 48')
    large=cap-2*w[0]*(1-f**tail)
    out={}
    for M in range(1,tail):
        v=counts(M,w)
        best=sum(abs(t) for t in v)
        one=sum(v)-2*v[1]
        if M==2:check((one-B).contains(0),'original detector')
        if M==7:
            print('seven',list(map(float,v)),flush=True)
            check(all(((-1 if j in [1,5] else 1)*z)>cost/4 for j,z in enumerate(v)),'signs')
            optimum=best
            orig=one
        else:
            check(best+cost/4<arb('.390655'),'other banks')
        out[M]=dict(best=str(best),one=str(one),negative=[i for i,z in enumerate(v) if z<0])
    check(large+cost/4<arb('.384') and optimum-cost/4>arb('.390666'),'gap')
    print('best',optimum,'tail',large,'ideal count',cap,flush=True)
    below=exclude(22,X,Y,optimum,cost,'1.9965')
    pos=[]
    for L,phase,offset,B,rule in [(23,'0.032',True,optimum,'one or five'),
                                  (24,'0',False,orig,'one'),
                                  (32,'0',False,optimum,'one or five'),
                                  (86,'0',False,optimum,'one or five')]:
        result,val=test(L,arb(phase),X,Y,B,cost,offset)
        check(val>arb('2.00022'),'witness')
        pos.append(dict(**result,rule=rule))
    data=dict(signed_thinned=list(map(str,w)),table=out,final_count_ideal=str(cap),tail_at_48=str(large),
              best=str(optimum),B_error=str(cost/4),upper=below,witnesses=pos)
    Path('banks.json').write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':run()
