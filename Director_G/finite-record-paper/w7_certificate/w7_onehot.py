"""Standard-library one-hot label encoding and unary cardinality gates for W7."""
from collections import defaultdict
from itertools import combinations, count, product
import sys

ids=count(1)
clauses=[]
words=list(product((-1,1),repeat=6))
control = sys.argv[2:] == ["--four-bit-control"]
width = 16 if control else 8
labels=[[next(ids) for color in range(width)] for word in words]
prefixes=defaultdict(list)
for i,word in enumerate(words):
    prefixes[sum(word)].append(i)
    clauses.append(labels[i])
    for a,b in combinations(labels[i],2):
        clauses.append([-a,-b])
for indices in prefixes.values():
    for rank,i in enumerate(indices):
        for forbidden in labels[i][rank+1:]:
            clauses.append([-forbidden])

if control:
    for indices in prefixes.values():
        rename = {}
        for i in indices:
            w = words[i]
            mixed = w[0] != w[1]
            v = (mixed and w[1] == 1) ^ (not mixed and w[2] == -1)
            tag = 2*int(mixed) + int(v) + 4*(w[4]==-1) + 8*(w[5]==-1)
            color = rename.setdefault(tag, len(rename))
            clauses.append([labels[i][color]])

equations=defaultdict(list)
for x,indices in prefixes.items():
    for i,j in combinations(indices,2):
        # With exactly one color per row these clauses force e iff equal.
        e=next(ids)
        for a,b in zip(labels[i],labels[j]):
            clauses.extend(([-a,-b,e],[-e,-a,b]))
        for move in (-1,1):
            site=x+move
            if abs(site) not in (1,3):
                continue
            powers=[]
            signs=[]
            for index in (i,j):
                loc=0
                power=0
                amp=1
                previous=1
                for step in (*words[index],move):
                    power+=15**(loc+6)
                    amp*= -1 if step==previous==-1 else 1
                    previous=step
                    loc+=step
                powers.append(power)
                signs.append(amp)
            freq=abs(powers[1]-powers[0])
            equations[site,freq].append(e*signs[0]*signs[1])

def sort_pair(a,b):
    high,low=next(ids),next(ids)
    clauses.extend(([-a,high],[-b,high],[a,b,-high],
                    [a,-low],[b,-low],[-a,-b,low]))
    return high,low

for terms in equations.values():
    # Each negative literal is an inequality. Its offset from the original
    # signed sum is one, hence exactly this many literals must be true.
    n=sum(term<0 for term in terms)
    if n in (0,len(terms)):
        clauses.extend(([v if n else -v] for v in terms))
        continue
    sorted_terms=[]
    for v in terms:
        for i,old in enumerate(sorted_terms):
            sorted_terms[i],v=sort_pair(old,v)
        sorted_terms.append(v)
    clauses.extend(([sorted_terms[n-1]],[-sorted_terms[n]]))
variables=next(ids)-1
assert len(equations)==262
with open(sys.argv[1],"w",encoding="ascii",newline="\n") as out:
    print("p cnf",variables,len(clauses),file=out)
    for clause in clauses:
        print(*clause,0,file=out)
print(variables,"variables,",len(clauses),"clauses")
