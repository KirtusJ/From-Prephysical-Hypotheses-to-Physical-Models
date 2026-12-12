"""Construct a classical one-bit simulation on a preselected fraction of trials."""
import itertools,json
from pathlib import Path
p=json.loads(Path("records.json").read_bytes())['probabilities']
score=sum((1 if i!=3 else -1)*(v[0]-v[1]-v[2]+v[3]) for i,v in enumerate(p))
r=(score-2)/2
out=[[0.]*4 for _ in range(4)]
weights={}
for A,B,C,D in itertools.product([0,1],repeat=4):
    outputs=[2*A+C,2*A+D,2*B+C,2*B+D]
    loses=[(j,k) for j,k in enumerate(outputs) if k//2^k%2^int(j==3)]
    if len(loses)!=1:continue
    j,k=loses[0]
    w=p[j][k]
    weights[f"{A}{B}{C}{D}"]=w
    for i,k in enumerate(outputs):out[i][k]+=w
for j in range(4):
    for bit in [0,1]:
        k=2*bit+(bit^int(j==3))
        out[j][k]+=r/2
err=max(abs(x-y) for a,b in zip(out,p) for x,y in zip(a,b))
if not (len(weights)==8 and r>0 and min(weights.values())>=0 and
        abs(sum(weights.values())+r-1)<1e-10 and err<1e-10):raise ArithmeticError(err)
print(r,err)
Path('counterfeit.json').write_text(json.dumps(dict(local_A0_A1_B0_B1=weights,
    preselected_one_bit_fraction=r,max_probability_error=err),indent=2)+'\n')
