"""Integer residual for the complex (conditioned) off-diagonal probe block."""
from dwell import tilt,np,D,json,Path,check
U=2**45
h=32
J=22
def run():
    G=tilt(40)
    check(G.dtype==np.int64 and int(abs(G).sum(axis=1).max())*3*U<2**63-10**9,'stencil')
    z=np.zeros(2*D,dtype=np.int64);z[D-1]=U
    e=0;rows=[]
    for j in range(h*1000+1):
        if j%(h*10)==0:
            rows.append([j//h,int(z[D-1]),int(z[-1]),e])
        if j==h*1000:break
        b=z.copy()
        for n in range(1,J+1):
            check(int(abs(z).max())<=3*U,'range')
            z=(G@z+537*h*n)//(1074*h*n)
            b+=z
        # Generator bound <64. ||unvec(v)||_1 <= sqrt(26*760) max limb.
        e+=71*J+(284*int(abs(z).max())+J)//(J+1)
        z=b
    check(e*500000<U,'budget')
    ref=next(x['series'] for x in json.loads(Path('dwell.json').read_bytes())['frequencies'] if x['omega']==40)
    dx=max(max(abs(x/U-a),abs(y/U-b)) for (_,x,y,_),(_,a,b) in zip(rows,ref))
    check(len(ref)==len(rows)==101 and dx<1e-8,'dense reference')
    print(dx,e/U,(rows[-1][1]-e)/U,(rows[-1][1]+e)/U)
    Path('dwell_cert.json').write_text(json.dumps(dict(scale=U,order=J,step_den=h,omega=40,
        max_dense_difference=dx,series=rows),indent=2)+'\n')
if __name__=='__main__':run()
