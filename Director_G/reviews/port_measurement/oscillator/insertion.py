"""Stress an extra vacuum loss before the squeezer. Keep downstream transmission fixed."""
from clicks import *
def run(fixed):
    last,out=audit()
    c=acb_mat([[acb(int(x),int(y))/U for x,y in row] for row in last])
    eps=arb(out['cost'])/out['denominator']
    cost=eps*(2+eps)
    Z=sum((-1)**(i+j)*abs(c[i,j])**2 for i in range(M) for j in range(N))
    g=arb(9)/2
    eta=arb(4)/5
    f=arb(99)/100
    rows=[]
    for k in [0,1,2,3,4,5,6,8,10,15,20,50,100]:
        u=1-arb(k)/1000
        if fixed:eta=arb(4)/(5*u)
        one=parity(c,u,eta/4,g)[1]
        both=parity(c,u,eta/2,g)[1]
        A=sign(c,(1-u)/(2*u)+g*g*((1-eta)/2+arb(1)/100)/(eta*u))
        B=Z-4*f*(one-f*both)
        S=2*(3*A+B)/arb(10).sqrt()
        row=dict(upstream_loss=k/1000,A=bracket(A,cost),B=bracket(B,cost),S=bracket(S,4*cost))
        print(k,row['S'],flush=True)
        rows.append(row)
    check(rows[0]['S'][0]>2 and rows[-1]['S'][1]<2,'sensitivity')
    Path('reordered.json' if fixed else 'insertion.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':
    run(False)
    run(True)
