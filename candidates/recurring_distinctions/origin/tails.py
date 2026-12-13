from itertools import product
for m in range(1,5):
    count=amb=0
    for x in product(range(8),repeat=m):
        for s in (0,7):
            for end in (0,1):
                a=end
                for i in reversed(range(m)):
                    a=int(x[i]==s and a==1)
                    if a!=int(end==1 and all(v==s for v in x[i:])):
                        raise ValueError((x,s,end,i))
                    if end==0 and a: raise ValueError('forced')
                    count+=1
                    if i==0 and a:amb+=1
    if amb!=2:raise ValueError(amb)
    print(m,count,amb)
