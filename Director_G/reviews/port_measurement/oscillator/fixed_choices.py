"""Additional fixed-stake checks. The error probability is unconditional ppm / 192e6."""
from bet import arb, law, moment, check, design, rows
from pathlib import Path
import json

def budget(ppm,b,t):
    m=moment(law(ppm),b,t)[0]
    a=arb(20).log()+t*arb(1000).log()
    g=-m.log()
    check(g>0,'no finite certificate')
    n=int(float(a/g))+1
    check((n-1)*g<a<n*g,'adjacent integer')
    return n,a,g,m

def compare():
    old=(arb(1)/8,arb(1)/2)
    new=(arb(7)/50,arb(7)/10)
    table=[]
    for ppm in (0,50,100,125,150,175):
        i=budget(ppm,*old)[0]
        j=budget(ppm,*new)[0]
        table.append(dict(ppm=ppm,old=i,new=j,saving_pct=100*arb(i-j)/i))
        print(ppm,i,j,float(table[-1]['saving_pct']))
    # Continuous budgets differ by F/(g1*g2), F=A1*g2-A2*g1.
    # Each M is affine increasing, so g decreases. Bound the derivative
    # on the entire interval by comparing the endpoint denominators.
    _,a,h,m=budget(0,*old)
    _,c,k,p=budget(0,*new)
    _,_,x,r=budget(125,*old)
    _,_,y,s=budget(125,*new)
    derivative_upper=(c*(r-m)/m-a*(s-p)/s)/125
    lower=(a*y-c*x)/(h*k)
    check(r>m and s>p and derivative_upper<0 and lower>1,'uniform budget gap')
    data=design(rows[4])
    b,t=data['b'],data['tau']
    n,_,_,M=budget(100,b,t)
    tail=(1000**t)*M**n
    check(n==23982266 and tail<arb(1)/20<tail/M,'Chernoff horizon')
    print(float(M),float(tail),float(tail/M),float(lower))
    output=dict(table=table,derivative_upper=derivative_upper,continuous_gap_lower=lower,
                design_100=dict(b=b,tau=t,M=M,N=n,tail=tail,previous=tail/M))
    Path('fixed_choices.json').write_text(json.dumps(output,indent=2,default=str)+'\n',encoding='utf8')

if __name__=='__main__':
    compare()
