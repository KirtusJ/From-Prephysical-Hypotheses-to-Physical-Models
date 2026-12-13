"""Joint total-wall-number protocol. Fourier project only the total initial number."""
import argparse
import numpy as np
from pump.pump import Pump


def blocks(model,ticks,direction):
    wall=np.repeat(model.wall,2)
    initial=model.start
    a=initial*(~wall)[None,:,None]
    b=initial*wall[None,:,None]
    def gram(v,w):
        return v.conj().transpose(0,2,1)@w
    pop=gram(b,b)
    q0=np.trace(pop,axis1=1,axis2=2).real.sum()
    for t in range(ticks):
        k=model.momenta+direction*2*np.pi*(t+.5)/(model.lx*ticks)
        u=model.at(k)[:,:2*model.ls]
        a,b=u@a,u@b
    a,b=a[:,wall],b[:,wall]
    aa,bb,ab=gram(a,a),gram(b,b),gram(a,b)
    measured=np.trace(aa+bb,axis1=1,axis2=2).real.sum()-q0
    coherent=measured+2*np.trace(ab,axis1=1,axis2=2).real.sum()
    return pop,aa,bb,ab,measured,coherent


def histogram(model,ticks,direction):
    pop,aa,bb,ab,mean,coherent=blocks(model,ticks,direction)
    rank=model.lx*model.ls
    us=np.exp(2j*np.pi*np.arange(rank+1)/(rank+1))[:,None,None]
    vals=[]
    # The other half of the characteristic function follows by conjugation.
    for j in range(rank+1):
        z=np.exp(2j*np.pi*j/(2*rank+1))
        cond=np.ones(len(us),complex)
        for p,A,B,C in zip(pop,aa,bb,ab):
            base=np.eye(model.ls)+(1/z-1)*p+(z-1)*(A+B/z)
            mat=base+(z-1)*(us*C/z+us.conj()*C.conj().T)
            cond*=np.linalg.det(mat)
        vals.append(cond.mean())
    f=np.r_[vals,np.conj(vals[1:][::-1])]
    prob=np.fft.fft(f).real/len(f)
    ds=np.r_[np.arange(rank+1),np.arange(-rank,0)]
    assert prob.min()>-1e-11 and abs(prob.sum()-1)<1e-10
    assert abs(prob@ds-mean)<1e-7
    return ds,prob,mean,coherent


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--direction',type=int,default=1)
    parser.add_argument('--width',type=int,default=20)
    parser.add_argument('--circumference',type=int,default=12)
    parser.add_argument('--ticks',type=int,default=120)
    args=parser.parse_args()
    model=Pump(args.circumference,args.width)
    ds,p,m,c=histogram(model,args.ticks,args.direction)
    print("coherent and two-read means",c,m,"variance",p@((ds-m)**2))
    print("P(-1), P(0), P(1), P(negative)",p[-1],p[0],p[1],p[ds<0].sum())
