"""Fixed-horizon planning numbers. No observed shots or experimental p-values."""
from scipy.stats import binom
from pathlib import Path
import json,math
def one(n,p0,p1):
    # Smallest threshold with a one-sided binomial tail at most 0.01.
    k=int(binom.isf(.01,n,p0))+1
    tail=float(binom.sf(k-1,n,p0))
    power=float(binom.sf(k-1,n,p1))
    if not (tail<=.01 and binom.sf(k-2,n,p0)>.01):raise ArithmeticError(k)
    return dict(trials=n,minimum_wins=k,size=tail,power=power)
def run():
    p1=.5+2.00321/8
    out={}
    for name,s0 in [('four_level',1.981),('local',2.)]:
        p0=.5+s0/8
        # Hoeffding for a fresh trial conditional win cap under the null
        # and a fresh lower bound under the specified alternative.
        n=math.ceil((math.sqrt(math.log(100))+math.sqrt(math.log(10)))**2/(2*(p1-p0)**2))
        k=math.ceil(n*p0+math.sqrt(n*math.log(100)/2))
        alpha=math.exp(-2*(k-n*p0)**2/n)
        beta=math.exp(-2*(n*p1-k+1)**2/n)
        if alpha>.01 or beta>.1 or k-1>=n*p1:raise ArithmeticError('tails')
        out[name]=dict(p0=p0,p1=p1,hoeffding=dict(trials=n,minimum_wins=k,alpha=alpha,beta=beta),
                       binomial=[one(m,p0,p1) for m in [350000,2000000,16000000]])
    print(out)
    Path('shot_plan.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':run()
