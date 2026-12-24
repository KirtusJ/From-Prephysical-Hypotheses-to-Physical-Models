"""Follow-up to C5 (exploratory, no pass/fail): which real product input of three walkers (N=3 ring, r=100) gives 3.2e-6?
Prints the misaligned weight for all 8 theta triples, by sign string average and max, the plain mean, and the attainable range."""
import re,itertools,math,sys,os
import numpy as np
src=open('/tmp/rv2/work/chk.py').read()
from scipy.stats import binom
i=src.index("def three"); j=src.index("t0,t1="); exec(src[i:j])
if os.path.exists(sys.argv[1]): sys.exit("refuse")
o=open(sys.argv[1],"x")
t0,t1=math.acos(1/2**.5),math.acos(-.5/2**.5); a=[]
for tr in itertools.product((t0,t1),repeat=3):
    v=[three(100,*tr,s) for s in itertools.product((1,-1),repeat=3)]; a.append(np.mean(v))
    print([round(x/math.pi,3) for x in tr],f"mean {np.mean(v):.4e} max {max(v):.4e}",file=o)
print("plain mean",np.mean(a),"range",min(a),max(a),file=o)
o.close(); print(open(sys.argv[1]).read())
