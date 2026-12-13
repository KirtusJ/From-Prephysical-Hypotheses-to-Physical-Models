"""Second residual certificate on the unchanged trajectory.
Refine only the generator coefficients. Reuse the exact endpoint bits."""
from ramp import M,N,K,U,D,move,turn,edge,ceiling_norm,np,math,Path,check,json,hashlib
F=1<<10
def extra(n,num,den):
    hi=edge(n,num,den)
    allbits=[math.isqrt((D*F//128*num)**2*j//(2*den*den)) for j in range(1,n+1)]
    diff=np.array(allbits,dtype=np.int64)-F*hi
    check(diff.min()>=0 and diff.max()<F,'low limbs')
    return hi,diff
def audit():
    z=np.load('path.npz',allow_pickle=False)['coeff']
    check(z.dtype==np.int64 and z.shape==(202,K+1,M,N,2),'data type')
    check(-U<=int(z.min()) and int(z.max())<=U,'state range')
    x,dx=[v[:,None,None] for v in extra(M,5,2)]
    y,dy=[v[None,:,None] for v in extra(N,16,5)]
    i,j=np.indices((M+1,N+1))
    diag=((i+2*j+2*((i+j)%2))*(D//64))[...,None]
    check(max(x.max(),y.max())<D//4 and diag.max()<3*D,'generator')
    check((K+11)*D*U<2**63 and (2**51+12*U)*F<2**63,'arithmetic range')
    endpoint=np.zeros((M,N,2),np.int64); endpoint[0,0,0]=U
    total=0; old_cost=0;peak=0
    for step,coeff in enumerate(z):
        check(np.array_equal(endpoint,coeff[0]),'continuity')
        p=np.zeros((K+3,M+1,N+1,2),np.int64)
        p[:K+1,:M,:N]=coeff
        b=2 if step<201 else 1
        slope=int(step>=200)
        prev=np.zeros_like(p[0]);prev2=np.zeros_like(p[0])
        for n in range(K+2):
            a=p[n];m=move(a,x,y);l=move(a,dx,dy)
            high=(n+1)*D*p[n+1]-turn(a,diag)-b*m+slope*prev
            peak=max(peak,int(np.abs(high).max()))
            check(peak<2**51,'shift overflow')
            r=F*high-b*l+slope*prev2
            norm=ceiling_norm(a)
            old_cost+=(ceiling_norm(high)+8*norm+n)//(n+1)
            total+=(ceiling_norm(r)+8*norm+n)//(n+1)
            prev=m;prev2=l
        endpoint=coeff.sum(0)
    check(np.array_equal(endpoint,np.load('endpoint.npy',allow_pickle=False)),'endpoint')
    check(old_cost==37042057003483,'coarse comparison')
    out=dict(cost=total,denominator=F*D*U,error=total/(F*D*U),max_high=peak,
             path_hash=hashlib.sha256(z.tobytes()).hexdigest(),endpoint_hash=hashlib.sha256(endpoint.tobytes()).hexdigest())
    print(out,flush=True)
    Path('tight.json').write_text(json.dumps(out,indent=2)+'\n')
    return endpoint,out
if __name__=='__main__':audit()
