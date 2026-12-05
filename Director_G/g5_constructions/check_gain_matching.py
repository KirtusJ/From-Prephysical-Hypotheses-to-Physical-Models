"""Replay of the integer-sheet matching schedule on both carriers."""
import cmath
import math
from fractions import Fraction


def nearest(real):
    return math.floor(real+Fraction(1,2))


def distance(u,v):
    return math.sqrt(sum(abs(x-y)**2 for x,y in zip(u,v,strict=True)))


def matching(v, offset, relative):
    n=len(v)
    out=v[:]
    for x in range(offset,n,2):
        y=(x+1)%n
        mean=(v[x]+v[y])/2
        diff=(v[x]-v[y])/2
        out[x],out[y]=mean+relative*diff,mean-relative*diff
    return out


def encode(v,m):
    return [[math.sqrt(2/m)*(w*cmath.exp(-2j*math.pi*s/m)).real
             for s in range(m)] for w in v]


def sheet_matching(rows,offset):
    # H, inverse unit shift on its difference output, H. The two H
    # normalizations multiply to 1/2. Use address rows, with no Fourier calls.
    out=rows[:]
    for x in range(offset,len(rows),2):
        y=(x+1)%len(rows)
        sums=[a+b for a,b in zip(rows[x],rows[y])]
        diffs=[a-b for a,b in zip(rows[x],rows[y])]
        shifted=diffs[1:]+diffs[:1]
        out[x]=[(a+b)/2 for a,b in zip(sums,shifted)]
        out[y]=[(a-b)/2 for a,b in zip(sums,shifted)]
    return out


def flight(m):
    n,h=16,0.8
    a=2*math.pi/n
    phase=2*math.pi/m
    dt=phase*a*a/h
    count=round(1/dt)
    potential=[math.cos(j*a) for j in range(n)]
    slopes=[nearest(m*(a/h)**2*v) for v in potential]
    state=[complex(1/math.sqrt(n))]*n
    source=state[:]
    ideal=state[:]
    real=encode(state,m) if m==16 else None
    for t in range(1,count+1):
        angle=cmath.exp(-1j*phase)
        for parity in (0,1):
            state=matching(state,parity,angle)
            ideal=matching(ideal,parity,angle)
            if real is not None:
                real=sheet_matching(real,parity)
        gains=[nearest(Fraction(t*b,m))-nearest(Fraction((t-1)*b,m))
               for b in slopes]
        state=[w*cmath.exp(-1j*phase*g) for w,g in zip(state,gains)]
        ideal=[w*cmath.exp(-1j*dt*v/h) for w,v in zip(ideal,potential)]
        if real is not None:
            real=[[row[(s+g)%m] for s in range(m)] for row,g in zip(real,gains)]
    err=distance(state,ideal)
    static_err=distance(source,ideal)
    if real is not None:
        expected=encode(state,m)
        actual_diff=math.sqrt(sum(distance(u,v)**2 for u,v in zip(expected,real)))
        if actual_diff>1e-12:
            raise ValueError(("sheet intertwiner",actual_diff))
    if any(nearest((a/h)**2*v)!=0 for v in potential):
        raise ValueError("static control changed")
    bound=math.pi/m+count*(4*math.pi/m)*abs(1-angle)+count*dt*h/(2*a*a*m)
    if err>bound+1e-12:
        raise ValueError(("error bound",err,bound))
    positive_cos=[j for j in range(n) if j<=3 or j>=13]
    def bin_mass(v):
        return sum(abs(v[j])**2 for j in positive_cos)
    measured=[bin_mass(v) for v in (ideal,state,source)]
    if m==512 and not (abs(measured[0]-measured[1])<0.003 and abs(measured[0]-measured[2])>0.06):
        raise ValueError(("terminal bin",measured))
    print(m,count,err,static_err,bound,*measured)
    return err,static_err


def walsh(v):
    out=v[:]
    stride=1
    while stride<len(out):
        for i in range(0,len(out),2*stride):
            for j in range(i,i+stride):
                x,y=out[j],out[j+stride]
                out[j],out[j+stride]=x+y,x-y
        stride*=2
    return out


def source_control():
    # Explicit path numerators after Walsh preparation, signed selection and
    # Walsh uncomputation. Evaluate all read ports, not just the herald.
    for m, z in ((4,[1]),(8,[1,0,1j,-0.5])):
        n,L=len(z),16
        norm2=sum(abs(a)**2 for a in z)
        amplitudes=[]
        total=success=0
        for a in z:
            row=[]
            for sheet in range(m):
                target=(a*cmath.exp(-2j*math.pi*sheet/m)).real
                plus=nearest(L*(1+target)/2)
                branches=[0]*(m*L)
                for b in range(L):
                    branches[sheet*L+b]=1 if b<plus else -1
                outputs=walsh(branches)
                total+=sum(x*x for x in outputs)
                row.append(outputs[0])
                success+=outputs[0]**2
            amplitudes.append(row)
        denominator=n*(m*L)**2
        if total!=denominator:
            raise ValueError("unaccounted source branches")
        p=Fraction(success,denominator)
        normalized=[[amp/math.sqrt(success) for amp in row] for row in amplitudes]
        want=encode([a/math.sqrt(norm2) for a in z],m)
        err=math.sqrt(sum(distance(u,v)**2 for u,v in zip(normalized,want)))
        relative=math.sqrt(2*n/norm2)/L
        if err>2*relative or (m==4 and (p!=Fraction(1,8) or err>1e-12)):
            raise ValueError(("source normalization",p,err))
        print("source",n,m,"herald",p,"vector error",err,
              "marked sheet fraction",Fraction(2,m))


if __name__=='__main__':
    source_control()
    for m in (16,32,64,128,256,512):
        err,bad=flight(m)
    if not err<0.025<0.5<bad:
        raise ValueError("dither and static control insufficiently separated")
