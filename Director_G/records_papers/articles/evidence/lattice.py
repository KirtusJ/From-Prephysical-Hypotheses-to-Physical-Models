"""Decode the captured PCP-OS lattice and verify every displayed cell on the host."""
from pathlib import Path
import numpy as np
import re
path=Path(__file__).resolve().parent
def need(ok,what):
    if not ok: raise ArithmeticError(what)
def replay():
    t=(path/'film_results.txt').read_text(encoding='utf8').splitlines()
    need(len(t)==1931 and '52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550' in t[0]
         and '95aa77dce59af8f513cc885664702c5a9190daa353e7057805b818240b9a3ec6' in t[1]
         and t[-1].startswith('Research ended DONE: exit 0 after '),'guest')
    out=np.empty((4,2,241,64),dtype=np.uint8)
    for i,line in enumerate(t[2:-1]):
        need(line.startswith('FILM '),'missing row')
        j,b,n,*w=map(int,line.split()[1:])
        need((j*2+b)*241+n==i and 0<=j<4 and b in (0,1) and 0<=n<241 and len(w)==4 and all(0<=x<65536 for x in w),'index')
        out[j,b,n]=[(x>>k)&1 for x in w for k in range(16)]
    x=np.arange(-360,360)
    grid=np.empty((4,2,241,len(x)),dtype=np.uint8)
    for h,m in enumerate([(2,15,0),(-1,78,23),(-5,1395,470),(-5,1555,194)]):
        for b in range(2):
            # Code the nonlinear term by the decimal elementary truth table.
            a=grid[h,b]
            for r,mask in enumerate((38,11)):
                a[r]=(mask>>(x%6))&1
                for start,f,g in [m,(20,15,0),(2,b,0)]:
                    for k in range(12):
                        a[r,360+start+k]^=([f,g][r]>>k)&1
            for n in range(2,241):
                y=a[n-1]
                q=4*np.roll(y,1)+2*y+np.roll(y,-1)
                a[n]=a[n-2]^((54>>q)&1)
    need(np.array_equal(out,grid[:,:,:,320:384]),'guest/host cell mismatch')
    need(np.array_equal(out[:,0,0,42],[0,0,1,1]),'source')
    for n in (30,240):
        need(not out[:,0,n,49].any() and np.array_equal(out[:,1,n,49],[0,1,0,1]),'outputs')
    for n in range(241):
        k=-13 if n>=30 else 5
        need((grid[:,0,n,360+k:]==grid[0,0,n,360+k:]).all(),'passive region')
    need(np.any(out[1:,0,30:32,26]!=out[0,0,30:32,26],axis=1).all(),'one more site')
    need(np.array_equal(out[:,0,30:32,26],[[0,0],[1,1],[1,0],[0,1]]),'boundary code')
    need((out[:,0,32:,26]==out[0,0,32:,26]).all(),'late window')
    print('PASS PCP-OS 1928 rows,',out.size,'cells. Independent rule 54 lookup matches every displayed bit.')
    return out

def masks():
    # Integer offsets from the bare evolving periodic pair at rows 54..67.
    # At 54 the extra mask starts at -32. Use the fixed interval [-44,-14].
    x=np.arange(-120,120)
    def train(left=0,right=0):
        a=np.zeros((14,240),dtype=np.uint8)
        for t,(m,b) in enumerate(zip((38,11),(left,right))):
            a[t]=(m>>(x%6))&1
            for i in range(7):a[t,120-32+i]^=(b>>i)&1
        for t in range(2,14):
            y=a[t-1]
            a[t]=a[t-2]^y^(np.roll(y,1)|np.roll(y,-1))
        return a
    background=train()
    tt=[]
    for left,right in [(64,64),(98,47),(42,107)]:
        a=train(left,right)^background
        need((a[12:]==np.roll(a[:2],-6,axis=1)).all(),'shift')
        need(not a[:,:76].any() and not a[:,107:].any(),'support')
        tt.append([sum(int(v)<<i for i,v in enumerate(line[76:107])) for line in a])
    return np.array(tt).T
if __name__=='__main__':
    replay()
    for i,w in enumerate(masks()):print(i,*w)
