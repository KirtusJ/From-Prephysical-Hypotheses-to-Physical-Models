"""Seven-step zero-field audit of time/direction writes with one local exception."""
from itertools import product
from math import comb
import numpy as np

def schedules(prefix=(), rank=0):
    if len(prefix)==6:
        yield prefix
        return
    # An unused independent vector may be named the next basis vector.
    for v in range((1<<rank)+int(rank<3)):
        yield from schedules(prefix+(v,),rank+int(v==1<<rank))

def main():
    words=np.array(list(product((1,-1),repeat=7)))
    pos=words.cumsum(axis=1)
    ends=(pos[:,-1]+7)//2
    rail=(words[:,-1]==1).astype(int)
    sign=1-2*((((words[:,:-1]==-1)&(words[:,1:]==-1)).sum(axis=1))%2)
    target=[comb(7,k) for k in range(8)]
    edits=[np.zeros(128,dtype=int)]
    for tick in range(1,6):
        for a in (1,-1):
            for x in sorted(set(pos[words[:,tick]==a,tick])):
                event=(words[:,tick]==a)&(pos[:,tick]==x)
                edits.extend(mask*event for mask in range(1,8))
    edits=np.array(edits)
    offset=np.arange(len(edits))[:,None]*128
    checked=0
    for masks in schedules():
        tags=np.bitwise_xor.reduce((words[:,:6]==-1)*masks,axis=1)
        index=offset+ends*16+rail*8+(tags^edits)
        # All values are exact signed integers. Each readout cell has at
        # most 128 contributing paths, so int32 also suffices after squaring.
        amps=np.zeros(len(edits)*128,dtype=np.int32)
        np.add.at(amps,index.ravel(),np.broadcast_to(sign,index.shape).ravel())
        probabilities=(amps.reshape(-1,8,16)**2).sum(axis=2)
        assert not np.any(np.all(probabilities==target,axis=1)),masks
        checked+=1
    assert checked==2110
    print(checked,'base schedules;',len(edits),'choices per base, including no exception')

if __name__=='__main__':
    main()
