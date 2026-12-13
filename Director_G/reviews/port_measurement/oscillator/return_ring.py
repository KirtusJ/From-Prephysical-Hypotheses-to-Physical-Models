"""Closed return models. Run python -IBO return_ring.py beside writing.json."""
import hashlib
import itertools
import json
from math import cos, sin, pi
from pathlib import Path

import numpy as np

TOL = 2.e-11


def check(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


def completions():
    data=Path(__file__).with_name('writing.json').read_bytes().replace(b'\r\n',b'\n')
    old=json.loads(data)
    law=next(z for z in old['triples'] if z['D']==.5 and z['triple']==-.25)
    signs=np.array(list(itertools.product((1,-1),repeat=3)))
    sums=signs.sum(axis=1)
    P=np.array([{3:6,1:3,-1:0,-3:1}[s] for s in sums])/16
    check(np.max(abs(P-law['plus']))<TOL,'prior law')
    I=np.eye(8)
    blank=I[0]
    gates=[]
    for w in [np.sqrt(P),np.sqrt(P[::-1])]:
        t=blank-w
        H=I-2*np.outer(t,t)/(t@t)
        a=blank@w
        b=np.sqrt(1-a*a)
        other=(w-a*blank)/b
        R=I+(a-1)*(np.outer(blank,blank)+np.outer(other,other))
        R+=b*(np.outer(other,blank)-np.outer(blank,other))
        for U in H,R:
            check(np.max(abs(U.T@U-I))<TOL and np.max(abs(U@blank-w))<TOL,'gate')
        check(np.max(abs(H@H-I))<TOL and np.max(abs(R@w-(2*a*w-blank)))<TOL,'action')
        gates.append([H,R])
    table=[]
    for left,right in zip(*gates):
        p,q=blank,blank
        row=[]
        for _ in range(6):
            p,q=left@p,right@q
            row.append(float(p@q))
        table.append(row)
    check(abs(table[0][0]-law['overlap'])<TOL and abs(table[0][1]-1)<TOL
          and abs(table[1][1]-5/16)<TOL,'return')
    return dict(archive=hashlib.sha256(data).hexdigest(),H=table[0],R=table[1])


def lit(j,k):
    # j = valuation of the laps covered by the cell.
    return k % (2 << j) == 1 << j


def first_miss(order,stop):
    for k in range(1,stop+1):
        for p in range(len(order)+1 if k<stop else 1):
            if not any(lit(j,k+int(i<p)) for i,j in enumerate(order)):
                return k,p
    return None


def search(m):
    # Any successful cell covers an odd multiple of a power of two.
    # Replacing it with the pure power covers a superset of its old laps.
    horizon=2**(m-1)
    # Cover at all powers through horizon forces a permutation.
    misses=[first_miss(order,horizon) for order in itertools.permutations(range(m))]
    check(all(v is not None for v in misses),'sweep obstruction')
    guard=[0,*range(1,m-1),0]
    check(first_miss(guard,horizon-1) is None,'bridge')
    return dict(m=m,orders=len(misses),latest_gap=max(misses),guard=guard,
                last_perfect=horizon-1)


def rotations(m):
    levels=[0,*range(1,m-1),0]
    angles=np.pi/np.exp2(np.array(levels)+1)
    L=2**(m-1)
    # Full tensor state on both qutrit branches, not a visibility product.
    states=np.zeros((2,3**m))
    states[:,0]=1
    worst=0.
    loss=[]
    for lap in range(1,L+1):
        for j,t in enumerate(angles):
            for r in range(2):
                U=np.eye(3)
                U[0,0]=U[1+r,1+r]=cos(t)
                U[1+r,0],U[0,1+r]=sin(t),-sin(t)
                view=states[r].reshape((3,)*m)
                view[:]=np.moveaxis(np.tensordot(U,view,axes=(1,j)),0,j)
            live=lap>1 and lap<L or lap==1 and j==m-1
            if live:
                worst=max(worst,abs(states[0]@states[1]),max(states[:,0]**2))
        loss.append(float(states[0]@states[1]))
    check(worst<TOL and abs(loss[-1]-1)<TOL and
          np.max(abs(states[:,1:]))<TOL,'full qutrit rotation')
    # Coherent angle defect localized on slowest cell.
    idx=int(np.argmax(levels))
    faulty=angles.copy()
    faulty[idx]=0
    echo=np.prod(np.cos((L//2)*faulty)**2)
    check(abs(echo-1)<TOL and abs(angles[idx]-pi/L)<TOL,'early revival')
    return dict(cells=m,completed_overlaps=loss,max_live_error=float(worst),
                perturbed_echo_lap=L//2)


def gate_order(m,descending):
    # Verify on every clean-carry input. Cell 0 is least significant.
    N=1<<m
    word=np.arange(N)
    bits=(word[:,None]>>np.arange(m))&1
    carry=np.zeros_like(bits)
    carry[:,0]=1
    holes=[]
    ticks=0
    def observe():
        nonlocal ticks
        ticks+=1
        vacant=np.flatnonzero(bits[1:-1].sum(1)==0)+1
        if len(vacant):
            holes.append((ticks,len(vacant),int(vacant[0])))
    for i in range(m):
        if i<m-1:
            carry[:,i+1]^=carry[:,i]&bits[:,i]
            observe()
        if not descending:
            bits[:,i]^=carry[:,i]
            observe()
    for i in reversed(range(m)):
        if i<m-1:
            carry[:,i+1]^=carry[:,i]&(bits[:,i] if descending else 1-bits[:,i])
            observe()
        if descending:
            bits[:,i]^=carry[:,i]
            observe()
    check(np.all(carry[:,1:]==0) and np.all(carry[:,0]==1),'clean work')
    check(np.all(bits@(1<<np.arange(m))==(word+1)%N),'lap')
    check(ticks==3*m-2 and bool(holes)!=descending,'intermediate blanks')
    return dict(m=m,ticks=ticks,holes=holes,inputs=N)


def coherent(m,delta):
    # Active basis on each branch. Lower-bit error exp(-i delta X)
    # applied just after the ideal low toggle. High toggle errors are excluded.
    N=1<<m
    s=np.zeros(N,dtype=complex)
    s[0]=1
    sample={}
    worst=0.
    top=0.
    for k in range(1,N+1):
        s=np.roll(s,1)
        s=cos(delta)*s-1j*sin(delta)*s[np.arange(N)^1]
        p=abs(s[0])**2
        if k<=N//2:
            worst=max(worst,abs(p-sin(delta)**(2*k)))
            top=max(top,p)
            check(np.max(abs(s[min(2*k+1,N):]),initial=0)<TOL,'speed')
        if k in (1,2,3,N//2,N-1,N):
            sample[str(k)]=float(p)
    check(abs(np.linalg.norm(s)-1)<TOL and worst<TOL,'no-wrap error law')
    return dict(m=m,delta=delta,max_prefix=float(top),samples=sample)

def small_quantum():
    # Full tensor of three qutrits and two clean work qubits.
    # Index digits are little endian. Work bit i stores carry into digit i+1.
    m=3
    R=1<<m
    dim=(3**m)*2**(m-1)
    basis=np.arange(dim)
    data,aux=basis%(3**m),basis//(3**m)
    def orbit(b,delta):
        ops=[]
        def carry(i):
            return 1 if i==0 else (aux>>(i-1))&1
        for i in range(m-1):
            flip=carry(i)&((data//(3**i))%3!=0)
            ops.append(data+3**m*(aux^(flip.astype(int)<<i)))
        sweep=ops.copy()
        for i in reversed(range(m)):
            if i<m-1:
                ops.append(sweep[i])
            digit=(data//(3**i))%3
            ops.append(basis+carry(i)*3**i*b*((digit==0).astype(int)-(digit==b).astype(int)))
        check(all(np.array_equal(g[g],basis) for g in ops),'reversible gates')
        state=np.zeros(dim,complex)
        state[0]=1
        hist=[]
        for _ in range(R):
            for g in ops:
                state=state[g]
                hist.append(state)
            if delta:
                state=cos(delta)*state-1j*sin(delta)*state[ops[-1]]
                hist[-1]=state
            check(np.linalg.norm(state[aux!=0])<TOL,'work cleanup')
        return np.array(hist)
    result={}
    for delta in [0.,.07]:
        left,right=orbit(1,delta),orbit(2,delta)
        overlaps=np.sum(left.conj()*right,axis=1)
        visibility=np.sum(abs(left[:,data==0])**2,axis=1)
        check(np.max(abs(overlaps-visibility))<TOL,'sign subspaces')
        laps=visibility[3*m-3::3*m-2]
        if not delta:
            check(max(visibility[3*m-3:(R-1)*(3*m-2)])<TOL
                  and abs(laps[-1]-1)<TOL,'qudit echo')
        else:
            check(np.max(abs(laps[:4]-np.sin(delta)**(2*np.arange(1,5))))<TOL,'fault')
        result[str(delta)]=laps.tolist()
    return result


def latch(m):
    # Clock tensor latch tensor source tensor possible archive. Pure states.
    N=1<<m
    archive=np.arange(3)
    output=[]
    for drift,flip,copy in [(False,False,False),(False,True,False),
                           (False,False,True),(True,False,False),(True,False,True)]:
        angle=pi/(N-2) if drift else 0.
        state=np.zeros((N,3,2,3),complex)
        q=1/16
        state[0,0,:,0]=[np.sqrt(1-q),1j*np.sqrt(q)]
        step=np.eye(3,dtype=complex)
        step[1:,1:]=[[cos(angle),-1j*sin(angle)],[-1j*sin(angle),cos(angle)]]
        rows=[]
        for t in range(1,N+1):
            state=np.roll(state,1,axis=0)
            # Same position-controlled operation on every lap.
            for b in range(2):
                swap=[0,1,2]
                swap[0],swap[1+b]=1+b,0
                state[:2,:,b,:]=state[:2,:,b,:][:,swap,:]
            state[2:]=np.einsum('ij,tjba->tiba',step,state[2:])
            if t==N//2:
                if flip:
                    state=state[:,:,::-1,:].copy()
                if copy:
                    for c in range(3):
                        state[:,c,:,:]=state[:,c,:,:][:,:,(archive-c)%3]
            here=state[t%N]
            check(abs(np.linalg.norm(here)-1)<TOL,'clock and normalization')
            a,b=here[:,0,:],here[:,1,:]
            match=float(np.linalg.norm(a[1])**2+np.linalg.norm(b[2])**2)
            vacant=float(np.linalg.norm(here[0])**2)
            vis=float(abs(np.vdot(a,b))/np.sqrt(q*(1-q)))
            if t<N:
                check(vis<TOL and vacant<TOL,'stored orthogonality')
                expected=cos((t-1)*angle)**2
                if flip and t>=N//2:
                    expected=1-expected
                check(abs(match-expected)<TOL,'fixed read')
            else:
                check(abs(vis-int(not (copy or flip)))<TOL,'echo control')
                check(abs(vacant-int(not flip))<TOL,'returned latch')
            if t in (1,N//4,N//2,3*N//4,N-1,N):
                rows.append(dict(lap=t,fixed_matches_present_branch=match,
                                 blank=vacant,visibility=vis))
        output.append(dict(drift=drift,source_flip=flip,archive=copy,probes=rows))
    return output


def drift_bounds():
    # Independent two-state unitary samples with unconstrained phases.
    rng=np.random.default_rng(121226)
    trials=64
    n=254
    step=0.004
    worst=0.
    for _ in range(trials):
        W=np.eye(2,dtype=complex)
        ps=[1.]
        for j in range(n):
            t=rng.uniform(0,step)
            a,b=cos(t)*np.exp(1j*rng.uniform(-pi,pi)),sin(t)*np.exp(1j*rng.uniform(-pi,pi))
            W=np.array([[a,b],[-b.conjugate(),a.conjugate()]])@W
            ps.append(abs(W[0,0])**2)
        # Opposite sign errors land in different leftover states.
        L=np.array([W[0,0],0,W[1,0]])
        R=np.array([W[1,1],W[0,1],0])
        vis=min(1.,abs(np.vdot(L,R)))
        check(abs(vis-ps[-1])<TOL,'endpoint identity')
        idx=np.arange(n+1)
        cap=np.minimum(np.minimum(step*idx,pi/2),np.arccos(np.sqrt(vis))+(n-idx)*step)
        worst=max(worst,float(max(np.cos(cap)**2-ps)))
    check(worst<TOL,'speed bound')
    return dict(steps=n,trials=trials,step_limit=step,max_violation=worst,
                midpoint_guarantee=cos((n//2)*step)**2)


def run():
    out=dict(previous=completions(),coverage=[search(m) for m in range(3,9)],
             full_rotations=rotations(6),
             gates={str(m):[gate_order(m,d) for d in (True,False)] for m in [3,6,12,16]},
             faults=[coherent(12,d) for d in [.01,.07,.2]],full_counter=small_quantum(),latch=latch(8),drift=drift_bounds())
    print(out['previous'])
    print(out['faults'][1])
    print(out['gates']['16'][1]['holes'][:3])
    Path('return_ring.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')


if __name__=='__main__':
    run()
