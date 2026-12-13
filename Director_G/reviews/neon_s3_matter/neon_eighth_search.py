"""All (magnetic, electric) exponent pairs through depth three, in Z[zeta8]."""
import numpy as np
C=np.array([[1,1,2],[1,1,-1],[1,-1,0]])
ci=C.T*np.array([1,2,3])
def rotate(v,k):
    k=k%8
    out=np.roll(v,k%4,axis=-1)
    out[...,:k%4]*=-1
    return -out if k>=4 else out
def search(factor):
    v=np.zeros((1,3,4),dtype=np.int64);v[0,0,0]=1
    for depth in range(1,4):
        amps=np.einsum('ab,sbc->sac',C,v)
        nexts=[]
        for k in range(8):
            y=amps.copy()
            y[:,1]=rotate(y[:,1],3*k);y[:,2]=rotate(y[:,2],2*k)
            y=np.einsum('ab,sbc->sac',ci,y)
            for j in range(8):
                w=y.copy()
                w[:,1]=rotate(y[:,1],2*factor*j);w[:,2]=rotate(y[:,2],factor*j)
                nexts.append(w)
        previous_v=v
        v=np.concatenate(nexts)
        a,b,c,d=v[:,1].T
        # |a+b*z+c*z^2+d*z^3|^2 = A + sqrt(2)*B
        A=a*a+b*b+c*c+d*d
        B=a*b+b*c+c*d-a*d
        den=36**depth
        assert not np.any((2*A==den)&(B==0))
        prob=(A+B*np.sqrt(2))/den
        idx=np.argmin(abs(prob-.5))
        print(factor,depth,len(v),np.min(abs(prob-.5)))
        if depth==3:
            z=np.exp(-1j*np.pi/4)**np.arange(4)
            close=np.isclose(abs(prob-.5),abs(prob[idx]-.5),rtol=0,atol=1e-12)
            amps=v[close]@z/6**depth
            print("closest with arbitrary relative-phase alignment",np.max((abs(amps[:,0])+abs(amps[:,1]))**2/2))
            allamps=v@z/6**depth
            if factor==1:
                # All shorter words are included by padding with identity pairs.
                numerators=np.unique(v.reshape(-1,12),axis=0)
                previous=len(np.unique(previous_v.reshape(-1,12),axis=0))
                print("distinct amplitude vectors, new since previous",len(numerators),len(numerators)-previous)
            print("best equal-phase target anywhere",np.max(abs(allamps[:,0]+allamps[:,1])**2/2))
            print("fidelity range among closest",np.min(abs(amps[:,0]+amps[:,1])**2/2),np.max(abs(amps[:,0]+amps[:,1])**2/2))
if __name__=='__main__':
    search(1) # effective electric clock in the character basis
    search(4) # elementary link angle n*pi/4 on each of four links
