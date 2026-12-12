"""G6 candidate ontology — givens and stipulations. Read Arend et al. Fig. 4 source archive (Edmond, DOI 10.17617/3.DQ5RQC).

Pass the original Fig 4.zip. Dependencies NumPy and SciPy. No MATLAB runtime.
"""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from struct import unpack_from
from zipfile import ZipFile
import argparse
import json
import numpy as np
from scipy.io import loadmat

ARCHIVE_SHA256 = 'c1b13637d4b35ec3ea8a9420cd537cd21d61d895c9e7a50700d871d8b96a8f2b'

def read_table(mat, header):
    # The Matlab 5 MCOS FileWrapper is a nested MAT matrix in the saved
    # workspace. Load just its first matrix; a second anonymous workspace
    # would otherwise overwrite the first anonymous matrix in scipy.io.
    raw=mat['__function_workspace__'].tobytes()
    kind,size=unpack_from('<II',raw,8)
    if raw[:4]!=b'\x00\x01IM' or kind!=14:
        raise ValueError('Unsupported MATLAB v5 workspace layout')
    nested=BytesIO(header[:116]+bytes(8)+raw[:4]+raw[8:16+size])
    wrapper=loadmat(nested)['__function_workspace__'][0,0]['MCOS'][0]
    # SciPy 1.18 names the opaque fields; older readers expose s0,s1,s2,arr.
    fields=[wrapper[name] for name in wrapper.dtype.names]
    if not any(isinstance(f,(str,bytes)) and f in ('FileWrapper__',b'FileWrapper__') for f in fields):
        raise ValueError('Missing MATLAB table file wrapper')
    objects=fields[-1].ravel()
    cols=objects[2].ravel()
    names=[name.item() for name in objects[7].ravel()]
    table={k:v.ravel() for k,v in zip(names,cols,strict=True)}
    if len(names)!=int(objects[6].item()) or len(set(names))!=len(names):
        raise ValueError('Inconsistent column header')
    n=int(objects[4].item())
    if n!=707140 or any(len(x)!=n for x in table.values()):
        raise ValueError('Inconsistent row count')
    for channel in (1,3):
        if not np.array_equal(table[f't_rel_{channel}'],table['cToA']-table[f'tdc_{channel}']):
            raise ValueError('Relative time origin changed')
    return table

def sum_counts(a):
    if not np.issubdtype(a.dtype,np.integer) or a.min()<0:
        raise ValueError('Expected nonnegative integer counts')
    return int(a.sum(dtype=np.uint64))

def read(path):
    archive=Path(path).read_bytes()
    if sha256(archive).hexdigest()!=ARCHIVE_SHA256:
        raise ValueError('Archive digest mismatch')
    with ZipFile(BytesIO(archive)) as z:
        data=z.read('Fig 4/data_fig4_reduced.mat')
    mat=loadmat(BytesIO(data))
    table=read_table(mat,data)
    q=mat['ar_q'].ravel()
    if list(q)!=list(range(-11,12)): raise ValueError('Unexpected q axis')
    grouped={}
    for label,columns,suffix in [('all',np.arange(mat['ar_Ne_E'].shape[1]),''),
        ('m1',mat['sel_px_N1'].astype(int).ravel()-1,'_N1'),
        ('m2',mat['sel_px_N2'].astype(int).ravel()-1,'_N2')]:
        # Repeats Fig_4_Zenodo.m, lines 209-216, and SI for m2.
        h,a,b=[sum_counts(mat[k][:,columns]) for k in
               ('ar_Ne_E','ar_NeA_E','ar_NeB_E')]
        ab=sum_counts(mat['ar_NeAB_q'+suffix][:,q==0])
        grouped[label]=dict(H=h,HA=a,HB=b,HAB_q0=ab,g2_q0=h*ab/(a*b),
                            xor_per_H_under_binary_count_interpretation=(a+b-2*ab)/h)
    A=1e9*np.abs(table['t_rel_1'])
    B=1e9*np.abs(table['t_rel_3'])
    if A.max()>=100 or B.max()>=100: raise ValueError('Different reduced sample')
    rows=(table['cx']>123)&(table['cx']<143)
    # Convert the signed t_rel = electron - detector in the file to the
    # paper's detector - electron convention. A fixed lower edge yields
    # nested offline timing intervals. They still refer to nearest tags.
    a_signed=-1e9*table['t_rel_1'][rows]
    b_signed=-1e9*table['t_rel_3'][rows]
    endpoints=[-2,0,2,4]
    nearest_signed_counts=[[int(np.count_nonzero((a_signed>=-4)&(a_signed<a)&
                  (b_signed>=-4)&(b_signed<b))) for b in endpoints] for a in endpoints]
    # These are centered window half-widths on stored nearest events.
    # The figures' raw stream and active hardware deadlines are absent.
    A,B=A[rows],B[rows]
    widths=[1,2,4,8]
    hist=[[int(np.count_nonzero((A<a)&(B<b))) for b in widths] for a in widths]
    marg=lambda x:[int(np.count_nonzero(x<v)) for v in widths]
    return dict(discrete_author_counts=grouped,
                reduced_m1=dict(retained_rows=len(A),widths_ns=widths,A=marg(A),B=marg(B),
                                both=hist,signed_nearest_start_ns=-4,signed_upper_ns=endpoints,
                                signed_nearest_both=nearest_signed_counts,naive_both_at_2p6ns=int(((A<2.6)&(B<2.6)).sum())))
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('zip',type=Path)
    print(json.dumps(read(parser.parse_args().zip),indent=2))
