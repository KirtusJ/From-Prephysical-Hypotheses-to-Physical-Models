"""Compile an independent clock stencil for the x86-64 integer guest."""
from latch_check import build,np,check,Path
def emit():
    L,_=build(1,0,1/537)
    ids=[(i,j) for i in range(26) for j in range(26)
         if ((i<16 and i//4==3)==(j<16 and j//4==3)) and
            ((i<16 and i%4==3)==(j<16 and j%4==3))]
    ix=[i*26+j for i,j in ids]
    depth=lambda k: 10+min(2,k//4)+min(2,k%4) if k<16 else 25-k
    gauge=np.array([(-1j)**((depth(i)-depth(j))%4) for i,j in ids])
    A=gauge.conj()[:,None]*L[ix,:][:,ix].toarray()*gauge[None,:]*1074
    check(abs(A-A.real.round()).max()<1e-10,'lattice')
    A=A.real.round().astype(int)
    flip=[ids.index((j,i)) for i,j in ids]
    check(np.array_equal(A,A[flip,:][:,flip]),'transpose')
    keep=[i for i,(x,y) in enumerate(ids) if x<=y]
    B=A[keep,:][:,keep].copy()
    for k,i in enumerate(keep):
        if flip[i]!=i:B[:,k]+=A[keep,flip[i]]
    root=keep.index(ids.index((15,15)))
    s=['/* Clock stencil in the symmetric density frame. */','#define M '+str(len(keep)),
       '#define F '+str(root),'static const int mat[][3]={']
    for i,j in zip(*np.nonzero(B)):s.append('{%d,%d,%d},'%(i,j,B[i,j]))
    s.append('};')
    src=Path('meter.c').read_text().replace('/*STENCIL*/','\n'.join(s))
    Path('dwell_guest.c').write_text(src,encoding='ascii',newline='\n')
if __name__=='__main__':emit()
