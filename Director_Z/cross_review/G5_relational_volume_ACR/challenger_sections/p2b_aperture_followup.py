"""p2b follow-up to failed predicate B5.
 B5' with transported kernel K(j,j') = sqrt(dk/dj) sqrt(dk/dj') sinc(d(k-l)) cos((k-l)c - t(|j|+1-|j'|-1)), weights w*dj/dk,
     source g*sqrt(dk/dj): value at c=12.2,t=15 equals p2 B4 value 0.17801724184838943 within 1e-14.
 B5'' the identity is termwise (max abs termwise difference of summands < 1e-16): i.e. the 'preserves that number' check is an identity of inputs.
Result p2b_result.txt (no overwrite)."""
import os,sys,numpy as np
out="p2b_result.txt"
if os.path.exists(out): sys.exit("refuse")
n=64;k=1+(np.arange(n)+.5)/n;w=np.full(n,1/n);g=np.sqrt(2)*np.sin(np.pi*(k-1));d=.7
om=np.sqrt(k*k+1);j=om-1;dj=k/om;D=k[:,None]-k[None,:]
T0=(w*g)[:,None]*(w*g)[None,:]*np.sinc(d*D/np.pi)*np.cos(D*12.2-15*(om[:,None]-om[None,:]))
wj=w*dj;gj=g/np.sqrt(dj);J=1/np.sqrt(dj)
T1=(wj*gj)[:,None]*(wj*gj)[None,:]*(J[:,None]*J[None,:])*np.sinc(d*D/np.pi)*np.cos(D*12.2-15*((j+1)[:,None]-(j+1)[None,:]))
a=d/np.pi*T0.sum();b=d/np.pi*T1.sum()
L=[f"B5'\t{'PASS' if abs(a-b)<1e-14 else 'FAIL'}\t{a!r} {b!r}",f"B5''\t{'PASS' if np.abs(T0-T1).max()<1e-16 else 'FAIL'}\t{np.abs(T0-T1).max()!r}"]
print("\n".join(L));open(out,"x").write("\n".join(L)+"\n")
