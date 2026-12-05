#!/usr/bin/env python3
"""v0_only.py RESULT.json -- Director Z5. No randomness. Needs min5.py in this folder.
PREDICATE (fixed first): at t = 5 count the flux subgroups whose position law is B_5 at V = 0 (per end site, the
sum of sigma sigma' over merged pairs is 0) but which fail Theorem 6's criterion (some (site, [d]) sum nonzero).
Expected from the first, unfiled computation: 76."""
import sys, json
src=open('min5.py').read(); exec(src[:src.index('out=open')])
out=open(sys.argv[1],'x')
n,pairs=data(5); cnt=0; ex=None
for sp in sorted(subspaces(n), key=lambda s: sorted(s)):
    Rg=[x for x in sp if x]
    merged=[(c,s) for dl,c,s in pairs if not any(dot(r,dl) for r in Rg)]
    S0={};S={}
    for c,s in merged: S0[c[0]]=S0.get(c[0],0)+s; S[c]=S.get(c,0)+s
    if all(v==0 for v in S0.values()) and not all(v==0 for v in S.values()):
        cnt+=1; ex=ex or sorted(Rg)
json.dump({"argv":sys.argv,"count":cnt,"first_example_R":ex},out,indent=1); print(cnt, ex)
